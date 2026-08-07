# ML System Design — 4 Practice Cases

> General system design (url-shortener, framework.md in `07-system-design`) covers the basics.
> These 4 cases are the ML-specific ones interviewers actually ask: search, recommendation,
> LLM serving, and an ML pipeline. Protocol: 10 min clarify → 20 min design → 10 min deep dive →
> 5 min eval/trade-offs. Draw on the whiteboard; talk through every box you draw.

---

## The Universal Framework (memorize the skeleton)

1. **Clarify scope** — offline/online? scale (QPS, data size)? accuracy vs latency budget? team size?
2. **Requirements** — functional (what features), non-functional (latency p99 < 200ms, 99.9% uptime, cost)
3. **Data & features** — sources, size, freshness, feature store (online vs offline consistency)
4. **Model choice** — problem type, baseline, candidates, why this model family
5. **Serving architecture** — batch vs online, precompute vs real-time, GPU batching, KV-cache, canary
6. **Eval & monitoring** — offline metrics, online metrics, drift detection, feedback loop
7. **Trade-offs & failure modes** — cost, staleness, cold start, bias, versioning

Say the skeleton in 60 seconds in every interview before diving in — it signals structure.

---

## Case 1 — Semantic Search over 100M documents (RAG-flavored)

**Prompt:** "Design a semantic search service for 100M legal documents, p99 < 300ms, 500 QPS."

**Your design should include:**
- **Data pipeline:** doc ingestion → cleaning → chunking (500-token, sentence-window, overlap 10%) →
  embedding model (bge-m3 or e5; 1024-dim) → upsert to vector DB (Qdrant/Milvus, HNSW M=16, ef=128)
- **Index:** IVF-PQ or HNSW; 100M × 1024 floats = 400GB raw → PQ8 = ~100GB → shard by tenant (legal =
  per-org isolation), replicas for read QPS
- **Query flow:** query → same embedding → HNSW search (top 100) → hybrid with BM25 (weighted 0.3/0.7) →
  rerank with cross-encoder (only top 50) → top 10
- **Serving:** stateless API + cache (top queries, TTL 1h), circuit breaker on embedding service
- **Eval:** offline — recall@10 on labeled eval set + hit-rate; online — CTR/save-rate, latency SLO,
  embedding drift (data drift on query distribution)
- **Trade-offs:** PQ recall loss vs memory; reranker cost (batch of 50 cross-encoder calls = the
  latency bottleneck — run reranker on GPU, or restrict to top 20)

**Deep-dive questions to prep:** Why HNSW over brute force? (log n graph search). When would you
retrain the embedding model? (new domain, drift, better base model — re-embed ALL docs, backfill job).
How do you A/B the new model? (canary 5% → 25% → 100% with shadow traffic).

---

## Case 2 — Real-time Recommendation System (feed ranking)

**Prompt:** "Design a recommendation feed for a video app, 10M DAU, rank 200 candidates per request."

**Your design should include:**
- **Two-stage ranking:** retrieval (candidates from: user history embeddings — two-tower ANN; popularity;
  collaborative filter; content-based) → ranking (lightGBM or DLRM-style deep model on ~200 features)
- **Features:** user (age, country, session), item (category, engagement), cross (user×item embeddings),
  context (hour, device); feature store (Redis for real-time + HDFS/offline for batch), consistent join
  keys, freshness SLA
- **Training:** offline daily retrain on logs (or streaming with online-updatable model);
  label = watch-through or like; data = logged impressions (position-bias corrected or debiased)
- **Serving:** precompute candidate pools hourly; rank model on CPU with batch inference (200 candidates
  × 1000 features = 200K features, < 30ms with feature caching); fallback = popularity when model fails
- **Eval:** offline — AUC, NDCG@k; online — engagement metrics (watch time, CTR), exploration ε-greedy
  or Thompson; counterfactual eval of the debiasing
- **Trade-offs:** model freshness vs retrain cost; personalization vs exploration (bubble risk);
  latency budget split (retrieval 50ms + ranking 100ms + serving overhead)

**Deep-dive questions:** Cold-start for new users (popularity + country pool). Position bias (shadow
rank, inverse propensity). Why two-tower for retrieval and not a single model (candidate generation
needs 10^6-scale dot products — ANN over item embeddings).

---

## Case 3 — LLM Inference Serving at Scale (the one that wins AI-engineer interviews)

**Prompt:** "Design an LLM serving platform for a 10B-parameter chat model, 1,000 concurrent users,
target 40 tokens/s per user."

**Your design should include:**
- **Hardware math:** 10B params BF16 = 20GB weights; per-token compute ≈ 2×params = 20 GFLOPs per
  token; decode is memory-bound: per-token weight reads = 20GB / 40 tok/s = 500GB/s bandwidth per
  user — one A100 (2TB/s) supports ~4 users at 40 tok/s. Batch 4-8 requests per GPU (continuous
  batching) → ~64+ concurrent per GPU. Use 4× A100/8× L40S for the pool.
- **System components:** API gateway (auth, rate limit) → scheduler (continuous batching, dynamic
  prefill/decode interleave) → vLLM/TGI workers (PagedAttention, KV-cache management) → model
  replicas + autoscaling (CPU metric: max-queue + inflight). KV cache: 10B model, 4K context:
  ~2×(32 layers × 4096 hidden × 2 bytes) ≈ 1GB per 4K-token sequence — plan RAM.
- **Serving strategy:** prefill GPU-bound, decode bandwidth-bound → separate pools (prefill/decode
  disaggregation, newest trick) OR just continuous batching v1. Quantization AWQ/GPTQ 4-bit → 5GB
  weights, 4× throughput at small quality cost. Tensor parallelism for >40B models.
- **Features:** streaming (SSE), temperature/top-p sampling (µ-server or per-request), token-level
  metrics, request queuing with priorities, rate limiting per tier
- **Eval & monitoring:** TTFT (time-to-first-token, p99 < 1.5s), TPOT/inter-token latency, QPS,
  GPU utilization, cache hit-rate; model quality eval offline (MMLU-style) + online (user feedback,
  refusal rate, toxicity sampling); drift + prompt-injection monitoring
- **Trade-offs:** quality vs quantization; latency vs batch size; cost (GPU hours) vs SLA; context
  length vs KV-cache RAM

**Deep-dive questions:** Continuous batching (why not static batch — bubble). PagedAttention
(non-contiguous KV blocks, like OS paging — memory waste). Why decode is memory-bound
(weights read per token dominate). What if context doubles (KV cache doubles — eviction, sliding
window, cache-aware routing).

---

## Case 4 — Fraud Detection Pipeline (the classic ML-engineering case)

**Prompt:** "Design a real-time credit-card fraud detection system, 100K TPS, detect within 200ms."

**Your design should include:**
- **Streaming architecture:** Kafka (transactions) → feature computation (sliding windows: count/sum
  per card in last 1h/24h, merchant velocity) → feature store (Redis) → model inference (XGBoost or
  logistic baseline) → decision (block/verify/allow with thresholds) → downstream alerts + label
  ingestion (fraud confirmed within days — delayed labels)
- **Model:** gradient boosting on ~100 features; per-request inference < 5ms on CPU; fallback rule
  engine; class imbalance (fraud ~0.1%) → cost-sensitive training, PR-AUC not accuracy; threshold
  tuned to minimize expected loss (FalsePositive cost × rate vs fraud loss)
- **Training loop:** daily incremental retrain on labeled window; concept drift (new fraud patterns)
  → retrain trigger; challenger/champion model comparison offline
- **Eval & monitoring:** precision@k, recall, PR-AUC, expected cost per transaction; drift (feature
  drift, prediction drift, label drift delayed); false-positive rate per card segment; feedback
  loop latency (labels arrive T+3 days — handle with stale label handling)
- **Trade-offs:** latency (200ms budget: 150ms features + 5ms model + 45ms decision/rule), throughput
  (100K TPS × 200 features — feature store must be hot), model freshness vs staleness, PR loss
  from chasing precision (miss fraud) vs chasing recall (annoy users)

**Deep-dive questions:** How do you handle delayed labels? (label smoothing, time-windowed eval).
Why not a deep model? (XGBoost+feature engineering wins on tabular + interpretability for
regulatory). How to sample training data at 100K TPS (windowed sampling + near-real-time features).

---

## Whiteboard protocol (train this every day after Day 10)

1. Draw boxes top-down: Clients → Gateway → Orchestrator → Services → Data stores. Label every edge with data format + size.
2. Annotate numbers: QPS, p99 latency, memory, GPU count. Interviewers love explicit math.
3. After the diagram: "Now the failure modes" — single point of failure, cold start, drift, cost blowup.
4. End with "if I had one more hour I'd focus on X" — shows prioritization.
5. Record each practice case; rewatch; score with rubric (structure 25 / clarity 25 / math 25 / trade-offs 25).

| Metric | Score (0-25) |
|--------|-------------|
| Structure (skeleton followed) | |
| Clarity (boxes + data flows drawn) | |
| Math (QPS, memory, GPU numbers) | |
| Trade-offs (named + decided) | |
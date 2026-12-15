# ML System Design — 6 Full Cases + Framework + Quiz

> These are the ML-specific system design cases interviewers actually ask. Each case is a
> complete worked solution following the universal framework. Protocol: 10 min clarify,
> 20 min design, 10 min deep dive, 5 min eval/tradeoffs. Draw on whiteboard; talk through
> every box you draw.

---

## The Universal ML SD Framework (memorize the skeleton)

```
1. Clarify scope     — offline/online? scale? accuracy vs latency? team?
2. Requirements      — functional + non-functional (p99, uptime, cost)
3. Data & features   — sources, size, freshness, feature store
4. Model choice      — problem type, baseline, candidates, why this model
5. Serving arch      — batch vs online, GPU, canary, fallback
6. Eval & monitoring — offline metrics, online metrics, drift detection
7. Tradeoffs         — cost, staleness, cold start, bias, versioning
```

Say the skeleton in 60 seconds in every interview before diving in.

---

## Case 1 — Recommend a Video Feed (10M DAU)

**Prompt:** "Design a recommendation feed for a video app, 10M DAU, rank 200 candidates per request."

### Problem Framing

We want to maximize user engagement (watch time, completion rate) by showing each user a
personalized feed of videos they are most likely to watch. This is a ranking problem over
a large candidate set, served at low latency.

### Metrics

| Metric | Type | Target |
|--------|------|--------|
| Watch-through rate | Offline + Online | > 60% average |
| Session length | Online | +15% vs popularity baseline |
| Click-through rate | Online | > 8% |
| NDCG@20 | Offline | > 0.75 |
| AUC | Offline | > 0.72 |
| p99 latency | Online | < 200ms total |

### Offline Eval Strategy

- Split data by time: train on days 1-28, validate on day 29, test on day 30
- Label: watch-through (> 75% completion) = positive, skip = negative
- Metrics: AUC, NDCG@5/20, recall@100 (retrieval stage)
- Position-bias correction: inverse propensity scoring on training labels
- Hold out a small percentage of users for counterfactual evaluation

### Data Pipeline

```
Raw events (Kafka) → Spark/Flink streaming
  → Feature computation (user history, item stats, cross features)
  → Feature store (Redis online + Hive offline)
  → Training data assembly (join features + labels, debias)
  → Daily batch retrain
```

Features:
- User: age, country, device, session recency, watch history embeddings
- Item: category, duration, creator_id, engagement_stats, age
- Cross: user-item cosine similarity, user-category affinity
- Context: hour_of_day, day_of_week, connection_type

### Model and Serving

Two-stage architecture:

Stage 1 — Retrieval (candidate generation):
- Two-tower model: user tower + item tower → ANN search over item embeddings
- Produces 500-1000 candidates from catalog of 10M+ items
- Latency budget: 50ms
- Candidate sources: two-tower ANN, collaborative filtering, trending, creator-followed

Stage 2 — Ranking (scoring):
- LightGBM or DLRM (deep learning recommendation model) on 200+ features
- Score each candidate, sort by predicted watch-through probability
- Latency budget: 100ms (batch inference on CPU, 200 candidates)

Serving flow:
```
User request → Load user features from Redis (5ms)
  → Retrieval: two-tower ANN top-500 (20ms)
  → Merge candidate sources, dedup (5ms)
  → Ranking: batch score 200 candidates (50ms)
  → Business rules: filter watched, boost fresh, diversity (10ms)
  → Return top-20 (total < 100ms p99)
```

Fallback: if model is down or slow, serve popularity-ranked feed.

### Monitoring

- Online: engagement metrics (watch time, CTR) dashboards, alert if drop > 5%
- Drift: feature distribution monitoring (PSI < 0.1 threshold), prediction distribution shift
- A/B test: 50/50 split, run for 2 weeks minimum, CUPED for variance reduction
- Retrain trigger: if offline AUC drops > 0.02 or online metrics drop > 3%

### Failure Modes

1. Cold start for new users → popularity + geographic pool fallback
2. Position bias in training → inverse propensity scoring
3. Popularity bias → add exploration (epsilon-greedy or Thompson sampling)
4. Feature staleness → SLA: user features < 5min stale, item features < 1h stale
5. Model staleness → daily retrain, streaming update for hot features

### Deep-Dive Questions

- Why two-tower for retrieval and not a single model? Candidate generation needs 10^6-scale
  dot products — ANN over item embeddings is O(log n) vs O(n) for scoring every item.
- How do you handle new users? Cold-start strategy: popularity pool filtered by country/device,
  then quickly transition to personalized after 5-10 interactions.
- Position bias mitigation? Shadow ranking: serve model output but randomize display order,
  log true engagement by position. Use inverse propensity scoring in training.

---

## Case 2 — Churn Prediction Platform

**Prompt:** "Design a churn prediction system for a subscription SaaS, 5M users, predict 30-day churn."

### Problem Framing

Identify users likely to cancel their subscription within 30 days so the retention team
can intervene (email, discount, outreach). Binary classification, batch prediction.

### Metrics

| Metric | Type | Target |
|--------|------|--------|
| Recall at top 10% | Offline | > 60% of churners caught |
| Precision at top 10% | Offline | > 40% |
| PR-AUC | Offline | > 0.50 (highly imbalanced) |
| Revenue saved per dollar spent | Online | > 5x ROI |
| Prediction latency | Batch | < 1h for full user base |

### Offline Eval Strategy

- Time-based split: train on months 1-5, validate on month 6, test on month 7
- Label: user cancelled within 30 days of prediction date = positive
- Class imbalance: churn rate ~3-5%, use stratified sampling, PR-AUC not accuracy
- Evaluate at business-relevant thresholds: top 10% most likely churners

### Data Pipeline

```
Event warehouse (BigQuery/Redshift)
  → Feature computation (daily batch)
  → Features: login_frequency, feature_usage, support_tickets,
     billing_history, session_duration_trend, NPS_score
  → Feature store (offline for training, online for real-time scoring)
  → Label: subscription_status at T+30
  → Training data: 5 months of daily snapshots
```

Key features (20-30 total):
- Behavioral: logins_last_7d, features_used_last_30d, session_duration_trend (slope)
- Engagement: days_since_last_login, support_tickets_30d, NPS_score
- Billing: months_subscribed, payment_failures_90d, plan_tier
- Derived: usage_decline_rate (last 30d vs prior 30d), engagement_score

### Model and Serving

Model: XGBoost or LightGBM (gradient boosting wins on tabular data, interpretable)
- Feature importance for retention team actionability
- SHAP values for individual prediction explanations
- Threshold: tuned to catch top 10% of churners (maximize recall at that slice)

Serving:
```
Nightly batch job (Spark or dbt):
  1. Compute features for all 5M users (2 hours)
  2. Score with trained model (30 minutes)
  3. Write predictions to CRM database
  4. Flag top 10% as high-risk
  5. Trigger retention workflow (email, outreach)
```

### Monitoring

- Prediction distribution: alert if mean churn probability shifts > 0.05
- Feature drift: monitor PSI for top-10 features weekly
- Label lag: churn labels arrive 30+ days late — use windowed evaluation
- Business metric: retention rate of intervention group vs control

### Failure Modes

1. Label delay (30 days) → evaluate with delayed labels, track partial labels
2. Concept drift (new competitor, pricing change) → retrain trigger on distribution shift
3. Feature staleness → daily batch, freshness SLA < 24h
4. False positives wasting retention budget → precision@k threshold tuning
5. Survivorship bias → include churned users in training, not just current subscribers

### Deep-Dive Questions

- Why XGBoost over deep learning? Tabular data, interpretability (SHAP for each user),
  handles missing values natively, fast inference, smaller team can maintain it.
- How do you handle delayed labels? Use time-windowed evaluation: predict at T, evaluate at T+30,
  track rolling metrics. Partial labels (account status updates) can shorten the window.
- How to prevent false positives? Tune threshold by expected cost: cost of retention offer vs
  revenue lost from churn. Different thresholds for different segments.

---

## Case 3 — Fraud Detection Pipeline

**Prompt:** "Design a real-time credit-card fraud detection system, 100K TPS, detect within 200ms."

### Problem Framing

Every credit card transaction must be scored in real-time (< 200ms) to decide:
allow, block, or send for verification. Extremely imbalanced (fraud ~0.1%).

### Metrics

| Metric | Type | Target |
|--------|------|--------|
| Recall | Offline | > 95% of fraud caught |
| Precision at operating point | Offline | > 50% |
| False positive rate | Online | < 0.5% of legitimate transactions |
| p99 latency | Online | < 200ms end-to-end |
| Expected cost savings | Online | > $X/year (fraud loss prevented) |

### Offline Eval Strategy

- Time-based split: train on months 1-10, validate on month 11, test on month 12
- Metric: PR-AUC (not accuracy, not ROC-AUC — imbalanced data)
- Threshold tuning: minimize expected loss = FP_cost * FP_rate + FN_cost * FN_rate
- Evaluate by segment: domestic vs international, card-present vs card-not-present

### Data Pipeline

```
Transaction stream (Kafka, 100K events/sec)
  → Stream processor (Flink/Spark Streaming)
  → Feature computation (sliding windows):
      count_trans_last_1h, sum_amount_last_24h,
      merchant_velocity, card_velocity,
      distance_from_last_transaction, time_since_last
  → Feature store (Redis, hot features)
  → Model inference (< 5ms XGBoost)
  → Decision engine (rules + model score)
  → Allow / Block / Flag for review
  → Downstream: alert system, label ingestion (fraud confirmed T+3 days)
```

### Model and Serving

Model: XGBoost on 50-100 features, < 5ms inference on CPU
- Cost-sensitive learning: fraud_class_weight = 100 (fraud is 1000x more costly per sample)
- Fallback rule engine: if model unavailable, apply hard rules (velocity > threshold = block)

Training:
- Daily incremental retrain on labeled window
- Class balancing: SMOTE or cost-sensitive weights
- Champion/challenger: offline comparison before promoting new model

### Monitoring

- Real-time: fraud detection rate, false positive rate, latency percentiles
- Drift: feature drift (new fraud patterns), prediction drift
- Label pipeline: fraud labels arrive T+3 days — use delayed-label evaluation
- Business metric: total fraud loss, false positive rate by card segment

### Failure Modes

1. Delayed labels → label smoothing, time-windowed eval, semi-supervised pre-training
2. Concept drift (new fraud tactics) → weekly retrain trigger, anomaly detection on prediction distribution
3. Feature store hot path failure → fallback to rule engine
4. Adversarial attacks → adversarial training, feature obfuscation detection
5. False positive fatigue → tiered response (low risk = allow, medium = step-up auth, high = block)

### Deep-Dive Questions

- Why not a deep model? XGBoost + feature engineering wins on tabular data. Interpretability
  required for regulatory compliance. Deep models need more data and are harder to debug.
- How to handle 100K TPS? Feature store pre-computed per card/user, model batched, async
  label ingestion. Redis cluster for hot path, batch job for feature backfill.
- Threshold tuning? Expected cost framework: minimize (FP_cost * FP_rate + FN_cost * FN_rate)
  where FN_cost = average fraud amount, FP_cost = customer friction + investigation cost.

---

## Case 4 — RAG-Based Q&A Over Documents

**Prompt:** "Design a RAG-based Q&A system over 1M internal company documents, 500 QPS, p99 < 2s."

### Problem Framing

Employees ask natural language questions and get accurate answers grounded in company
documents (policies, wikis, codebases). Must cite sources, refuse when unanswerable.

### Metrics

| Metric | Type | Target |
|--------|------|--------|
| Context precision@3 | Offline | > 0.70 |
| Context recall@5 | Offline | > 0.85 |
| Faithfulness | Offline | > 0.90 (LLM-as-judge) |
| Answer correctness | Offline | > 0.80 |
| p99 end-to-end latency | Online | < 2s |
| Citation accuracy | Online | > 95% of cited chunks exist |

### Offline Eval Strategy

- 50 QA pairs with 3-5 ground-truth document references each
- Retrieval eval: recall@k (k=3,5), MRR, context precision
- Generation eval: LLM-as-judge with rubric (faithfulness 0-5, relevance 0-5)
- Automated: citation verification (every cited doc_id exists in retrieved chunks)
- Manual: 20 random samples reviewed weekly for quality

### Data Pipeline

```
Document sources (Confluence, GDrive, GitHub)
  → Ingestion:
      PDF (pypdf) + Markdown + HTML extraction
      Chunking: sentence-window, 300-500 tokens, 10% overlap
      Metadata: doc_id, title, section, source_url, last_updated
  → Embedding:
      bge-m3 or text-embedding-3-small (1024-dim)
      Idempotent upsert: id = hash(doc_id + chunk_index)
  → Vector store (Qdrant):
      HNSW index, 1024-dim vectors + payload
      Hybrid: BM25 sparse vectors + dense vectors
  → Reranker:
      bge-reranker-v2-m3 (cross-encoder, top-50 → top-10)
```

### Model and Serving

```
Query → same embedding model → HNSW search top-50 (dense)
  + BM25 search top-50 (sparse)
  → Reciprocal Rank Fusion (k=60, alpha=0.3 dense / 0.7 BM25)
  → Cross-encoder rerank top-50 → top-10
  → Prompt construction: system + context chunks + query
  → LLM generation (GPT-4o-mini or Claude Haiku)
  → Post-process: extract citations, verify they exist
  → Return answer + source list
```

### Monitoring

- Retrieval: recall@k tracked daily, embedding drift (cosine similarity of query distributions)
- Generation: faithfulness score weekly (LLM-as-judge), refusal rate
- Latency: retrieval p99, rerank p99, generation p99, total p99
- Quality: user feedback thumbs up/down, "no answer" rate

### Failure Modes

1. Hallucination → citation requirement in prompt, post-generation verification, refuse if no relevant context
2. Stale documents → incremental re-index on document update, version tracking
3. Embedding drift → re-embed documents when model changes, backfill job
4. Poor chunking → A/B test chunk sizes, sentence-window beats naive splits
5. Reranker bottleneck → batch cross-encoder calls on GPU, cache for repeated queries

### Deep-Dive Questions

- Why hybrid retrieval? BM25 handles exact keyword matches (policy numbers, acronyms),
  dense handles semantic similarity. Fusion improves recall 10-15% over either alone.
- When to retrain the embedding model? New domain vocabulary, better base model available,
  measurable drift in retrieval quality. Re-embed ALL documents.
- How to A/B the new model? Canary 5% → 25% → 100% with shadow traffic, compare retrieval metrics.

---

## Case 5 — Image Classification API at Scale

**Prompt:** "Design an image classification API that processes 50K images/sec, p99 < 100ms, 1000 classes."

### Problem Framing

Real-time image classification served as an API. Users upload images, get class predictions
with confidence scores. Used for content moderation, auto-tagging, or product categorization.

### Metrics

| Metric | Type | Target |
|--------|------|--------|
| Top-1 accuracy | Offline | > 92% |
| Top-5 accuracy | Offline | > 99% |
| p99 latency | Online | < 100ms (pre-processing + inference + post) |
| Throughput | Online | 50K images/sec total cluster |
| GPU utilization | Online | > 75% |

### Offline Eval Strategy

- Standard train/val/test split (70/10/20) stratified by class
- Metrics: top-1, top-5 accuracy, per-class precision/recall for failure analysis
- Confusion matrix analysis for visually similar classes
- Calibration: reliability diagram (are confidence scores meaningful?)

### Data Pipeline

```
Images (S3/Cloud Storage)
  → Preprocessing: resize (224x224), normalize (ImageNet stats), augment (train only)
  → Model: EfficientNet-B4 or ConvNeXt-Tiny (good accuracy/speed tradeoff)
  → Serving: TorchServe or Triton Inference Server
  → API: FastAPI gateway → load balancer → model workers
```

### Model and Serving

Model: EfficientNet-B4 (pretrained ImageNet, fine-tuned on domain data)
- Batch inference: group 32-64 images per GPU call for throughput
- TensorRT optimization: 2-3x speedup on inference
- Quantization: FP16 inference (standard), INT8 if latency tight

Serving architecture:
```
Client → API Gateway (auth, rate limit)
  → Load Balancer (least-connections)
  → GPU Worker Pool (NVIDIA Triton)
      - Model: EfficientNet-B4 FP16
      - Batch size: 32
      - TensorRT optimized
      - 8x A10G instances
  → Object store (predictions cache)
  → Response: { class: "cat", confidence: 0.94, top_5: [...] }
```

Autoscaling: scale on GPU utilization > 80% or queue depth > 1000.

### Monitoring

- Latency: p50/p99 per stage (preprocessing, inference, postprocessing)
- Accuracy: track online accuracy via human-labeled sample (1% of traffic)
- Drift: input image distribution (resolution, color, content type changes)
- GPU: utilization, memory, temperature

### Failure Modes

1. Adversarial images → adversarial training, input validation (reject corrupted images)
2. Class imbalance in traffic → monitor per-class prediction rates
3. GPU failure → health checks, automatic failover to healthy instances
4. Image preprocessing bottleneck → async preprocessing pipeline, image CDN
5. Model staleness → periodic retraining with new labeled data

### Deep-Dive Questions

- Why EfficientNet over ResNet? Better accuracy-latency tradeoff. Compound scaling of
  width/depth/resolution. EfficientNet-B4: 84% top-1 ImageNet at 42ms on A10G.
- How to handle 50K/sec? Batch inference (32 images per call), 8x A10G workers,
  TensorRT optimization, CDN for image delivery, async preprocessing.
- TensorRT optimization? Layer fusion, kernel auto-tuning, FP16/INT8 quantization.
  Typical 2-3x speedup with < 1% accuracy loss.

---

## Case 6 — LLM-Powered Support Bot

**Prompt:** "Design an LLM-powered customer support bot handling 10K conversations/hr, p99 first token < 2s."

### Problem Framing

Customers chat with an AI bot that answers questions using company knowledge base.
Must be grounded (no hallucination), handle escalation to humans, and maintain conversation context.

### Metrics

| Metric | Type | Target |
|--------|------|--------|
| Answer accuracy | Offline | > 85% (human eval) |
| Groundedness rate | Offline | > 95% answers cite a source |
| Escalation precision | Offline | > 90% (correctly escalate when unable) |
| Time-to-first-token | Online | p99 < 2s |
| Tokens per second | Online | > 30 tok/s per user |
| Customer satisfaction | Online | CSAT > 4.0/5.0 |

### Offline Eval Strategy

- 200 QA pairs with ground-truth answers and source documents
- Metrics: faithfulness (LLM-as-judge), answer correctness, escalation accuracy
- Safety eval: 50 adversarial prompts (prompt injection, off-topic, harmful)
- Regression set: 50 must-answer correctly questions tracked across model updates

### Data Pipeline

```
Knowledge base (Confluence, docs, FAQs)
  → Ingestion: chunk (300-500 tokens), embed (bge-m3), store in Qdrant
  → Conversation history: store in PostgreSQL (per-session)
  → Prompt template: system + persona + context + conversation history + user query
  → LLM: GPT-4o-mini or Claude Haiku (cost-optimized for high volume)
  → Post-process: extract citations, check safety, detect escalation need
```

### Model and Serving

```
User message → Check escalation rules (refund request, complaint, safety)
  → If escalate: route to human agent with context summary
  → If answer:
      Query → embed → retrieve top-5 chunks (hybrid BM25+dense)
      → Rerank top-20 → top-5 (cross-encoder)
      → Construct prompt:
          System: "You are [company] support bot. Answer ONLY from context.
                   Cite [doc_id]. If context does not contain the answer,
                   say 'I will connect you with a specialist.'"
          Context: [retrieved chunks]
          History: [last 5 messages]
          User: [current query]
      → LLM generation (streaming SSE)
      → Post: verify citations exist, safety filter
      → If hallucination detected: override with escalation
```

### Monitoring

- Quality: daily human eval of 50 conversations (accuracy, groundedness, escalation)
- Safety: prompt injection attempts logged and blocked, toxicity rate
- Latency: TTFT, total response time, retrieval latency
- Cost: tokens per conversation, cost per resolution
- Business: escalation rate, human agent load reduction

### Failure Modes

1. Hallucination → strict citation requirement, post-generation verification, safety override
2. Prompt injection → input sanitization, system prompt hardening, output safety filter
3. Off-topic queries → intent classification, route to "I can help with X, Y, Z"
4. Escalation detection failure → rule-based fallback (keywords: refund, cancel, complaint)
5. Context overflow → truncate conversation history, summarize old messages
6. Cost overrun → rate limiting, caching common queries, model routing (small model for simple Qs)

### Deep-Dive Questions

- Why not use a fine-tuned model? Knowledge base changes frequently. RAG is updatable
  without retraining. Fine-tuning is better for style/tone, not for factual grounding.
- How do you handle prompt injection? Input sanitization (strip instructions), output validation
  (check for leaked system prompts), rate limiting, monitoring for anomalous patterns.
- Model routing strategy? Classify query complexity: simple FAQ → small model (Haiku),
  complex reasoning → large model (GPT-4o), technical → code-aware model. Saves 60% cost.

---

## Whiteboard Protocol (train daily)

1. Draw boxes top-down: Clients → Gateway → Orchestrator → Services → Data stores.
   Label every edge with data format + size.
2. Annotate numbers: QPS, p99 latency, memory, GPU count. Interviewers love explicit math.
3. After the diagram: "Now the failure modes" — single point of failure, cold start, drift, cost blowup.
4. End with "if I had one more hour I'd focus on X" — shows prioritization.
5. Record each practice case; rewatch; score with rubric.

## Scoring Rubric (0-100)

| Metric | Weight | Score (0-25) |
|--------|--------|-------------|
| Structure (skeleton followed) | 25 | |
| Clarity (boxes + data flows drawn) | 25 | |
| Math (QPS, memory, GPU numbers) | 25 | |
| Trade-offs (named + decided) | 25 | |

---

## 5-MCQ Quiz

**Q1.** In a two-stage recommendation system, the retrieval stage uses a two-tower model with ANN search. Why not use the ranking model directly on all items?

- A) The ranking model is too slow for the full catalog
- B) ANN search is more accurate than the ranking model
- C) Two-tower models are cheaper to train
- D) Ranking models cannot handle embeddings

**Answer: A.** ANN search over item embeddings is O(log n), while ranking all 10M items
would take minutes. Retrieval trades accuracy for speed; ranking refines the top candidates.

---

**Q2.** In fraud detection, why is PR-AUC preferred over ROC-AUC for model evaluation?

- A) PR-AUC is faster to compute
- B) ROC-AUC can look great while precision at the operating threshold is poor due to class imbalance
- C) PR-AUC requires ground truth labels
- D) ROC-AUC does not work with binary classification

**Answer: B.** With 0.1% fraud rate, a model that classifies everything as negative gets
ROC-AUC ~0.5 but 100% precision. PR-AUC focuses on the minority class performance.

---

**Q3.** In a RAG system, what is the primary purpose of a cross-encoder reranker?

- A) To replace the dense retrieval model
- B) To compress embeddings for faster search
- C) To re-score top retrieved chunks with more accurate but slower pairwise comparison
- D) To generate the final answer

**Answer: C.** Cross-encoders process query+chunk together for higher accuracy but are
too slow for full retrieval. They rerank top-50 to top-10 efficiently.

---

**Q4.** In an LLM support bot, what is the most effective defense against hallucination?

- A) Using a larger model
- B) Adding more training data
- C) Grounding answers in retrieved context with mandatory citation verification
- D) Lowering the temperature to 0

**Answer: C.** Retrieval grounding + citation requirement + post-generation verification
triple-checks that answers come from real documents, not model fabrication.

---

**Q5.** When deploying a new recommendation model via A/B test, why use CUPED for variance reduction?

- A) CUPED makes the model faster
- B) CUPED reduces the required sample size by 30-50% by removing pre-experiment variance
- C) CUPED eliminates the need for a control group
- D) CUPED improves the model's accuracy

**Answer: B.** CUPED (Controlled-experiment Using Pre-Experiment Data) subtracts
pre-experiment metric variance, reducing the noise floor and requiring fewer users
for the same statistical power.

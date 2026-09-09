# Production RAG Capstone — Full Build Spec

> The single highest-leverage artifact for placement prep. One project, production-grade.
> This document is the complete specification — architecture, ingestion, retrieval, generation,
> evaluation, monitoring, and rollout. Every section includes the WHY behind each decision.

**Outcome:** a live URL, a repo with README + architecture diagram, an eval harness with
printed metrics, CI passing, and a 2-minute demo video. Resume-ready.

---

## Architecture Overview

```
                    ┌─────────────┐
                    │   Clients   │
                    │ (Web / CLI) │
                    └──────┬──────┘
                           │ HTTPS
                    ┌──────▼──────┐
                    │  FastAPI     │
                    │  Gateway     │
                    │ (auth, rate  │
                    │  limit, SSE) │
                    └──────┬──────┘
                           │
              ┌────────────┼────────────┐
              │            │            │
        ┌─────▼─────┐ ┌───▼────┐ ┌────▼─────┐
        │ Retrieval  │ │ Rerank │ │Generation│
        │  Service   │ │Service │ │ Service  │
        │(hybrid    │ │(cross- │ │(LLM API │
        │ BM25+dense)│ │encoder)│ │ or host)│
        └─────┬─────┘ └───┬────┘ └────┬─────┘
              │            │            │
        ┌─────▼─────┐     │     ┌──────▼──────┐
        │  Qdrant    │     │     │  LLM Provider│
        │  (vectors  │     │     │  (OpenAI /   │
        │  + BM25)   │     │     │   Anthropic) │
        └────────────┘     │     └─────────────┘
                           │
                    ┌──────▼──────┐
                    │  PostgreSQL  │
                    │ (metadata,   │
                    │  eval logs)  │
                    └─────────────┘
```

---

## Milestone 0 — Repo and Foundations

```
rag-engine/
  src/
    ingestion/         # document parsing, chunking, embedding
    retrieval/         # search, reranking, fusion
    generation/        # prompt construction, LLM client, post-processing
    api/               # FastAPI routes, middleware, error handling
    config.py          # all config from env vars
  scripts/
    eval.py            # eval harness
    ingest.py          # CLI ingestion tool
    benchmark.py       # load test
  tests/
    test_chunker.py
    test_retrieval.py
    test_integration.py
  docker-compose.yml
  Dockerfile
  pyproject.toml
  .env.example
  .github/workflows/ci.yml
```

Key decisions:
- Python 3.11, pinned dependencies via pyproject.toml
- .env for secrets, never committed; .env.example committed with dummy values
- Structured logging with request-id correlation
- All config via environment variables (12-factor app)

---

## Milestone 1 — Ingestion Pipeline

### Document Parsing

| Source | Parser | Output |
|--------|--------|--------|
| PDF | pypdf or pdfplumber | Text + page number metadata |
| Markdown | python-markdown or regex | Text + heading hierarchy |
| HTML | BeautifulSoup4 | Cleaned text |
| Plain text | Read directly | Text |

Every extracted chunk carries: doc_id, title, source_url, section_heading, page_number.

### Chunking Strategies

| Strategy | When to use | Chunk size | Overlap |
|----------|-------------|-----------|---------|
| Fixed-size | Simple, fast, uniform | 300-500 tokens | 10% (50 tokens) |
| Sentence-window | Preserve sentence boundaries | 1 sentence + context window | N/A |
| Recursive | Respect document structure | 300-500 tokens | 10% |
| Semantic | Group related sentences | Variable, ~400 tokens | N/A |

Recommended: **sentence-window with recursive fallback**. Sentence-window preserves
semantic boundaries. If a sentence exceeds chunk size, fall back to recursive splitting
on headings/paragraphs/characters.

### Embedding

- Model: bge-m3 (1024-dim, multilingual, supports dense + sparse)
- Alternative: text-embedding-3-small (1536-dim, OpenAI API)
- Idempotent upsert: chunk_id = SHA256(doc_id + chunk_index + content[:100])
- Batch embedding: 32 chunks per API call to reduce overhead
- Store metadata alongside vector in Qdrant payload

### Incremental Index and Versioning

- Document versioning: store doc_version in metadata, re-embed only changed docs
- Incremental ingestion: new documents added without re-embedding existing ones
- Full re-embed: triggered when embedding model changes (backfill job)
- Delete handling: soft delete (flag in metadata), hard delete (remove from Qdrant)

### Ingestion Flow

```
Document → Parse (extract text + metadata)
  → Chunk (sentence-window, 300-500 tokens, 10% overlap)
  → Embed (bge-m3, batch of 32)
  → Upsert to Qdrant (dense vector + sparse vector + metadata)
  → Log: doc_id, chunk_count, embed_time
```

Gate: 5 different document types ingest cleanly, no lost text, per-chunk metadata intact.

---

## Milestone 2 — Retrieval

### Hybrid Search

```python
def retrieve(query: str, top_k: int = 10) -> list[Chunk]:
    # Dense retrieval (semantic similarity)
    dense_results = qdrant.search(
        collection="docs",
        query_vector=("dense", embed(query)),
        limit=50,
    )

    # Sparse retrieval (keyword matching via BM25)
    sparse_results = qdrant.search(
        collection="docs",
        query_vector=("sparse", sparse_encode(query)),
        limit=50,
    )

    # Reciprocal Rank Fusion
    fused = reciprocal_rank_fusion(
        [dense_results, sparse_results],
        k=60,           # constant for RRF
        weights=[0.3, 0.7],  # alpha for dense vs sparse
    )

    # Rerank with cross-encoder (top 50 -> top 10)
    reranked = cross_encoder_rerank(
        query=query,
        candidates=fused[:50],
        model="bge-reranker-v2-m3",
        top_k=top_k,
    )

    return reranked
```

### Why Hybrid?

- BM25 excels at exact keyword matching (policy numbers, acronyms, error codes)
- Dense excels at semantic similarity (conceptual queries, paraphrases)
- Fusion improves recall 10-15% over either alone
- Alpha tuning: 0.3 dense / 0.7 BM25 is a strong starting point

### Reranking

- Cross-encoder: processes (query, chunk) pair together for high-accuracy scoring
- Too slow for full retrieval (O(n) pairwise comparisons), perfect for reranking top-50
- Model: bge-reranker-v2-m3 (fast, multilingual)
- Latency: ~50ms for 50 chunks on CPU, ~10ms on GPU

### Config Knobs (all in YAML)

```yaml
retrieval:
  dense_top_k: 50
  sparse_top_k: 50
  rrf_k: 60
  rrf_alpha_dense: 0.3
  rrf_alpha_sparse: 0.7
  rerank_top_n: 50
  rerank_return_k: 10
  min_score_threshold: 0.25  # below this, return "no answer found"
```

---

## Milestone 3 — Generation

### Prompt Structure

```
System prompt:
  "You are a helpful assistant that answers questions about company documents.
   RULES:
   1. Answer ONLY based on the provided context chunks.
   2. Cite your sources using [doc_id] notation.
   3. If the context does not contain enough information to answer,
      say 'I don't have enough information in the documents to answer
      this question accurately. Let me connect you with a specialist.'
   4. Do not fabricate information. Do not use outside knowledge.
   5. If multiple sources conflict, note the discrepancy."

Context window:
  "Here are the relevant document chunks:
   [Chunk 1] (doc_id: policy-2024-03, section: Benefits)
   [Chunk 2] (doc_id: handbook-v2, section: PTO)"
```

### Citation System

- Each chunk carries doc_id and section in metadata
- Prompt instructs LLM to cite [doc_id] inline
- Post-generation: extract all cited doc_ids, verify they exist in retrieved chunks
- If citation cannot be verified: flag the answer as potentially ungrounded

### Guardrails

1. Input validation: max query length (500 tokens), strip special characters
2. Output safety: toxicity check on generated answer (optional, use OpenAI moderation)
3. Prompt leak detection: monitor for attempts to extract system prompt
4. Refusal handling: if no relevant context (min_score < threshold), refuse gracefully
5. Token budget: limit context to 4K tokens, answer to 1K tokens

### Structured Output

```json
{
  "answer": "Based on the documents, the PTO policy allows...",
  "citations": [
    {"doc_id": "policy-2024-03", "section": "Benefits", "score": 0.87},
    {"doc_id": "handbook-v2", "section": "PTO", "score": 0.79}
  ],
  "confidence": "high",
  "refused": false,
  "latency_ms": 1847
}
```

---

## Milestone 4 — Evaluation

### Eval Set

- 50 QA pairs, each with 3-5 ground-truth document references
- Mix: factual (30%), multi-hop reasoning (10%), unanswerable (10%)
- Stored in JSONL with question, answer, citations, difficulty

### Retrieval Metrics

| Metric | Formula | Target |
|--------|---------|--------|
| Recall@3 | (# ground-truth chunks in top-3) / (# ground-truth chunks) | > 0.65 |
| Recall@5 | Same, top-5 | > 0.80 |
| MRR | 1/Q * sum(1/rank_i for each relevant chunk) | > 0.70 |
| Context precision@3 | (# relevant in top-3) / 3 | > 0.60 |

### Generation Metrics

| Metric | Method | Target |
|--------|--------|--------|
| Faithfulness | LLM-as-judge: "Is the answer supported by the cited chunks?" (0-5) | > 4.0/5 |
| Relevance | LLM-as-judge: "Does the answer address the question?" (0-5) | > 4.0/5 |
| Citation accuracy | Automated: % of cited doc_ids that exist in retrieved chunks | > 0.95 |
| Refusal accuracy | Manual: % of unanswerable questions correctly refused | > 0.90 |

### Eval Harness

```python
def run_eval(eval_set: list[dict], rag_pipeline) -> dict:
    results = []
    for item in eval_set:
        response = rag_pipeline(item["question"])
        results.append({
            "question": item["question"],
            "retrieved_chunks": response.citations,
            "ground_truth": item["citations"],
            "recall_at_3": compute_recall(response.citations[:3], item["citations"]),
            "recall_at_5": compute_recall(response.citations[:5], item["citations"]),
            "faithfulness": llm_judge(response.answer, response.citations),
            "relevance": llm_judge(response.answer, item["answer"]),
        })
    return aggregate(results)
```

### Eval Budget

- Retrieval eval: instant (< 1s per query)
- Generation eval: ~2s per query (LLM-as-judge)
- Full 50-query eval: ~2 minutes
- Run on every model/config change, print results to README

---

## Milestone 5 — API and Streaming

### Endpoints

```
POST /v1/chat
  Body: { "query": "...", "max_tokens": 1000, "stream": true }
  Response (stream): SSE events with answer chunks
  Response (non-stream): { "answer": "...", "citations": [...], "latency_ms": 1847 }

POST /v1/search
  Body: { "query": "...", "top_k": 10 }
  Response: { "chunks": [...], "latency_ms": 120 }

GET /v1/health
  Response: { "status": "healthy", "qdrant_up": true, "version": "1.0.0" }

GET /v1/stats
  Response: { "total_chunks": 45000, "total_docs": 1200, "index_size_mb": 180 }
```

### Error Handling

```json
{
  "error": {
    "code": "RETRIEVAL_FAILED",
    "message": "Vector database connection timeout",
    "request_id": "req_abc123",
    "timestamp": "2026-09-09T10:30:00Z"
  }
}
```

### Rate Limiting

- slowAPI: 30 requests/minute per IP
- Input validation: query max 500 tokens, top_k max 50
- Request body hash logging (not content) for debugging

---

## Milestone 6 — Container and CI

### Dockerfile (multi-stage)

```dockerfile
FROM python:3.11-slim AS builder
WORKDIR /app
COPY pyproject.toml .
RUN pip install --no-cache-dir -e .

FROM python:3.11-slim
WORKDIR /app
COPY --from=builder /usr/local/lib/python3.11/site-packages /usr/local/lib/python3.11/site-packages
COPY src/ src/
EXPOSE 8000
CMD ["uvicorn", "src.api.app:app", "--host", "0.0.0.0", "--port", "8000"]
```

### CI Pipeline

```yaml
name: CI
on: [push, pull_request]
jobs:
  test:
    runs-on: ubuntu-latest
    steps:
      - uses: actions/checkout@v4
      - uses: actions/setup-python@v5
        with: { python-version: "3.11" }
      - run: pip install -e ".[dev]"
      - run: ruff check src/ tests/
      - run: pyright src/
      - run: pytest tests/ -v --timeout=30
```

### Tests

- Unit: chunker, RRF fusion, citation extraction (fast, no external deps)
- Integration: Qdrant docker-compose up, full retrieve flow
- Eval: slow, not in CI (run manually before deploy)

---

## Milestone 7 — Observability

### Structured Logging

```python
import structlog

logger = structlog.get_logger()

# Per-query log
logger.info(
    "rag_query",
    request_id="req_abc123",
    query_hash=hash(query),
    retrieval_latency_ms=45,
    rerank_latency_ms=32,
    generation_latency_ms=1200,
    total_latency_ms=1280,
    chunks_retrieved=50,
    chunks_after_rerank=10,
    min_retrieval_score=0.31,
)
```

### Metrics to Track

| Metric | Source | Alert threshold |
|--------|--------|----------------|
| p50/p99 latency | Request logs | p99 > 2s |
| Retrieval recall@5 | Weekly eval | < 0.75 |
| Error rate | Request logs | > 1% |
| Embedding drift | Weekly cosine similarity of query distributions | Drop > 0.05 |
| Qdrant memory | Qdrant metrics | > 80% of allocated |
| LLM cost | Token counting | > $50/day |

### Drift Detection

```python
# Weekly: compute mean embedding norm and cosine similarity
# of recent queries vs baseline
def check_drift(recent_queries, baseline_embeddings):
    recent_norms = [np.linalg.norm(embed(q)) for q in recent_queries]
    mean_norm = np.mean(recent_norms)
    drift = abs(mean_norm - baseline_mean_norm) / baseline_mean_norm
    if drift > 0.05:
        logger.warning("embedding_drift_detected", drift=drift)
```

---

## Milestone 8 — Rollout Plan

### Phase 1: Internal (Day 1-3)
- Deploy to staging, test with 5 internal users
- Monitor latency, accuracy, error rates
- Fix top-3 issues

### Phase 2: Beta (Day 4-7)
- Deploy to production, 10 beta users
- Collect feedback, track CSAT
- Tune retrieval alpha, rerank top_n, prompt

### Phase 3: General Availability (Day 8+)
- Full deployment, autoscaling enabled
- Monitoring dashboards live
- Runbook for common failures

### Rollback Plan
- If error rate > 5% or p99 > 5s: rollback to previous version
- Feature flags for retrieval config changes
- Qdrant snapshot before each migration

---

## The Math You Must Recite

- 768-dim x 4 bytes = ~3KB per vector; 100K chunks = ~300MB raw index
- bge-m3 1024-dim x 4 bytes = 4KB per vector; 100K chunks = ~400MB raw
- HNSW index overhead: ~1.5x raw vectors = 600MB for 100K chunks
- Token budget per query: ~500 tokens prompt + 2K context + 1K answer = ~3.5K tokens
- Cost per query (GPT-4o-mini): ~3.5K tokens x $0.15/1M = ~$0.0005 per query
- 10K queries/day = $5/day on LLM costs

---

## Interview Script

**30-second version:**
"I built a production RAG search over [domain] documents — ingestion to serving to eval to deploy.
Hybrid BM25+dense retrieval + cross-encoder reranker, grounded answering with citations,
eval scoring [X]/5 faithfulness on 50 QA pairs, Dockerized FastAPI with CI and observability,
live at [URL]."

**Deep-dive preparation:**
- Chunking strategy trade-offs (window size vs precision vs recall)
- Why rerankers (accuracy gain vs latency cost)
- Eval methodology (LLM-as-judge calibration, human eval)
- Prompt leak defense and safety gating
- Top 3 weaknesses in the design (volunteer them!)

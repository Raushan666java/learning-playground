# Production RAG Capstone — Build Spec

> The single highest-leverage artifact for all your target tiers. One project, production-grade.
> Daily budget from the roadmap: ~60 min. This is the spec — the WHAT and the acceptance gates.
> You already have `basic-rag.py` in `12-rag/practice/` — this upgrades it to deployable.

**Outcome (deadline Day 23):** a live URL, a repo with README + architecture diagram, an eval
harness with printed metrics, CI passing, and a 2-minute demo video. Resume-ready.

---

## Milestone 0 — Repo & Foundations (Day 1-2)

- [ ] Repo `rag-engine` on GitHub, README skeleton
- [ ] Python 3.11 + `.venv` + `pyproject.toml` (or `requirements.txt` pinning versions)
- [ ] `src/` layout: `ingestion/`, `embed`, `pipeline/`, `api/.Sources: no secrets in git`
- [ ] `.env` — never committed; `.env.example` committed
- [ ] sample dataset: pick something public and chunky — SEC filings, legal judgment PDFs,
  project docs (use your own `docs/courses/` if no-NET customer data)
- [ ] Logging (structlog or logging stdlib): structured, request-id tagged

## Milestone 1 — Ingestion & Chunking (Day 2-5)

- [ ] Extractor: PDF (pypdf/pdfplumber) + Markdown + text sources; keep source + page refs
- [ ] Chunker strategy: sentence-window with overlap (~10%), 300-500 tokens
- [ ] Normal steps benchmark: tokenizer choice on the same text (tiktoken vs sentencepiece) — log counts
- [ ] Unit test: chunk boundaries never split a code block/code fence/table cell
- [ ] Document metadata (id, title, source, section) flows through every chunk
- Gate: 5 diff doc types ingest cleanly, no lost text, per-chunk metadata intact

## Milestone 2 — Embedding & Vector Store (Day 5-6)

- [ ] Model choice documented: e.g. `BAAI/bge-m3` (or `text-embedding-3-small`) with the WHY
- [ ] Vector DB: Qdrant (docker-compose) — collection with 1024-dim vector + payload fields
- [ ] Idempotent upsert: no duplicate chunks on re-run (id = hash(text + doc + chunk_index))
- [ ] Hybrid: sparse retrieval (BM25 via `qdrant` built-in BM25 or `rank_bm25`) stored as sparse vector
- [ ] Store metrics: index size, docs, chunks, dedupe count
- **Demo gate:** retrieve for a known question → the right chunk in top-3

## Milestone 3 — Retrieval & Rerank (Day 8-9)

- [ ] `retrieve(query)` → dense ANN top-50 + BM25 top-50 → fused (Reciprocal Rank Fusion, k=60)
- [ ] Cross-encoder rerank top-20 → top-5 (Fast, e.g. `bge-reranker-v2-m3`)
- [ ] Threshold safety: min score cut-off else "no answer found" (don't hallucinate empty answers)
- [ ] Config: all knobs (dense overlap, top_k, rerank_batch, alpha) in a YAML
- [ ] Trace log per query: retrieval latency, rerank latency, scores (for eval + debugging)

## Milestone 4 — Generation & Eval Harness (Day 6, 15)

- [ ] LLM: OpenAI-compatible client (host, key, model in .env) — don't hardcode
- [ ] Prompt: system with identity, context window, cite-your-chunk rule, refuse outside context
- [ ] Citations: answer must cite `[doc_id]` that maps back to stored passages
- [ ] Eval harness (`scripts/eval.py`): eval set = 30 Q/A pairs, 5 ground-truth each
  - retrieval quality: recall@k (k=3,5), MRR
  - answer quality: LLM-as-judge (reference-grounded) with rubric [0-5] on faithfulness +
    relevance — store raw judgment JSON
  - grounded-ness: % answers that cite a chunk within the top-k source
- [ ] Run + log: baseline scores before rerank vs after — you will show this A/B in interviews

## Milestone 5 — API & Streaming (Day 11-12)

- [ ] FastAPI service (from `05-fastapi/practice/crud-api.py`): `POST /v1/chat`, `POST /v1/search`
- [ ] Pydantic request/response with typed models; streaming (SSE) for chat
- [ ] Error shape: 4xx/5xx JSON messages; unique request-id + trace ID
- [ ] Rate limiting (slowAPI) + input validation (trim, max seq) + guard against prompt leak
- [ ] Logging request body hashes, latency percentiles, token usage (for cost tracking)

## Milestone 6 — Container & CI (Day 13, 15-18)

- [ ] `Dockerfile` (multi-stage), `docker-compose.yml` (app + qdrant + API)
- [ ] `.github/workflows/ci.yml`: pytest + ruff + typecheck (pyright) + build image check
- [ ] Tests: unit (chunker, ranking), integration (Qdrant up, retrieve flow), eval not in CI (slow)
- [ ] Secrets: env injection, never in compose file or image

## Milestone 7 — Observability & Limits (Day 18-19)

- [ ] Instrument: per-query structured logs + metrics (latency p50/p99, retrieval n, rerank time)
- [ ] Size: store 500 queries with answers to an eval ledger (mirror the J-card format)
- [ ] Drift: track `mean_vector_norm`, `new_doc_volume` weekly (a simple script + log file)
- [ ] Error budget: p99 < 2s, availability 99.5% — write a 1-page " SLOs & what I'd fix" doc
- [ ] Load test: `k6` or a 50-request wall-clock script; record p50/p99 numbers in README

## Milestone 8 — Docs & Demo (Day 20-23)

- [ ] README: feature list, architecture mermaid (from `ai-engineering-journey` skills ✅),
  setup, env, architecture diagram, key decisions (why this chunker, why HNSW), eval table
- [ ] Blog-style "what I learned" section (interview bait + SEO; 300+ lines)
- [ ] 2-minute demo script (screen + narration) recorded to the same location
- [ ] Deployment URL live (Render / Fly.io / Hugging Face Spaces with GPU or scale-to-zero — free tier)
- [ ] Freeze: no feature does — Day 24 onward is maintenance + answers to "what would you change?"

---

## The math you must be able to recite (internally)

- 768-dim × 4 bytes = ~3KB per vector; 100k chunks ≈ 300MB index (raw) — cite RAM plan
- Eval recall computation: top-3 list / ground truth
- Token budget per query: context ~1k prompt + ~2k answer → partial LLM cost model

---

## Interview script for the project (30 sec version + deep dive)

**30 sec:** "I built a RAG search system over legal docs — ingestion to serving to eval to deploy.
Hybrid retrieval + cross-encoder reranker, grounded answering with citations, a judgment eval
scoring 8/10 relevance on my domain set, shipped as a Dockerized FastAPI service with CI and
observability, live at [URL]."

**Deep dive (be ready to be dissected):** chunking strategy and its trade-off; why rerankers instead
of a reranker — cost/latency; the exact eval methodology, test set & human ground truth; the prompt
leak + safety gating decision; the top 3 weaknesses in your current design (volunteer them!)

---

## Checklist

- [ ] M0 foundations
- [ ] M1 ingestion + chunkers
- [ ] M2 vector DB
- [ ] M3 rerank
- [ ] M4 + eval harness
- [ ] M5 API
- [ ] M6 Docker + CI
- [ ] M7 observability
- [ ] M8 docs + deploy + demo

Suggested extension (if in budget): fine-tune once on a small RLHF-style named entity task?
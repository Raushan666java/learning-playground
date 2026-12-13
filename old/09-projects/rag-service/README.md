# RAG Service — hybrid retrieval with measured evaluation

[![CI](https://github.com/Raushan666java/rag-service/actions/workflows/ci.yml/badge.svg)](https://github.com/Raushan666java/rag-service/actions/workflows/ci.yml)

A small, complete retrieval-augmented generation service: sentence-aware chunking,
hybrid retrieval (dense + BM25 fused with Reciprocal Rank Fusion), reranking,
answer generation with citations, per-stage latency, and an evaluation harness that
reports real numbers instead of adjectives.

It runs fully offline by default — no API key, no vector database, no model
download — so the test suite and the eval are reproducible on any machine.

```
40 tests passing · 18-query eval · MRR 0.866 → 1.000 from hybrid retrieval
```

CI runs the test suite on Python 3.11 and 3.12 and then applies a **quality gate**:
if MRR, nDCG or citation accuracy falls below the committed baseline, the build
fails. A retrieval project without that gate will regress quietly.

---

## Measured results

Produced by `python eval/run_eval.py` on the 6-document corpus in `data/corpus/`
(15 chunks, 18 queries, `top_k=5`). Both configurations run over the *same*
corpus and the same queries, so the delta is attributable to the retrieval design
and not to the data.

| metric | dense only | hybrid + rerank |
| --- | ---: | ---: |
| recall@5 | 1.0000 | 1.0000 |
| MRR | 0.8657 | **1.0000** |
| nDCG@5 | 0.8996 | **1.0000** |
| citation hit rate | — | 1.0000 |

Latency for the full hybrid path (embed → recall → fuse → rerank), single process,
no GPU:

| p50 | p95 |
| ---: | ---: |
| 0.34 ms | 0.46 ms |

**Read the recall@5 row honestly.** Recall is already saturated at 1.0 for the
dense baseline because the corpus only has 15 chunks and `k=5` retrieves a third of
it. Recall is therefore not a useful signal here. MRR is: it measures whether the
*correct* chunk lands at rank 1, and hybrid retrieval moves that from 0.866 to
1.000. A larger corpus would be needed to make recall meaningful, and that is the
first thing I would add.

---

## Architecture

```
                    ┌──────────────── ingest ────────────────┐
  markdown / text → │ strip markdown → sentence split →      │
                    │ overlap-aware chunking → embed →       │
                    │ vector store + BM25 corpus statistics  │
                    └────────────────────────────────────────┘

                    ┌───────────────── query ────────────────┐
  question ───────► │ embed query                            │
                    │        ├── dense cosine top-N          │
                    │        └── BM25 top-N                  │
                    │              ↓                         │
                    │      Reciprocal Rank Fusion            │
                    │              ↓                         │
                    │   rerank (RRF × coverage blend)        │
                    │              ↓                         │
                    │   answer + citations + timings         │
                    └────────────────────────────────────────┘
```

| file | responsibility |
| --- | --- |
| `app/chunking.py` | markdown normalisation, sentence splitting, overlapping chunks with offsets |
| `app/embeddings.py` | tokenizer, stopwords, conservative stemmer, hashing + OpenAI embedders |
| `app/bm25.py` | Okapi BM25 index |
| `app/store.py` | in-memory vector store with on-disk persistence |
| `app/retrieval.py` | RRF fusion, hybrid search, reranker |
| `app/generation.py` | extractive answerer (offline) and OpenAI answerer |
| `app/pipeline.py` | orchestration + per-stage timings |
| `app/main.py` | FastAPI surface |
| `eval/run_eval.py` | baseline-vs-hybrid harness |

---

## Quickstart

```bash
pip install -r requirements.txt

python -m pytest          # 40 tests
python eval/run_eval.py   # the table above

uvicorn app.main:app --reload
# http://127.0.0.1:8000/docs
```

```bash
curl -X POST localhost:8000/documents \
  -H "Content-Type: application/json" \
  -d '{"doc_id":"refunds.md","text":"Refunds are issued within 14 days of the initial charge."}'

curl -X POST localhost:8000/query \
  -H "Content-Type: application/json" \
  -d '{"question":"How long do I have for a refund?"}'
```

```json
{
  "answer": "Refund window: New self-serve subscriptions are eligible for a full refund within 14 calendar days of the initial charge.",
  "citations": ["refunds.md::p1::0"],
  "sources": [
    {
      "chunk_id": "refunds.md::p1::0",
      "doc_id": "refunds.md",
      "page": 1,
      "score": 0.8,
      "dense": 0.2134,
      "bm25": 0.9863,
      "coverage": 0.5,
      "snippet": "Refund window: New self-serve subscriptions are eligible for a full refund within 14 calendar days of the initial charge."
    }
  ],
  "timings_ms": {"embed": 0.14, "retrieve": 0.199, "rerank": 0.057, "generate": 0.078, "total": 0.482},
  "mode": "extractive"
}
```

Endpoints: `GET /health`, `GET /stats`, `POST /documents`, `POST /documents/upload`,
`POST /query`, `POST /search` (retrieval only, used by the eval harness).

Docker: `docker compose up --build`.

---

## Design decisions

**Sentence-aware chunking, not fixed character windows.** A cut in the middle of a
sentence destroys the semantic unit the embedder is trying to represent. Chunks
break on sentence boundaries and carry an overlap tail; only a pathological
single sentence longer than `chunk_size` is hard-cut.

**Hybrid retrieval.** Dense vectors handle paraphrase; BM25 handles exact tokens —
error codes, product names, IDs, `HTTP 429`. Each is weak exactly where the other
is strong, which is why running both beats either alone.

**Reciprocal Rank Fusion, not score addition.** Dense cosine similarities and BM25
scores live on incomparable scales, and the correct normalisation changes per
corpus. RRF only uses rank position, so it needs no calibration and no tuning per
dataset. It is the boring, robust choice.

**A reranker slot with a cheap default.** Stage 1 maximises recall by pulling
`candidates=20`; stage 3 maximises precision by blending the fused score with query
term coverage. In production this slot is a cross-encoder; the interface is
identical, only the scorer changes.

**Conservative stemming, deliberately not Porter.** Query and document only have to
fold *consistently* for matching to work. Aggressive stemming started merging
unrelated words on this corpus, so the rules stay narrow (plurals, `-ing`, `-ed`,
silent trailing `e`) and are covered by tests.

**Extractive answerer as the default.** Deterministic, zero cost, no network, so
tests and eval are reproducible without an API key. `RAG_ANSWERER=openai` swaps in
the real model behind the same interface and return shape.

**Per-stage timings in every response.** "Why is it slow" is the first production
question, and it is unanswerable if the pipeline reports only a total.

---

## Evaluation

`eval/dataset.jsonl` holds 18 questions, each labelled with the document that must
be retrieved. The harness runs both configurations per query and reports recall@k,
MRR and nDCG@k (binary relevance), plus latency percentiles for the hybrid path.

```bash
python eval/run_eval.py
python eval/run_eval.py --json      # machine-readable
python eval/run_eval.py --top-k 3
python eval/check_quality.py        # the CI gate, runnable locally
```

Adding a labelled question is one JSON line. The metrics are computed from
`expected_doc` alone, so the same harness works on a larger corpus without changes.

---

## What the work actually caught

Three defects were found by using the service, not by reading it:

1. **Markdown headings leaked into answers** (`## Refund window`). Fixing it as a
   standalone sentence made things *worse* — short heading sentences contain every
   query term, so they outranked the real answer. Headings are now colon-terminated
   and merged into their section body.
2. **Stopwords caused cross-document contamination.** "how long do I have to ask for
   a refund" matched "Do not open a public support ticket" on the words *do / to / a
   / for*. Function words are now excluded from scoring.
3. **The stopword fix exposed a matching gap.** "refund" no longer matched
   "Refunds", because there was no stemming at all. A regression test caught it.
4. **Stemming then cost 4× latency** (0.91 ms → 3.93 ms p50), because the same chunk
   text was re-tokenised on every query. Memoising the per-chunk token set brought
   it to 0.34 ms — below the original.

Each fix has a regression test. That is why there are 40 and not 31.

---

## Limitations

- **The corpus is small.** 6 documents and 15 chunks saturate recall@5, so only MRR
  and nDCG carry information. The eval harness is corpus-agnostic; it needs a larger
  labelled corpus to say anything about recall.
- **The extractive answerer has no synonym knowledge.** It selects sentences by
  query-term overlap, so it fails where the answer shares no vocabulary with the
  question. Example: "what HTTP status code do I get when I hit the rate limit?"
  returns the batch-endpoint sentence rather than the sentence containing `429`.
  The OpenAI path does not have this limitation; the extractive path is a
  deterministic stand-in so that the plumbing and citations can be tested offline.
- **The reranker is lexical, not semantic.** A cross-encoder would handle
  paraphrase; the interface is ready for one, but it is not implemented.
- **BM25 is refit on every write.** Corpus-wide statistics make incremental updates
  awkward, so correctness beats microseconds here. At production scale this becomes
  an incremental index or an external search engine.
- **The vector store is in-process and brute-force.** Fine for hundreds of thousands
  of chunks (a single matmul); not a substitute for pgvector or Qdrant. The interface
  is narrow enough to swap.
- **Single-document answers.** Follow-up sentences are restricted to the document
  that supplied the primary answer, which prevents incoherent stitching but also
  rules out genuine multi-document synthesis.
- **No streaming, no conversation memory.** Each query is independent.

---

## Configuration

All settings are environment variables with the `RAG_` prefix; see `.env.example`.

| variable | default | meaning |
| --- | --- | --- |
| `RAG_EMBEDDING_PROVIDER` | `hashing` | `hashing` (offline) or `openai` |
| `RAG_ANSWERER` | `extractive` | `extractive` (offline) or `openai` |
| `RAG_CHUNK_SIZE` | `800` | characters per chunk |
| `RAG_CHUNK_OVERLAP` | `120` | overlap tail between chunks |
| `RAG_TOP_K` | `5` | chunks sent to the answerer |
| `RAG_CANDIDATES` | `20` | stage-1 recall depth before reranking |
| `RAG_RRF_K` | `60` | RRF smoothing constant |
| `RAG_RERANK_WEIGHT` | `0.4` | weight of lexical coverage in the reranker |
| `RAG_API_KEY` | unset | if set, `X-API-Key` is required on write and query endpoints |

## Test suite

```bash
python -m pytest -v
```

40 tests across chunking, embeddings/stemming, BM25, fusion/reranking, and the HTTP
API (health, stats, ingest, query, search, uploaded documents, API-key enforcement).
Every bug fix listed above has a test that fails without the fix.

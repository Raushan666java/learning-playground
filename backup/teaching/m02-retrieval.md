# Module 2 — Retrieval engineering (RAG without magic)

Artifact: `09-projects/retrieval-lab/` — 35 tests, measured numbers. That repo's
README is the full lesson; this file is the spine and the interview version.

---

## 2.1 Why RAG exists at all

An LLM knows what it was trained on and what is in its context window. Your
company's refund policy is in neither. Fine-tuning teaches *style*, not
*facts*. So: find the relevant text, put it in the context, let the model
answer **with citations**. Retrieval is the part that decides whether the
answer can even be correct.

## 2.2 The pipeline

```
ingest:  documents -> pages -> chunks -> index (lexical + vector)
query:   question -> retrieve top-k -> (dedupe) -> prompt -> LLM -> cited answer
```

Every failure you will ever debug lives in one of those stages. Diagnose in
order: was the right chunk retrieved? no -> chunking/retrieval. yes, wrong
answer -> prompt/generation.

## 2.3 Chunking is a trade

| strategy | fixes | costs |
|---|---|---|
| fixed size | simple | splits sentences and tables at arbitrary offsets |
| fixed + overlap | boundary bug | +20% storage; same passage can fill 2 of your top-4 slots (deduplicate!) |
| structural (paragraphs, pack, cap) | keeps tables whole | ~40 lines more code; oversized paragraphs still cut |

Measured on the 11-page lab corpus: structural gave the best MRR (0.89) at a
quarter of overlapping's storage (27 vs 54 chunks), equal recall. Overlap
bought nothing. Name the trade, not the setting.

## 2.4 BM25 in three ideas

```
score = Σ IDF(t) · tf·(k1+1) / (tf + k1·(1 − b + b·len/avg_len))
```

1. **IDF** — rare words locate documents. Floor it: terms in >half the corpus
   go negative and would actively repel good hits.
2. **b (0.75)** — long documents match by luck; normalise by length.
3. **k1 (1.5)** — saturation: the 10th repetition adds ~nothing.

Plus the detail that wins interviews: keep `E4021` whole when tokenising —
splitting the code destroys the only meaningful token. BM25 is a filter, not a
fallback: unmatched query -> zero results, not garbage.

## 2.5 Vector search, honestly

```
text -> embed -> L2-normalise -> cosine (dot product) -> top-k
```

The lab uses feature hashing (blake2b, 512 buckets, signed, unigrams+bigrams):
a **lexical** vector space — it knows which words you used, not what you meant.
Swap in text-embedding-3-small and ONLY `embed()` changes. Cosine, the index,
top-k are identical. So "which model" is the small question; "how do you
search" is the big one (brute force to ~100k, then HNSW/IVF — approximate,
trading a little recall for latency).

Known failure, found by the lab: `refund` vs `refunds` are different tokens —
a lexical space cannot know they're related. Morphology is a vocabulary
problem, not an algorithm problem.

## 2.6 Hybrid = RRF

BM25 scores (14.2) and cosine (0.83) are not one scale; averaging is untunable.
Reciprocal Rank Fusion drops scores, keeps ranks:

```
score(d) = Σ_rankers 1/(60 + rank)
```

One line of arithmetic, no calibration, any number of rankers. The detail that
separates real from fake: each ranker retrieves a pool (3x k) before fusion, or
you discard exactly the signal RRF exists to use.

## 2.7 Evaluation, the non-negotiable

Ground truth at page level (chunk ids change with strategy; pages don't).

- **Recall@k** — right page anywhere in top-k. The RAG metric: unretrieved
  means unanswerable.
- **MRR** — 1/rank of the first hit. Rewards putting it first; lower MRR burns
  context tokens per query.

Lab results (27 chunks, 14 questions): all retrievers 0.93 recall; MRR BM25
0.89 / vector 0.82 / hybrid 0.89. One question fails for everyone —
"Is a personalised item returnable?" shares no tokens with the answer
("Customised and made-to-order items are not eligible for return").

The benchmark that scores 1.00 is broken (top-4 of 11 chunks covers 36% of the
corpus). Tighten until it can fail, then fix failures by vocabulary (query
expansion) or a reranker (cross-encoder over the top-20) — never by raising k
alone: raising k costs tokens linearly and feeds the model more distractors.

## Exercise (assigned, yours)

Fix the failing question in retrieval-lab without raising k. Query expansion or
reranker. Measure before/after; add a test that fails today. **Your code.**

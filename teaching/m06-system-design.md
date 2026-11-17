# Module 6 — System design for LLM apps

The round that upgrades seniority. The MOCK-01 Q4.1 question: document Q&A for
50,000 PDFs, 500 concurrent users, multi-tenant. What a 4+ answer contains —
and the numbers to say out loud.

---

## 6.1 Answer with numbers or don't answer

Bad: boxes and arrows. Good: boxes, arrows, and arithmetic. Estimate first:
50k PDFs × 50 pages × ~2k chars/page ≈ 5 GB text; ~2M chunks at 1k chars.
Embedding at ~$0.02/M tokens ≈ small one-time cost — ingestion is a batch job,
not a live dependency. Retrieval over 2M vectors is fine in-process with an ANN
index; the design problem is NOT scale of vectors, it is tenancy, freshness,
latency and cost.

## 6.2 Ingestion is async and idempotent

```
upload -> object store -> queue -> worker pool -> parse/chunk/embed -> index
```

- Queue between upload and processing (your Laravel horizon instinct — same
  pattern, SQS/Redis).
- **Idempotent re-indexing keyed by document hash**: re-upload = delete old
  chunks by doc_id, insert new. Retry-safe, no duplicate chunks.
- Version the index (index-v2, flip pointer) so re-embedding all documents
  never takes the service down.
- Parsing is the flaky part (OCR!), not the maths — isolate it, retry it,
  monitor it.

## 6.3 Tenancy: namespace vs filter — choose one and say why

- **Namespace per tenant** (separate index/collection): strongest isolation,
  simpler authz (tenant maps to namespace), costs more (index per tenant,
  no sharing of cached global state). Right for strict enterprises.
- **tenant_id filter on every query**: cheaper, one index; one missing filter
  = data leak. Requires a defensive layer: repository that cannot issue a
  query without tenant_id.

At MNC scale with compliance talk in the room: namespace for docs, and even
then assert tenant in code, not just config.

## 6.4 Serving path and p95

```
query -> auth -> tenant resolve -> cache? -> retrieve (hybrid) -> rerank -> LLM
```

- Cache embeddings of repeated queries and cache whole answers to frequent
  questions (support bots have a heavy-tailed FAQ: top 100 questions cover a
  double-digit % of traffic).
- Keep vector search in-process (ANN) so retrieval p95 is tens of ms; the LLM
  call is the p95 — measure first-token and total separately.
- Rerank only when the two rankers disagree (latency budget discipline).

## 6.5 Cost control is a design input

- Per-tenant token budget and cost dashboard (abuse is a tenant, not a hacker).
- Model routing: small model first; escalate on complexity/failure. Big model
  for the 5% that needs it.
- Context budget: top-k is tokens; every extra chunk is billed every call —
  this is why reranking beats raising k (quality per token, not k).
- Cache stable prompt prefix (system + policy) for prompt-cache pricing.

## 6.6 What you monitor (say the list)

1. p95 latency (retrieval vs LLM separated)
2. tokens + cost per request, per tenant
3. Recall@k on the golden set, run in CI against the *live* index
4. refusal rate and faithfulness sample
5. ingestion lag (upload -> searchable), parse failure rate
6. uptime of the dependencies that are not the LLM (queue, store)

## 6.7 The one-paragraph answer to memorise

> Ingestion is async: upload to object store, queue, worker pool, idempotent
> re-index keyed by document hash, with a versioned index so re-embedding never
> takes the service down. Tenancy by namespace with a tenant assert in the
> repository layer — a missing filter is a leak, so the code cannot issue an
> unscoped query. Serving is hybrid retrieval in-process with an ANN index,
> answer cache for the FAQ head, rerank only when rankers disagree. Cost is
> controlled by per-tenant token budgets and small-model-first routing.
> Monitored: p95 by stage, cost per tenant, Recall@5 on a golden set run
> against the live index, refusal rate, and ingestion lag.

## Exercise

Write the one-page design doc for Q4.1 with YOUR numbers (use the estimate
above, adjust), then answer it cold in the next mock.

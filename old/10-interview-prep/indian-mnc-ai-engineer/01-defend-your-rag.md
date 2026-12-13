# Lesson 1 — Defend your RAG

**Time:** 90 minutes.
**Why first:** this is round 2 of every Indian MNC AI interview, and it decides the offer. The DSA
screen gets you into the room; this round gets you the salary.

You built the RAG assistant. You know it works. What you have not done is **defend the numbers**.
Interviewers attack exactly four things, in this order:

1. chunk size and overlap
2. top-k
3. the embedding model
4. what happens when retrieval returns the wrong page

If you answer those with "that's what the tutorial did", you are a 3-year candidate. If you answer
with a reason, a number, and a failure mode, you are a 6-year candidate at the same table.

---

## 1. The chunking math you must be able to do out loud

Your resume says: **1,000-character chunks, 200-character overlap**.

### Chunk size

```
1,000 characters ≈ 250 tokens   (English: ~4 characters per token)
```

So a 40-page PDF at ~1,800 characters per page is ~72,000 characters → **72 chunks**, or
**90 chunks** after 20% overlap inflates the count. That is your vector store size. Say the number
in the interview. "About 90 vectors per document" is a real answer; "a bunch" is not.

Why 250 tokens and not 128 or 2,000?

| Chunk size | What you gain | What you lose |
|---|---|---|
| 128 tokens (~500 chars) | Precise retrieval, low noise | Answer split across chunks; LLM lacks context to answer |
| **250 tokens (~1,000 chars)** | One coherent paragraph, usually self-contained | Tables and lists still split |
| 1,000 tokens (~4,000 chars) | Rich context | Retrieval dilutes: one chunk covers three topics, so the embedding matches two of them and pollutes the prompt |

**The principle:** chunk size is a trade between *retrieval precision* and *answer completeness*.
Small chunks retrieve better and answer worse. 250 tokens is the common default because a
paragraph is the smallest unit that usually contains a complete thought.

**What you should say when pushed:** "1,000 characters is a paragraph. It is the smallest unit that
usually answers a question by itself. If the documents were legal contracts I would drop to 500
and add sentence-window retrieval. If they were transcripts I would chunk by speaker turn, not by
character count."

That last sentence is the one that impresses. It shows you know chunking is content-dependent.

### Overlap

200 / 1,000 = **20%**.

Overlap exists for one reason: a sentence that straddles the boundary is otherwise lost to both
chunks. The cost is storage and duplicate retrieval — two near-identical chunks can both enter the
top-4, wasting half your context budget.

| Overlap | Effect |
|---|---|
| 0% | Boundary sentences lost |
| 10-20% | Boundary safe, ~20% storage increase — **your choice** |
| 50% | Most chunks near-duplicates; top-4 becomes top-2 useful + 2 redundant |

**Failure mode to name:** with 20% overlap you can retrieve the same paragraph twice in the top-4.
You did not deduplicate. That is a real bug in your current implementation, and admitting it before
the interviewer finds it converts a weakness into evidence of judgment.

### The fix you would ship

```python
# structural chunking beats fixed-size chunking on real documents
# split on headings first, then sentences, then hard-cap at 1,000 chars
```

Say "semantic or structural chunking is the upgrade" and you have answered the follow-up before it
is asked.

---

## 2. Top-k = 4, and the context budget arithmetic

Your resume says: **top-4 similarity search**.

```
4 chunks × 250 tokens = 1,000 tokens of retrieved context
```

Add the system prompt (~200) and the question (~50) and you are at ~1,250 input tokens per request.
That number is why you can run this cheaply, and it is the number an interviewer wants to hear when
they ask "what does a request cost you?"

Why not top-10?

| k | Retrieved tokens | Effect |
|---|---|---|
| 1 | 250 | Misses multi-part questions |
| **4** | **1,000** | Covers most single-fact questions, cheap — **your choice** |
| 10 | 2,500 | Recall improves, but irrelevant chunks **dilute attention** and cost 2.5x |
| 20 | 5,000 | Retrieval noise dominates; answers get worse, not better |

**The counter-intuitive fact worth stating:** more context is not better. Beyond roughly 5-8 chunks
on a single-fact question, added chunks reduce answer accuracy because the model attends to
irrelevant text. This is why reranking beats raising k.

**What you should say:** "Top-4 is a budget decision, not an accuracy decision. It is 1,000 tokens
of context. If recall were the problem I would not raise k to 10 — I would add a reranker over
top-20 and keep the prompt at 4."

That sentence distinguishes you instantly. Almost nobody at 3 years knows that reranking is the
correct answer to "recall is low", not "increase k".

---

## 3. The embedding model

You use OpenAI embeddings. The interviewer will ask: *why that one, and what is it doing?*

What embeddings actually are: a model maps text to a vector (1,536 dimensions for
`text-embedding-3-small`) such that **semantically similar text lands close together** under cosine
similarity. It is trained on pairs of text that should be close, so it encodes *meaning*, not
keywords.

The consequence you must be able to state:

> Dense embeddings are bad at exact strings and rare tokens. A part number, an error code, a
> surname, a contract clause number — these carry almost no semantic gradient, so the vector is
> near-meaningless for them.

That is why hybrid search exists: **BM25 (keyword) + dense (semantic), merged**. If a user asks
"what does error E4021 mean", BM25 finds `E4021` and dense search does not.

**Your honest position:** you use dense-only. That is fine for prose PDFs and it is a real gap for
structured documents. Say both halves.

---

## 4. The five failure modes, and the sentence that fixes each

Interviewers do not ask "does it work". They ask variations of "when does it break". Have these
ready.

| Failure | Symptom | Your answer |
|---|---|---|
| **Answer split across the boundary** | "The document doesn't say" when it does | Raise overlap, or sentence-window retrieval: retrieve the chunk, expand to neighbours |
| **Duplicate chunks in top-4** | Two near-identical contexts | Deduplicate by content hash before building the prompt |
| **Dense-only misses exact tokens** | Part numbers, error codes, names | Hybrid search: BM25 + dense, reciprocal rank fusion |
| **Table flattened to text** | Numbers come back wrong | Table-aware extraction; keep tables as structured rows, not prose |
| **Retrieval right, answer wrong** | Correct page cited, wrong sentence used | This is a *prompt* failure, not retrieval. Add a "quote the supporting sentence first" instruction |

The last row matters most. **Separating retrieval failure from generation failure is the skill.**
When your answer is wrong, the first question is always: was the right chunk in the context? If yes,
your prompt or model failed. If no, your retrieval failed. Different fixes.

Your `cannot-answer` rule handles the case where retrieval returns nothing useful. It does **not**
handle retrieval returning the wrong thing confidently. Name that limit.

---

## 5. The evaluation answer — and this is the one that gets you hired

Every posting in your shortlist asks for retrieval quality measurement. You currently have none.
Do not fake it. Say this:

> "I have not measured Recall@5 yet. The harness I would build: 20 questions with the known correct
> page as ground truth, run retrieval for each, count how often the correct chunk appears in the
> top 5. That gives Recall@5. Then a faithfulness check — does the answer's cited page actually
> contain the claim. Without those two numbers I cannot tell you whether an improvement is real,
> which is why my next commit is the eval, not another feature."

That answer is *stronger* than a fake metric, because it proves you know what evidence looks like.

Definitions, so you use them correctly:

- **Recall@k** — of all relevant chunks, how many appear in the top k. The metric that matters for
  RAG, because a missing chunk can never be answered.
- **Precision@k** — of the k retrieved, how many are relevant. Matters for cost and attention
  dilution, not correctness.
- **MRR** — 1/rank of the first relevant result. Good when one chunk answers.
- **Faithfulness / groundedness** — is every claim in the answer supported by the retrieved context.
  Catches hallucination that retrieval cannot.

---

## 6. The fifteen questions, with the shape of a good answer

Answer each in 60-90 seconds using the three-part rule: **decision → reason with a number →
failure mode.**

1. Walk me through your RAG pipeline end to end.
2. Why 1,000-character chunks?
3. Why 20% overlap?
4. What happens if a table is split across two chunks?
5. Why top-4 and not top-10?
6. Which embedding model, and why?
7. Cosine vs dot product — does it matter?
8. What do you do when retrieval returns nothing relevant?
9. What do you do when retrieval returns the *wrong* thing confidently?
10. How would you improve recall?
11. How would you measure whether your RAG is good?
12. How would you cut cost per query by half?
13. What changes if the corpus is 10 million documents?
14. What changes if the documents are in Hindi and English?
15. You said page-level citations. How do you keep page numbers correct after chunking?

Question 15 is a trap. The answer is: **you attach page metadata to each chunk at ingestion time**
(you did), so the page travels with the chunk and survives retrieval. If you had computed the page
after retrieval by searching the text, it would break on duplicate text. Say the mechanism, not the
outcome.

---

## 7. Your homework, in order

1. Write the 15 answers down. Not mentally — written, 60-90 seconds each.
2. Record yourself answering 5 of them. You will hear the hedging.
3. Build the eval harness (lesson 3). Two numbers on the resume beats ten rehearsed answers.
4. Then take the mock in `MOCK-01-interview.md`.

---

**Next:** `02-defend-your-agent.md` — the tool loop, guardrails, idempotency, and why "the model
asked for it" is never a defence.

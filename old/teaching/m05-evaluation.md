# Module 5 — Evaluation: the skill that decides the Deloitte interview

Every tier-1 posting asks for it; your resume currently has the architecture
but not the proof. This module is short and heavy because it is the ₹12 → ₹25
LPA lever.

---

## 5.1 Why evals exist

Demos lie. A demo is 5 hand-picked queries. An eval is a fixed, labelled set
run on every change, so "it feels better" becomes a number that can move down
without anyone noticing. You cannot own cost, latency, or quality without
measuring; therefore evals are the entry ticket to owning anything.

## 5.2 The golden set

20–50 real questions with the correct answer/source labelled. Sources:
support tickets, the client's FAQ authors, your own failing queries.
Freeze it. Never tune against it casually — it is a ruler, not a target.

## 5.3 Retrieval metrics (you have these)

- **Recall@k** — right page anywhere in top-k. Unretrieved = unanswerable.
- **MRR** — rank quality. Context tokens are money; rank 1 is cheaper than rank 4.

Run them per strategy change (chunk size, k, retriever, reranker). The lab
shows the discipline: 0.93/0.89 with a named failing question beats "works
great".

## 5.4 Generation metrics

- **Faithfulness** — is every claim supported by the retrieved context?
  (Hallucination detector; the metric clients actually fear.)
- **Answer relevance** — does it address the question?
- **Refusal rate** — % of questions the system declines instead of guessing.
  In a support bot, low recall with honest refusal beats high confidence with
  the wrong page.

Home-made version, before any framework: extract claims from the answer, ask
a strong model "is this claim supported by the context? yes/no" per claim.
That is LLM-as-judge in its honest form.

## 5.5 LLM-as-judge, without fooling yourself

A judge model with a rubric:

```python
verdict = judge(question, context, answer, rubric=SCORED_RUBRIC)  # 1-5, cite reasons
```

Known biases: judges prefer longer answers, prefer their own style,
grade-inflate. Mitigate: pair-wise comparisons instead of absolute scores,
randomise order, spot-check 10% by hand. Judge scores are for trends and
regressions, not for billing the client on quality.

## 5.6 Observability: traces are evals in production

Langfuse (open-source, named in the Deloitte JD) or LangSmith: instrument the
assistant so every run records query, retrieved chunks, prompt, answer, tokens,
cost, latency. Then production itself becomes a labelled dataset — every bad
answer is a future golden-set row with one click.

The resume sentence this buys: "wired Langfuse tracing; p95 latency and cost
per query tracked; Recall@5 measured on a 50-question golden set." That
sentence is in ₹25 LPA job descriptions verbatim.

## 5.7 Prompt regression tests

Prompts are code; changes need tests. Keep a small suite: 10 fixed cases that
assert structure (cites present, refusal format, JSON valid) — run on every
prompt change, like CI. Failing a regression test on a "harmless wording
tweak" is how you learn prompts are not harmless.

## Exercise (assigned, yours)

Build a 20-question golden set on 10 real PDFs; report Recall@5, MRR, and
refusal rate. Add Langfuse tracing to one service. **Your code and your
numbers.**

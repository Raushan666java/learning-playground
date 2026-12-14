# Mock interview 01 — AI Engineer, Indian MNC, 3 years

**Format:** same as the real thing. Five stages, ~55 minutes.
**How to take it:** answer out loud or in writing, one question at a time. Do not read ahead. The
interviewer (me) probes on weak answers the way a real one does, and does not move on until the
answer is either solid or clearly failing.

---

## Scoring rubric

Every answer is scored 1-5 on two axes. Both matter.

| Score | **Technical accuracy** | **Communication** |
|---|---|---|
| 1 | Wrong, or invents facts | Rambles, no structure, never lands |
| 2 | Partially right, major gap unacknowledged | Answer buried, needs three follow-ups |
| 3 | Correct but shallow, no trade-offs | Structured but generic |
| 4 | Correct, names trade-offs, gives a number | Decision first, then reason, then failure mode |
| 5 | Correct, quantified, names the failure mode **and** the alternative it beats | Crisp enough to write down |

**Hire bar at 3 years: average 3.5+, no 1s.** A single 1 on a core project question is usually a
reject at this band, because it means a resume claim is not real.

---

## Stage 1 — Screen (5 min)

**Q1.1** Walk me through your background in 90 seconds.
**Q1.2** You have three years of backend and about eighteen months of AI. Why should we hire you as
an AI engineer rather than a backend engineer who read a tutorial?

*What is being tested:* whether you own the transition honestly. The winning shape is
"backend is my strength, LLM systems is my specialty, and the combination is what you need for
production LLM work". The losing shape is claiming four years of AI.

---

## Stage 2 — Project deep dive (25 min)

This is the round that decides the offer.

**Q2.1** Describe your RAG assistant. What does a request do, step by step, from upload to answer?
**Q2.2** Why 1,000-character chunks?
**Q2.3** Why 20% overlap, and what does it cost you?
**Q2.4** Why top-4? Walk me through the token budget.
**Q2.5** A user asks about a table on page 12 and gets a wrong number. Where do you look first?
**Q2.6** How would you know if your retrieval got better?
**Q2.7** You said the assistant refuses when it can't answer. What happens when it answers
confidently from the wrong page?
**Q2.8** How would you halve the cost per query without hurting quality?

**Q2.4 is the filter.** Candidates who say "more chunks is better" fail. Candidates who say
"reranking beats raising k" pass.

**Q2.5 is the separator.** The answer is a *diagnostic order*: was the right chunk retrieved? If no →
chunking/retrieval. If yes → prompt/generation. Candidates who jump to "I would improve the prompt"
without checking retrieval have never debugged a real RAG system.

---

## Stage 3 — Agent design (15 min)

**Q3.1** You built a telecalling agent with a 9-state machine. Why a state machine instead of just
prompting the model to behave?
**Q3.2** The model asks to refund 1,200 rupees but the limit is 100. What happens?
**Q3.3** The model calls the same refund tool twice because of a retry. What goes wrong, and how do
you prevent it?
**Q3.4** How do you stop an agent loop that never terminates?
**Q3.5** A tool throws an exception. Kill the request, or return the error to the model?

*Key answers:* guardrails in code not prompts; idempotency key on write actions; `max_steps` plus a
token budget; return errors as data so the model can recover.

**Q3.3 is where senior candidates separate.** Duplicate refunds are the bug that costs real money,
and almost no 3-year candidate has thought about it.

---

## Stage 4 — System design (15 min)

**Q4.1** Design a document Q&A service for 50,000 PDFs, 500 concurrent users, multi-tenant. Walk me
through ingestion, retrieval, and what you would monitor.

*What a 4+ answer contains:*
- Ingestion is async: queue, worker pool, idempotent re-indexing keyed by document hash
- Tenant isolation: namespace per tenant in the vector store, or a `tenant_id` filter — and say
  which you choose and why
- Retrieval: cache embeddings, cache frequent queries, keep the vector search in-process for p95
- Cost control: per-tenant token budget, model routing (small model first)
- Monitoring: p95 latency, tokens per request, Recall@k on a golden set, refusal rate, cost per tenant

*Fail shapes:* drawing a box diagram without numbers; ignoring multi-tenancy; no mention of
monitoring or cost.

---

## Stage 5 — Behavioural and close (10 min)

**Q5.1** Tell me about a production incident you owned.
**Q5.2** You are 3 years in and the AI role is a title change without a seniority jump. How do you
feel about that?
**Q5.3** What is your notice period, and what compensation are you targeting?

*Q5.3:* answer with a band, not a number, and anchor on market rate rather than your current salary.
"INR 12-16 LPA depending on the role scope" at 3 years with LLM projects is defensible in Bengaluru
and Hyderabad.

---

## After the interview

You get: per-answer scores, the three answers that would have lost you the offer, and the single
highest-leverage fix before the next mock.

The score is not the point. The point is that after two mocks, no question in this list should
still surprise you — and by then the answers are yours, not mine.

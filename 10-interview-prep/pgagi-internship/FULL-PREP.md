# PGAGI AI Architecture Intern — COMPLETE interview preparation

Companion to `PGAGI-architecture-intern.md` (the map). This file is the full
preparation: every likely question, with model answers in your voice, anchored
to YOUR projects. CV: `09-projects/cv/main_pgagi_ai-architecture-intern.md`.

How to use: read once fully, then rehearse Part 1 answers OUT LOUD. Anything
you can't say out loud isn't prepared yet.

---

# PART 1 — Round-by-round, with model answers

## Round 1 — Screening (~20 min)

### Q1. "Tell me about yourself." (90 seconds, memorise the shape)

> "I'm Raushan, three years of production backend engineering — currently at
> Givni in Patna, where I own a multi-tenant Laravel SaaS end to end: Docker,
> Nginx, payments, releases. Over the last eighteen months I've been building
> AI systems in Python: a RAG document assistant with page-level citations, a
> speech-to-notes pipeline with validated JSON contracts, and an AI telecalling
> platform with a nine-state conversation machine where the carrier and the
> model are both replaceable by design. I modelled its cost per call — six
> rupees managed versus eighteen paise self-hosted — and that kind of
> architecture-versus-cost thinking is what I want to do as a career. I've
> already done one internship-to-production conversion at Digital Innovations
> in Gurugram, and I'm here to make this one convert too — working with your
> architects on client-facing AI systems."

Shape: who I am → what I've shipped → what I want → why you. 90 seconds, no
apologies, no rambling.

### Q2. "You have 3 years of experience. Why an internship?"

> "Because I'm making a deliberate switch into AI engineering, and what I'm
> missing isn't coding — it's exposure to how architects scope and design
> client-facing AI systems for real requirements. I've shipped four LLM
> systems on my own stack; now I want to learn the discipline of doing it
> under an architect, on client problems, at consultancy speed. My first
> internship converted into a full role, and I intend the same here."

Then STOP. Don't fill silence. Don't mention the pay.

### Q3. "Walk me through one project." (the 2-minute telecalling version)

> "Problem: outbound calling for lead qualification is expensive — ₹6.75 per
> call on managed APIs. Architecture: I put two abstractions at the core — a
> TelephonyProvider interface, so Bland.ai is implemented and Twilio/Exotel
> plug in, and an LLM layer that falls back from OpenAI to self-hosted Ollama,
> which takes it to ₹0.18. Behaviour: a nine-state conversation machine so
> illegal transitions are unrepresentable and every edge is testable. Safety
> lives in code, not prompts: DND, frequency caps, calling-hours and budget
> guards auto-pause campaigns. The trade I'd highlight: I chose deterministic
> state control over prompt freedom — prompts control wording inside a state,
> the machine controls the flow. It's slower to build and it never fails
> nondeterministically."

### Q4. "Why PGAGI? / Why Bangalore?"

> "The role is architecture work on client systems — that's the exact
> apprenticeship I'm looking for, and Bangalore is where that density is.
> I'm available on-site for the full six months."

### Q5. Logistics. Notice period: you're at Givni — resolve the arrangement
BEFORE the interview (resignation, leave, or buyout). Say one clean sentence:
"I can join on [date]; I'm managing my release with my current employer."

## Round 2 — Technical (~40 min)

### A. AI concepts — the crash sheet answers (2–3 sentences each)

**What is an LLM / how does it work?**
A transformer trained on huge text corpora to predict the next token. It has
no memory of facts outside its weights and its context window — which is
exactly why retrieval exists: to put your data into the context.

**What is RAG and why not fine-tune instead?**
Retrieval-Augmented Generation: find relevant text, put it in the context,
generate with citations. Fine-tuning teaches style and format, not facts —
facts change (pricing, policies) and retraining is slow and costly. RAG:
update the index, answers update instantly, sources are auditable.

**What is a token / embedding?**
A token is a chunk of text (~4 chars English) — models bill and compute in
tokens. An embedding is a vector representing text meaning; similar meanings
sit close together. My RAG assistant embeds chunks into ChromaDB and searches
by similarity.

**What is temperature?**
Randomness of sampling. 0 for factual RAG and extraction — my telecalling
outcomes run at low temperature deliberately. 0.7+ only for creative
generation.

**What is hallucination and how do you fight it?**
The model asserting things not in its knowledge or context. My defences: an
explicit cannot-answer rule in the RAG prompt, page-level citations so
answers are checkable, and structured JSON with Pydantic validation so
malformed output is caught, not trusted.

**Vector databases — which, and why?**
ChromaDB in production use — simple, embeds metadata with vectors, local
hosting. The design question is scale and tenancy: brute-force scan to ~100k
vectors, then ANN (HNSW/IVF) — trading a little recall for latency. I also
self-hosted a memory server to avoid managed-DB cost.

**What are AI agents?**
An LLM in a loop with tools: model emits a tool-call request, your code
executes and returns the result, model continues until done. I built one
framework-free — 15 tests — because I wanted to own the loop, not inherit a
framework's behaviour. Frameworks (LangChain/LangGraph) wrap this same loop.

**Prompt engineering — is it just writing?**
Structured work: system-prompt templating, structured JSON output via schema
(not hoping), temperature control, few-shot examples. And the rule I follow:
prompts express intent, CODE enforces limits — a prompt saying "never refund
over 100" will be violated; a guard in the refund function won't be.

**How do you evaluate an LLM system?**
Retrieval: Recall@k and MRR on a labelled golden set — my lab runs 14
questions across 3 chunking strategies and 3 retrievers, 35 tests. Generation:
faithfulness (is every claim in the retrieved context?) and refusal rate.
Production: traces — query, chunks, tokens, cost, latency per run (Langfuse).

**TensorFlow/PyTorch/Keras — your experience?** (the honest line, pre-agreed)
> "My depth is the LLM-application layer — retrieval, tool calling,
> evaluation, deployment. I understand conceptually what training involves —
> data, loss, epochs, GPU memory — but I haven't trained models in production.
> If the role needs it, I learn fast: FastAPI, ChromaDB and n8n went from zero
> to production for me in months."
Then redirect to strength: "May I show you the architecture side instead?"

**What are tokens' cost implications? / cost of an LLM call?**
cost = prompt_tokens × in_rate + completion_tokens × out_rate, per million.
Prompt includes system + history + retrieved context EVERY call — retrieval
makes each turn bigger, so top-k is a cost decision. Cache the stable prefix;
route small model first.

**SQL / data structures basics** (they list "data structures" in the JD):
- HashMap/dict: O(1) lookup — counting, dedup, seen-sets.
- Two pointers: sorted arrays, pair problems.
- Sliding window: longest/shortest substring satisfying a condition.
- Stack: matching/nesting (parentheses, undo).
- BFS vs DFS: shortest unweighted path = BFS; explore-all/deep = DFS.
If asked to code: dict + loop problems in clean Python with type hints.

### B. Design problems — practise these three OUT LOUD

**D1. "Design an AI support chatbot for an e-commerce client."**
Numbers first: ~10k FAQ hits/day; top-100 questions cover a large share →
answer cache. Flow: ingest catalogue + policies (async queue, idempotent
re-index keyed by doc hash) → hybrid retrieval (BM25 for order IDs/error
codes + vectors for paraphrase, fused RRF) → cannot-answer rule → handoff to
human agent with transcript. Multi-tenant if white-labelled: namespace per
tenant. Monitor: p95 latency (retrieval vs LLM separately), cost per tenant,
Recall@k on a golden set, refusal rate, hallucination spot-checks. The trade:
aggressive refusal (fewer hallucinations, more handoffs) vs permissive —
support bots should refuse more, cost of a wrong answer exceeds cost of a
handoff.

**D2. "Design document Q&A for a law firm's contracts."**
The Q4.1 pattern: async ingestion → chunk on section boundaries (contracts
are structured — never split a clause) → page-level citations are mandatory
(lawyers verify) → access control is per-client: tenant isolation by
namespace, tenant assert in the repository layer so an unscoped query cannot
exist → everything logged. Trade: chunk integrity over context-window
efficiency, because a clause split across chunks is a wrong legal answer.

**D3. "Design a voice AI outbound caller."** (home turf — use TeleCall AI)
Lead with the real architecture: provider abstraction, model fallback, 9-state
machine, guardrails in code (DND/frequency/hours/budget), per-call cost
model, structured post-call extraction at temperature 0. Then the extras you'd
add for scale: concurrency limit per carrier, retry with idempotency keys so
a retry can't double-dial, and call-recording → transcript → evaluation loop.

### C. Possible live coding — be ready for one small exercise

Most likely: a Python function + tests (their JD says Python). Candidates:
parse a log file and count errors by level; flatten nested dict; top-k words
by frequency (Counter + heap). Rule for the room: restate, brute-force aloud,
then clean version with type hints. You do NOT need to be clever; you need to
be correct and readable.

## Round 3 — HR & negotiation (~15 min)

- Stipend: "The posting says ₹10k base scaling to ₹20k on the performance
  matrix. Given I bring three years of production experience and four shipped
  AI systems, I'd like to understand the matrix — and I'm targeting the upper
  band." Then ASK, don't just state.
- The 5 questions you ask (from the map): performance matrix dates; conversion
  to full-time and its bar; the live client project you'd join in month one;
  team size and named architects; active client industries.
- Red flags (decide on their answers): vague on conversion; no named client
  work; "we'll see after you join."
- If offered: conversion clause in writing (email is fine) BEFORE accepting.

---

# PART 2 — Pre-flight checklist (day before)

- [ ] Q1/Q2/Q3 said OUT LOUD three times each
- [ ] The 9-row architecture decision table from `PGAGI-architecture-intern.md`
      — can you state each trade-off without reading?
- [ ] Crash-sheet answers: RAG-vs-fine-tune, hallucination defences, eval
      metrics, cost arithmetic — out loud
- [ ] The honest TensorFlow/PyTorch line — said once, comfortably
- [ ] D1 design problem rehearsed with numbers
- [ ] The 5 questions written in your notebook (physically, to ask)
- [ ] Givni release/notice arrangement resolved to one sentence
- [ ] Aptlogica application submitted (leverage)
- [ ] GitHub repos public and pinned: learning-playground (retrieval-lab,
      tool-loop), the RAG service

# PART 3 — 3-day schedule

| Day | Block 1 (90 min) | Block 2 (60 min) |
|---|---|---|
| 1 | Part 1 screening answers, out loud | Crash sheet A–R |
| 2 | Architecture table + Q3 project story | D1 design rehearsal + eval answers |
| 3 | D2/D3 + honest ML line | Mock (with me, below) + checklist |

---

# THE MOCK

When you're ready, say **"start the mock"** — I'll run it as a real panel:
Round 1 screening → Round 2 technical (concepts + one design problem) →
Round 3 HR, scored 1–5 on the MOCK-01 rubric, with the three answers that
would lose you the offer and the single highest-leverage fix.

# PGAGI — AI Architecture Intern: interview map

Application prepared 2026-11-17. CV variant:
`09-projects/cv/main_pgagi_ai-architecture-intern.md` (gitignored).

Role: 6-month on-site Bangalore internship, stipend ₹10k base → ₹20k, 2 openings,
"AI Architecture Intern". Wants AI concepts, ML frameworks (TensorFlow/PyTorch/Keras),
Python, system architecture.

---

## What this round will actually test

"Architecture intern" screens are usually: breadth of AI concepts, one system
design conversation, and whether you can talk to clients. Expect 3 rounds:
1. Screening — background, why internship after 3 years of experience
2. Technical — AI concepts + one design problem
3. HR — stipend, duration, conversion

## The three questions you must be ready for

**Q: "You have 3 years of experience — why an internship?"**
Honest frame, said with confidence: "I'm making a deliberate switch into AI
engineering. I've shipped four LLM systems on my own stack, and what I want now
is to learn how architects scope and design client-facing AI systems — which is
exactly what this role offers. My previous internship converted into a full
production role, and I'm here to make this one convert too." Do NOT apologise
for the pay; do NOT say you couldn't find a job.

**Q: "The posting lists TensorFlow/PyTorch — your experience?"**
The honest line, pre-agreed: "My depth is the LLM-application layer — retrieval,
tool calling, evaluation, deployment. I understand what training involves
conceptually but haven't trained models in production. If this role needs a
PyTorch layer, I'll learn it fast — I picked up FastAPI, ChromaDB and n8n to
production level in months." Never claim it; the follow-up question will expose
you and a 1 on a core question is a reject.

**Q: "Design a [client AI system] for us."**
Use the Module 6 pattern: estimate numbers first (50k PDFs ≈ 2M chunks,
ingestion is a batch job), async ingestion with idempotent re-indexing keyed by
hash, tenant isolation (namespace vs filter — name the trade), cache the FAQ
head, small-model-first routing, then monitoring (p95 by stage, cost per tenant,
Recall@k on a golden set, refusal rate). The one-paragraph answer is in
`teaching/m06-system-design.md` §6.7.

## Architecture talking points — mapped to YOUR projects

Say these as *decisions with trade-offs*, not features:

| Decision | Where | The trade-off you can name |
|---|---|---|
| Provider abstraction (Bland/Twilio/Exotel pluggable) | TeleCall AI | abstraction cost vs carrier lock-in |
| OpenAI → self-hosted Ollama fallback | TeleCall AI, speech-to-notes | quality vs availability vs cost |
| 9-state conversation machine | TeleCall AI | determinism/testability vs prompt flexibility |
| Guardrails in code, not prompts | budget/DND/frequency caps | enforcement vs suggestion |
| Page-level citations | RAG assistant | storage overhead vs auditability |
| Cannot-answer rule | RAG assistant | refusal rate vs hallucination risk |
| Multi-tenant isolation | Givni SaaS, memory server | per-tenant cost vs leak risk |
| Self-hosted vector memory | memory server | ops burden vs ₹ cost of managed DB |
| INR 6.75 vs 0.18 per call | TeleCall AI | managed vs self-hosted economics |

That table is your interview. Every row is an architecture conversation.

## Questions YOU ask them (and the answers change your decision)

1. "What does the 6-month performance matrix look like — what moves the stipend
   from ₹10k to ₹20k, and when is it evaluated?"
2. "Does this internship convert to a full-time role? What's the bar?"
3. "What client project would I be on in month one — can you describe a live one?"
4. "How many engineers and architects would I work with directly?"
5. "Which client industries are active right now?"

**Red flags:** vague answers to 2 and 3; "we'll see after you join"; no named
client work; the "architects" don't exist as people they can name.
If conversion is real and client work is real, the internship is a ladder —
that's the version you're betting on.

## During the process — protect your leverage

- Keep Aptlogica (remote) and agenticity (Patna) applications moving in parallel.
  A competing offer or even a live interview process is your stipend negotiation.
- If they offer, negotiate ONE thing before accepting: the conversion clause in
  writing (even via email).
- Notice period: you're at Givni — a 6-month Bangalore internship means
  resigning or leave arrangement. Cost it before accepting, not after.

## After the interview

Score yourself against the MOCK-01 rubric. Bring the answers here and we grade
them — the questions overlap 70% with the MNC rounds, so this prep is not
wasted even if PGAGI falls through.

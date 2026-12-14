# Mock Interview Day 5 - LLM / AI Engineer (OpenAI / Startup Style)

> Session: 3 rounds in one sitting, 60 min total - the structure of a typical AI startup
> onsite, compressed. Round A is fundamentals Q&A, Round B is a whiteboard design for a
> RAG + multi-agent system, Round C is behavioral grilling in STAR format. This is the
> highest-leverage mock in the whole gap-closure plan because LLM roles interview with
> exactly this shape. Record it. The candidate answers out loud; never write the answer
> down first. Score each round with the rubric, then compute the total.

---

## Session setup

| Item | Value |
|------|-------|
| Total duration | 60 min (20 + 25 + 15) |
| Rounds | A: LLM fundamentals Q&A, B: RAG/agents design, C: behavioral STAR |
| Tools | Whiteboard (paper), recorder, timer, one browser tab max for the design round |
| Roles | Interviewer (script), Candidate (you), Timekeeper |
| Difficulty | OpenAI-style depth on fundamentals, startup-style speed on design |
| Pass line | Round A >= 7.0, Round B >= 7.0, Round C >= 6.5 |

Ground rule: the interviewer asks one question at a time and does not fill silences under
10 seconds. Silence is part of the test - the candidate must break it with a structured
start ("Let me think about that in three parts...") or a restatement.

---

## Round A - LLM fundamentals (minutes 0-20, 8 questions)

Interviewer opening:

> "Let's start with foundations. I'm going to ask you eight questions, fast. Keep answers
> under two minutes each. Depth beats coverage - I'd rather hear one precise mechanism
> than three vague generalizations."

### A1. "Explain the transformer architecture in five sentences, and name which two components
were the actual innovation."

Expected answer depth: self-attention (every token attends to every token with learned Q, K,
V projections, softmax-weighted), multi-head attention (parallel attention views), the
positional encoding (order information), feed-forward layers, residual connections and layer
norm. The innovation to name: self-attention replacing recurrence for parallel training, and
positional encoding as the order mechanism. Depth marker: mentions scaled dot products
(divide by sqrt(d_k)) for stable gradients, and why (large dot products push softmax into
saturated gradients).

Red-flag answer: "the transformer has encoders and decoders" and nothing else, or confusing
attention with RNNs. If you cannot draw the block diagram from workbook D16/D17, you fail
this question.

### A2. "Walk me through tokenization: what is a token, and why does the model see text as
tokens and not characters or words?"

Expected answer depth: tokens are subword units from a learned vocabulary (BPE merges
frequent byte pairs), usually 1-4 characters or a common word; vocabulary size around
30k-150k; tokenization defines the model's input space, context-window accounting, and
generation (each output token feeds back as input). Depth marker: mentions that tokenizer
vocabulary is learned with frequency statistics, that numbers and rare words split into
many tokens, and that max context is measured in tokens not words (say 1 word is roughly
1.3 tokens, English).

Red-flag answer: "tokens are words." If asked "why not characters", the strong answer is
the vocabulary/sequence-length trade-off: characters make sequences 4-5x longer and the
model loses the word-level prior that subwords capture.

### A3. "The model has a 128k context window. What actually limits what it can do with all
of that context?"

Expected answer depth: attention cost scales quadratically with sequence length; models
"lose" the middle of long contexts (lost-in-the-middle effect) because attention weight
mass concentrates on the start and end; long context increases KV-cache memory pressure at
inference. Depth marker: names quadratic attention cost, the lost-in-the-middle result, and
positional encoding extrapolation issues beyond trained lengths.

Red-flag answer: "128k means it can remember 128k tokens of the conversation." The model
remembers nothing; the context window is working memory, full stop.

### A4. "What causes hallucination? Is it fixable with a bigger model?"

Expected answer depth: hallucinations come from the sampling process (the model must always
produce a token, even when its internal distribution is uncertain), from training data
gaps, and from objective mismatch (next-token prediction rewards fluent text, not factual
text). Bigger models reduce but do not remove hallucinations - the uncertainty case remains.
Depth marker: distinguishes fabrication (confident nonsense) from irrelevant recall, and
mentions retrieval grounding, constrained decoding, and uncertainty detection as
mitigations, none of them complete.

Red-flag answer: "hallucinations are a bug that will be fixed" or "just add more data".
The correct framing: it is an inherent property of sampling from a learned distribution.

### A5. "Temperature, top-k, top-p: what does each control, and what is the failure mode of
setting temperature to 0?"

Expected answer depth: temperature rescales logits before softmax (lower = sharper, higher
= flatter); top-k keeps the k highest logits; top-p keeps the smallest set whose cumulative
probability exceeds p. Temperature 0 is greedy decoding - deterministic but degenerate
repetition and no diversity, and it does not guarantee the highest-likelihood overall
sequence, just the locally most likely token at each step. Depth marker: says greedy can
produce lower-probability sentences than beam search, and mentions temperature 0 still
uses argmax so it is not "sampling" at all.

Red-flag answer: "temperature controls creativity" and stopping there. Reference workbook
D21 if this one was weak.

### A6. "Your prompt asks the model to be a 'world-class expert'. It still fails. What is
actually happening mechanically?"

Expected answer depth: prompting is steering, not reprogramming - system prompt
instructions compete with the next-token prior the model learned from data; long
instructions get diluted, especially mid-context; models have instruction-following
strengths shaped by post-training (RLHF/DPO), and instruction-following degrades when
instructions conflict with the data distribution. Depth marker: mentions that
instruction-tuned models follow system prompts much better than base models, and that
prompting cannot add knowledge the weights do not contain.

Red-flag answer: "we need a better prompt." The strong move is to name the mechanism
(capability vs instruction-following) before proposing fixes.

### A7. "Your RAG pipeline answers 80% correctly. The failures are not retrieval failures,
they are answers the model invents despite having the right context. What do you do?"

Expected answer depth: verify it is not a retrieval failure by inspecting retrieved chunks
manually; then attack generation - grounding instruction ("answer only from context"),
reducing context noise (fewer, better chunks), and eval-driven iteration with a rubric
that scores grounding. Depth marker: mentions cross-encoder reranking might still be
needed (retrieval quality correlates with generation quality), and an answer-refusal
path when the context does not support an answer.

Red-flag answer: "I would try a better prompt" as the whole plan. Half a plan is a fail.

### A8. "The model takes 800 ms per response and your product needs 300. What are your
levers, in order?"

Expected answer depth, in order: (1) model size / distilled model, (2) prompt and output
length reduction, (3) prefix/KV-cache reuse and prefill optimization (look at the KV-cache
math in workbook D19), (4) speculative decoding, (5) streaming + perceived latency (first
token fast, rest streamed). Depth marker: separates prefill from decode, notes that
decode is memory-bandwidth-bound, and says "measure first - latency may be dominated by
network or scheduling, not generation".

Red-flag answer: "buy better GPUs" as the only lever.

### Round A scoring and tips

Score: one 0-10 per question, average. Strong candidates answer A1-A8 with one mechanism
plus one trade-off each, under 2 minutes, and never once say "it depends" without resolving
it. The weakest answers in any run are A4 and A7 - both get rehearsed again tomorrow.

The eight questions map to the derivation workbook: A1 -> D16/D17, A2 -> tokenizer
concepts, A3 -> D19, A4 -> sampling theory, A5 -> D21, A8 -> D19 plus serving. If any
single question scored under 6, that derivation becomes tomorrow's first study item.

## Round transition (minute 20)

> "Fundamentals done. You can talk about mechanisms, which is the hardest filter most
> candidates fail. Now let's see if you can build. Same energy, whiteboard out - you have
> 25 minutes for the design, and I will interrupt you on schedule. Start with your plan."

The reset matters: one sentence of mental shutdown for Round A ("done, score it later")
before starting Round B. Candidates who keep answering fundamentals-style during design
lose the round - the two rounds reward different speeds.

---

## Round B - RAG + multi-agent system design (minutes 20-45, 25 min)

Interviewer script (read the whole prompt once):

> "A support startup wants an AI agent that resolves customer tickets for a software
> product: it reads the ticket, searches a 2-million-document knowledge base, answers, and
> if it cannot resolve the issue, it escalates to a human. They also want a second agent
> that drafts a reply to the customer. Design the end-to-end system on the whiteboard.
> Cover ingestion, retrieval, the agent architecture, and the escalation decision. You
> have 25 minutes. I'll time each section - tell me where you're going before you go."

Phase plan the candidate should announce in the first 60 seconds: ingestion -> retrieval
-> agent orchestration -> escalation -> evaluation. Announce the plan, then start.

### 25-29 min - Requirements and scope (4 min)

Interviewer:

> "Before you draw, what are we optimizing? Give me the two numbers that matter."

Expected anchors: resolution rate (fraction of tickets fully resolved without a human) as
the business metric, and reply latency; then one hard constraint named (escalation must
never silently drop a ticket). A strong candidate says "recall of the right document is
the bottleneck, everything else is secondary" and commits to it.

### 29-34 min - Ingestion (5 min)

Interviewer:

> "The knowledge base is 2 million docs, mixed formats - HTML, PDFs, support threads.
> How do we get them searchable, and what decisions do you defend the hardest?"

Expected anchors: chunking strategy (structure-aware, 300-500 token chunks with overlap,
section headers preserved, never split mid-table or mid-code-block), metadata extraction
(product, version, doc type, date) used later for filtering and reranking, embeddings per
chunk with batch jobs, incremental re-indexing on doc updates, and a decision on hybrid
retrieval (BM25 + dense, with weights tuned on an eval set) rather than dense-only.
Strong candidates defend the chunk boundary decision the hardest and name the cost of
getting it wrong (context fragmentation during generation).

### 34-38 min - Retrieval (4 min)

Interviewer:

> "Two million chunks. A user's question arrives. Trace the retrieval path and the math
> of scale."

Expected anchors: embedding query -> ANN search (HNSW or IVF, see workbook D23) over 2M
chunks in ~10-50 ms, top 50 candidates -> cross-encoder reranker -> top 3-5 chunks to the
model. Math: 2M chunks x 1024 dims x 4 bytes = ~8 GB for the index, shardable across
machines; ANN recall/speed trade-off named; the reranker is the quality lever because
bi-encoder top-k is noisy. Candidate should say "retrieval quality is measured by recall@k
on a labeled eval set, not by feel".

### 38-42 min - Agent architecture (4 min)

Interviewer:

> "Now the agents. What is the orchestration? Single agent or multi-agent, and why?"

Expected anchors: honest position - start with ONE agent loop (retrieve, answer, check
confidence) and split into agents only when the task decomposition is real (triage vs
drafting vs escalation), because multi-agent means extra LLM calls, latency, and
failure modes. If multi-agent: a supervisor/planner agent decides the plan, worker agents
execute subtasks (search specialist, draft writer), results return to the supervisor -
a control flow, not a chat. Tools: retrieve, escalate, fetch ticket history. Every
subtask has a timeout and a fallback. The strongest answers name the agent failure modes:
looping, tool overuse, and context bloat from long tool outputs.

### 42-45 min - Escalation + closing (3 min)

Interviewer:

> "The agent must decide to escalate. How does it decide, and what happens on escalation?"

Expected anchors: escalation as an explicit tool the agent calls, backed by a confidence
check (the agent's self-assessment is unreliable alone - add a separate classifier on
the draft, or a grounding check that the answer cites chunks actually retrieved); on
escalation, the draft becomes a human's starting point, ticket metadata preserved. The
candidate must say the pipeline needs an eval set with labeled ground truth and a
conversion rubric (correct, correct-but-shallow, wrong, hallucinated).

### Round B scoring and tips

Score 0-10 per phase (scope, ingestion, retrieval, agents, escalation) and average. The
three markers of a strong round: announced a phase plan in the first minute, produced math
(8 GB index, ~10-50 ms ANN) without prompting, and named failure modes (looping, context
bloat, unreliable self-confidence) without prompting. This round is the one where the
`production-rag-spec.md` project should make you sound experienced - if it did not, the
project story is not wired into your answers yet.

### Round B - weak vs strong exchanges

On agents, minute 38:

> "Why do you need a separate drafting agent?"

Weak: "So the agents can work in parallel and it looks more advanced." Strong: "Triage
and drafting have different failure modes and different eval criteria - one decides
whether to attempt resolution, the other writes customer-facing text. Splitting them lets
me evaluate and improve each independently, and lets drafting reuse the same retrieval
context without rerunning search. If the drafting step adds latency without measurable
quality gain, I merge it back - the split is a hypothesis, not a requirement."

On escalation, minute 43:

> "The agent says 'I'm confident'. Why isn't that enough?"

Weak: "It's usually right." Strong: "Self-reported confidence is miscalibrated - models
are overconfident on out-of-distribution tickets. I add a separate classifier on the
draft, plus a grounding check that every factual claim in the draft maps to a retrieved
chunk. Escalation fires if either check fails. The threshold is tuned on the eval set
with a cost matrix - a wrong auto-resolution is worse than a needless escalation."

## Round transition (minute 45)

> "Design round done. The whiteboard stood up, mostly. Last round - behavior. 15 minutes,
> three questions, STAR format, numbers in every story. Ready when you are."

The behavioral round is scored for delivery, not just content: the candidate who shifts
from whiteboard mode to storytelling mode in under a minute shows self-awareness, which
is itself part of the score.

---

## Round C - Behavioral grilling (minutes 45-60, STAR format)

Interviewer opening:

> "Last round. No more systems. Tell me about your actual experience. I'll ask three
> questions. Use STAR - situation, task, action, result - and include numbers. If a story
> has no numbers, I will stop you and ask for them."

### C1. "Tell me about a time you had to fix something that broke in production. What
broke, what did you do, and what did you change permanently?"

Expected depth: a real incident with a stated blast radius (who was affected, for how
long), actions in the order taken (detect, contain, fix, verify), a number for the
recovery time, and a permanent change (monitoring, tests, runbook) so the same class of
failure cannot recur. The 90-second pitch template in `mock-interview-day-2.md` fits here
- use its structure.

Red-flag answers: "I've never really had production issues" (the interviewer will mark
experience as fabricated or shallow), or a story where the candidate was a spectator
("we fixed it" with no first-person actions).

### C2. "Tell me about a disagreement with a teammate over a technical decision. What was
it, how did you resolve it, and what did you change your mind about?"

Expected depth: a concrete technical fork (e.g., model A vs model B, framework X vs Y)
with the arguments on both sides stated fairly, an evidence-based resolution (an
experiment, a benchmark, a deadline constraint), and at least one admission of being
wrong or partially wrong. The interviewer is testing whether you can separate ego from
data.

Red-flag answers: "we never disagree" (false), or "I convinced them with logic" with no
evidence or concession in the story.

### C3. "You have one week to ship an AI feature that will be judged on quality. Walk me
through the week, day by day, and tell me what you would cut."

Expected depth: a prioritized plan (data and eval first, model second, polish last), a
realistic cut (say no to fancy agents, UI gold-plating, or extra integrations), and a
definition of done that is measurable. This is a planning question in disguise - the
strong answer is a schedule, not an enthusiasm statement.

Red-flag answers: "I would work hard and ship it" (no plan), or cutting the eval harness
(the one thing that should never be cut in an AI feature).

### Round C scoring and tips

Score 0-10 per story: situation clarity 3, action ownership 3, numbers 2, outcome +
learning 2. Two of the three stories must come from real experience - rehearse three
backup stories per category before the session so you never invent one live. Review
`resume-content-guide.md` before this round so stories match the resume claims exactly;
interviewers cross-check.

### Round C - weak vs strong exchange (minute 52)

> "Tell me about a disagreement with a teammate over a technical decision."

Weak: "We disagreed about the model, I proved mine was better with a test, they agreed.
It was fine." (No situation, no numbers, no concession - the interviewer scores this
story as empty and moves on.)

Strong: "Situation: we were choosing between a reranker and a larger context window for
our RAG pipeline, and my teammate argued for the larger window as a simpler fix. Task: I
needed a decision before the eval deadline. Action: I built a 200-question labeled set,
ran both variants, and the reranker beat the larger window by 12% on grounding errors -
but the teammate showed my test set had a retrieval-bias blind spot, and he was right
that the larger window helped on long docs. Result: we shipped the reranker plus a
chunk-overlap fix for long docs, and I changed my process - I now check eval sets for
blind spots before presenting them. The teammate owns the monitoring setup today."

The strong story has both sides stated fairly, an evidence-based resolution, and a
concession that changed behavior - that is what the interviewer is listening for.

## Time-keeping script (read by the timekeeper, all three rounds)

| Time | Line |
|------|------|
| 0:00 | "Round A starts now." |
| 10:00 | "Halfway through fundamentals - four questions left." |
| 20:00 | "Round A done. Design round starts now." |
| 32:30 | "Halfway through design - retrieval should be done, agents next." |
| 42:00 | "Five minutes left in design - escalation and close." |
| 45:00 | "Design done. Behavioral round starts now." |
| 52:30 | "Seven minutes left - two stories to go." |
| 60:00 | "Session done. Recording stops. Score it now." |

The candidate should never have to ask the time - and should glance at the clock every
time a phase boundary passes.

## Session scorecard

| Round | Dimension | Weight | Score |
|-------|-----------|--------|-------|
| A | Mechanism depth (how, not just what) | 40% | |
| A | Precision (one answer, not three hedge answers) | 30% | |
| A | Speed + structure (under 2 min, three-part shape) | 30% | |
| B | Scope + math (numbers present, plan announced) | 35% | |
| B | Architecture quality (retrieval, agents, escalation) | 40% | |
| B | Failure modes named unprompted | 25% | |
| C | STAR structure + first-person ownership | 45% | |
| C | Numbers and measurable outcomes | 30% | |
| C | Honest concession (C2) + realistic cuts (C3) | 25% | |

Round score = weighted sum. Session total = average of the three rounds. Pass line:
Round A >= 7.0, Round B >= 7.0, Round C >= 6.5. Log all three in `tracker/`.

## Self-score sheet (1-5, honest, right after recording)

| Dimension | Score (1-5) | Notes on what actually happened |
|-----------|-------------|----------------------------------|
| Answered within the time box each question | | |
| Never let silence run past 10 seconds | | |
| Named one mechanism per fundamentals answer | | |
| Produced math in the design round unprompted | | |
| Announced the design plan in the first minute | | |
| Named a failure mode without being asked | | |
| Every STAR story had numbers | | |
| Every STAR story was first-person | | |
| No red-flag answers (checked against the lists) | | |
| Asked the interviewer one informed closing question | | |

## What a strong candidate does - this whole session

- Round A: answers with "mechanism, trade-off, number" and never says "it depends" without
  resolving it.
- Round B: announces the phase plan in 60 seconds, draws while talking, writes math on the
  whiteboard, and closes with the eval story.
- Round C: opens with the result, then the story - not a chronological diary - and stops
  when the story is done instead of rambling.
- Across rounds: treats the interviewer's silence as thinking time, not a prompt to talk
  more; answers the question asked, not the adjacent one.

## Post-session debrief (10 min)

1. Score all three rounds with the weighted rubric while the recording is fresh.
2. Rewatch any answer that used a filler phrase ("basically", "kind of", "you know") more
   than twice - count them, write the number down.
3. Re-answer the weakest fundamentals question (usually A4 or A7) in writing, using
   `derivations-workbook.md` sections D16-D25 as the source of truth.
4. Redraw the Round B whiteboard untimed until the diagram stands on its own with no
   labels missing.
5. Repeat this full session in 5 days with fresh fundamentals questions and a harder
   design case; target every round >= 7.5.

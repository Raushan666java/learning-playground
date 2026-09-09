# Mock Interview Day 2 — Full-Day Schedule with Self-Grading

> This is a complete mock interview day. Follow the schedule exactly. Time every session.
> Record yourself. Self-grade immediately. This file combines the speaking drills,
> the day-of checklist, and a full timed practice day.

---

## The 90-Second Pitch (memorize, record, iterate until exactly 90s)

```
"Hi, I'm [name]. I do machine learning engineering focused on LLM applications.
In my capstone I built [project] — a production RAG search over [domain] documents,
serving ~[QPS] with p99 [latency]. Pipeline: [chunking strategy] chunking,
[embedding model] embeddings, hybrid BM25+dense retrieval, and a cross-encoder
reranker, with an eval harness measuring [metric] at [score]. I own the whole
path: ingestion, serving, evaluation, and deployment on [host]. My strongest
skill is turning a paper or a problem into a product — I did X, which caused Y."
```

Rules: numbers everywhere, no jargon the interviewer cannot ask about, ends with an
invitation to go deeper. Practice the pitch every day from Day 20; record once per week.

**Phone-screen concise version (under 60s):**
"I am an ML engineer focused on LLM applications. I built a production RAG system
over [domain] docs with hybrid retrieval, reranking, and eval, serving [QPS] at
p99 [latency]. I handle the full stack from data pipeline to deployment."

---

## Verbal Fire-Drills (2-3 min each, every other day)

Stand up, timer 2 minutes, answer OUT LOUD, no notes:

| # | Question | Target |
|---|----------|--------|
| 1 | "What is the difference between a data scientist, ML engineer, and AI engineer?" | 45s, concrete examples |
| 2 | "Why did you pick your embedding model / vector DB / reranker?" | 60s, project-framed |
| 3 | "What is RAG and when would you NOT use it?" | 45s, with failure modes |
| 4 | "What is wrong with accuracy as your only metric?" | 30s, fraud example |
| 5 | "How do you handle a model that is suddenly slow?" | 60s, checklist approach |
| 6 | "What is your proudest bug?" | 60s, STAR format |
| 7 | "Why should we hire you for this AI role specifically?" | 45s, numbers + skills |
| 8 | "Where does the AI field go in the next 2 years?" | 60s, reasoning + agents |

Time every answer. Target: complete, calm, under 60s each after 10 reps.

---

## Full-Day Schedule (Day 30 dry run)

### Morning Session — DSA Round (45 min)

**Setup:** Timer, editor open, no solution tabs visible, record audio.

**Warm-up (5 min):**
- Recite your pitch out loud (90s)
- Do 2 minutes of stretching or walking (reduces anxiety)
- Review your weak-list: top 3 patterns you struggle with

**Problem 1 (20 min):**
- Read problem aloud, paraphrase back
- Brute force approach first (2 min)
- Optimal approach explanation (3 min)
- Code the solution (10 min)
- Test with edge cases (3 min)
- State time/space complexity (2 min)

**Problem 3 (20 min):**
- Same protocol as Problem 1

**Self-grading (immediately after):**

| Criterion | Score (0-5) | Notes |
|-----------|-------------|-------|
| Brute force first | | |
| Optimal approach explained before coding | | |
| Code correctness | | |
| Edge cases handled | | |
| Complexity stated unprompted | | |
| Verbal walkthrough clear | | |
| Under time limit | | |
| **DSA Total** | /35 | |

---

### Midday Session — System Design Round (45 min)

**Setup:** Whiteboard or large paper, markers, timer, record video.

**Warm-up (5 min):**
- Recite the 7-step framework skeleton out loud
- Draw the standard component stack from memory

**System design (35 min):**
- Pick from: URL shortener, chat system, news feed, rate limiter, video streaming
- Follow the 7-step framework strictly:
  - 0-2 min: Listen, paraphrase
  - 2-5 min: Requirements (functional + non-functional)
  - 5-8 min: Estimation (DAU, QPS, storage, bandwidth)
  - 8-11 min: Data model (schema, DB choice, sharding)
  - 11-14 min: API design (3-5 endpoints)
  - 14-22 min: High-level diagram (label every box and arrow)
  - 22-32 min: Deep dive (2-3 bottlenecks with tradeoffs)
  - 32-38 min: Scaling discussion (10x traffic)
  - 38-42 min: Tradeoff summary + monitoring
  - 42-45 min: Wrap up, "what I would do with more time"

**Self-grading (immediately after):**

| Criterion | Score (0-5) | Notes |
|-----------|-------------|-------|
| 7-step structure followed | | |
| Estimation math correct | | |
| Data model appropriate | | |
| API design clear | | |
| Diagram labeled | | |
| 2+ bottlenecks identified | | |
| Tradeoffs named explicitly | | |
| Communication clear | | |
| **SD Total** | /40 | |

---

### Afternoon Session — ML + Behavioral Round (45 min)

**ML Fundamentals (25 min):**

Pick 4 questions from this list:

1. "Walk me through building a fraud detection model with 0.1% positive rate."
2. "Derive the softmax + cross-entropy gradient." (D4 from derivations workbook)
3. "Explain bias-variance tradeoff with a concrete example."
4. "Why does batch normalization help training?"
5. "When is accuracy a bad metric? Give a number."
6. "Explain LoRA and why rank r matters." (D20)
7. "How do you detect and handle model drift?"
8. "Explain the attention mechanism and why sqrt(d_k)." (D16)

**Behavioral (20 min):**

Pick 3 behavioral questions:

1. "Tell me about a time a model performed badly in prod and you fixed it." (STAR)
2. "Tell me about a time you had to make a technical decision with incomplete information."
3. "Why should we hire you for this role?"
4. "Walk me through your resume."
5. "Where do you see AI in 2 years?"
6. "Tell me about your most challenging project."

**Self-grading (immediately after):**

| Criterion | Score (0-5) | Notes |
|-----------|-------------|-------|
| ML math correctness | | |
| ML applied reasoning (concrete numbers) | | |
| ML structure (data-model-eval-deploy) | | |
| Behavioral STAR structure | | |
| Behavioral self-awareness | | |
| Communication concise and clear | | |
| **ML+Behavioral Total** | /30 | |

---

### End-of-Day Summary

```
DSA Score:         /35
System Design:     /40
ML + Behavioral:   /30
Total:             /100

Target: >= 70 on first full mock day
```

**Immediate action items (fill in right after grading):**

| Weakness | Action for tomorrow | Time allocated |
|----------|-------------------|----------------|
| | | |
| | | |
| | | |

---

## Interview-Day Checklist (rehearse on Day 30 dry run)

- [ ] Environment: quiet room, camera, charger, water, paper + pen for math
- [ ] Open tabs: repo README, deployed project URL (live), derivations workbook, approach links
- [ ] First 30 seconds: recite the pitch (memorized, calm, not rushed)
- [ ] Ask clarifying scope BEFORE designing or coding
- [ ] State complexity immediately after finishing code, unprompted
- [ ] At the end, ask 2 smart follow-ups ("How does your team measure model quality today?")
- [ ] Send thank-you email within 24h, referencing one item you discussed

---

## Common Red Flags Interviewers Screen For (avoid all)

1. Focuses a story — answer directly first, justify after.
2. No metrics ("it did well" — "well how much?").
3. Cannot paraphrase the problem back in their own words — silent for 5+ seconds then guessing.
4. Reads resume line-by-line instead of telling the story.
5. Does not ask clarifying questions on vague design/coding prompts.
6. Says "I will improve with experience" to a technical gap — instead say "here is how I would verify that today."

---

## Tracker

| Practice item | Done |
|---------------|------|
| Pitch recorded + timed 90s | [] |
| Pitch under 60s version (phone-screen concise) | [] |
| 8 fire-drills each done once | [] |
| 8 fire-drills each under 60s | [] |
| Mock DSA score | /35 |
| Mock SD score | /40 |
| Mock ML+Behavioral score | /30 |
| Mock Total | /100 |
| Weakness list from last recording | |

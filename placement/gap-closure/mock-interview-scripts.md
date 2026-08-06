# Mock Interviews — 7 Scripts + Scoring Rubric

> Reading Q&A files ≠ verbalizing answers. Each script is a timed session. Record yourself.
> Watch the recording immediately (painful, necessary). Score with the rubric. Everything below is
> the interviewer's script — you can run these solo (record + self-score) or with a partner. Do NOT
> read answers — produce them.

---

## Mock 1 — DSA Rounding (Day 3, 35 min)

1. (5 min) "Tell me the pattern, time and space complexity of `isValid` for parentheses."
2. (12 min, easy) Two Sum — code it, then "how do you modify it for a sorted array?"
3. (15 min, medium) Container With Most Water — brute force then O(n) two-pointer; explain WHY the pointer move is safe.
4. (5 min) "What data structure did you use for the count map and why not an array?"

Score: correctness, complexity stated, verbal walkthrough, edge cases.

---

## Mock 2 — ML Fundamentals (Day 7, 40 min)

Pick any 6:
1. "Explain the bias-variance tradeoff with a concrete example from your projects." (needs a real example, not definitions)
2. "You have a credit-card fraud dataset, 0.1% positive rate. Build a model — walk me through data, features, model, eval."
3. "Difference between L1 and L2? Which with correlated features and why?"
4. "Derive the gradient of cross-entropy softmax" (workbook D4).
5. "When is accuracy a bad metric? Give a number that proves it."
6. "Explain k-means. Why k-means++? What if clusters overlap?"
7. "How do you detect model drift, and what do you DO about it?"

Scoring: math correctness (30), applied reasoning (30), structure (20), conciseness (20).

---

## Mock 3 — DSA II (Day 10, 45 min)

- (12 min) Coin Change — BFS vs DP, "what's the recurrence and why do you fill in that order?"
- (12 min) Top K Frequent Elements — 3 approaches (sort, heap, bucket sort), compare complexities.
- (12 min) Course Schedule II — "why does Kahn's algorithm need an indegree array; how do you detect a cycle?"
- (9 min) Stream majority element (Boyer-Moore) — can't store the stream.

Watch for: does verbal explanation PRECEDE code; do they state complexity without prompting.

---

## Mock 4 — System Design (Day 14, 45 min)

Use **Case 1 (Semantic Search)** from `ml-system-design-cases.md`, full protocol:
clarify 10 → design 20 → deep-dive 10 → eval 5. Recite the framework skeleton aloud first.
Score: skeleton recall, math present (100M×1024×2 bytes = 400GB raw, HNSW params), failure modes named.

---

## Mock 5 — Full Loop #1 (Day 17, 90 min)

- **0-20** Behavioral: "Tell me about a time a model performed badly in prod and you fixed it" (STAR format).
- **20-45** DSA medium from your weak-list.
- **45-70** ML question + derivation (D20 LoRA — "why is rank small?").
- **70-90** Whiteboard MLSD Case 3 (LLM serving) — boxes + math only, no pauses.

Film all 90 min. Watch once. List your top 5 talking flaws (filler words, off-track, silence, math hesitation, no trade-offs).

---

## Mock 6 — Full Loop #2 (Day 21, 90 min)

Same structure, different questions, plus a recruiter screen (10 min): "Walk me through your resume.
Why AI? Summarize the project on your resume in one minute." This exposes resume-stories that don't hold up.
Target ≥ 80% on the rubric. If < 80, add 2 more mocks before real interviews.

---

## Mock 7 — Company-Specific (Day 27, 90 min)

Pick ONE target company and build flavor from these templates:

- Service (TCS/Infosys/Accenture): aptitude (`21-interview/practice/aptitude-questions.md`), HR,
  one easy-medium DSA, "explain your project". No system design.
- Amazon: leadership-principle questions (data-backed), 2 DSA mediums, one LLD.
- AI startup MLE: derivations (D16/D20/D21), one MLSD, deep-dive your RAG project, "what would you improve with a week?", research reading summary.
- NVIDIA-style: GPU math, inference latency walkthrough, systems basics.

---

## Scoring rubric (0-100 per mock)

| Criterion | Weight | Self | Partner |
|-----------|--------|------|---------|
| Accuracy (correct facts/math) | 30 | | |
| Depth (derivations, applied reasoning) | 25 | | |
| Structure & communication (clear, concise) | 20 | | |
| Trade-offs & failure modes named | 15 | | |
| Code (DSA mocks: correct, edge cases, complexity stated) | 10 | | |
| **Total** | 100 | | |

Target progression: Mock 1 ≤ 55 → Mock 7 ≥ 80. If any criterion scores below 60% of its weight,
that becomes your next day's specific study target (not "be better at interviews").
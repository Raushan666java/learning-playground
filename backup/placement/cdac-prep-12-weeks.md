# 12-week preparation — C-DAC Feb 2027 + private interviews

**Written 20 Nov 2026. Runs 20 Nov → 12 Feb 2027.**
Target: **CORP/JIT/01/2027** (~Feb 2027) at C-DAC, and every Deloitte/EY/Fractal
interview in between — because the syllabus is the same.

Budget: **2 hrs weekdays, 3 hrs Saturday, 1 hr Sunday = ~14 hrs/week.**

---

## 0. Why one syllabus serves both doors

| Topic | C-DAC CBT weight | Private interview weight |
|---|---|---|
| DS + Algorithms | high | high (DSA round) |
| DBMS / SQL | high | **highest** (they test live SQL) |
| OS | high | medium |
| Networks | medium | medium |
| C / Python output | high | low-medium |
| Aptitude / English | ~30% | none |
| Python + AI (for AI-tagged posts) | varies | **decisive** |

So 100% of the C-DAC technical syllabus is useful for private interviews. Only
aptitude is C-DAC-specific — and it's 30% of that paper, so it gets 20% of the time.

---

## 1. Week 0 — tonight and this weekend (3 hrs)

- [ ] **Baseline mock:** one full C-DAC-pattern paper, timed, no notes. Any free
      GATE-CS mock works. **Write the score down — you cannot measure progress
      without it.**
- [ ] **Register on `careers.cdac.in`** — complete profile: degree, 3 yrs experience,
      skills. Takes 20 minutes. When JIT/01/2027 opens you have 1–2 weeks.
- [ ] Create `cdac-prep/` in `learning-playground` with `scores.csv`
      (columns: `date, paper, score, weak_topics`).
- [ ] Bookmark: `gateoverflow.in` · `sanfoundry.com` · `indiabix.com/aptitude` ·
      `cdac.in/index.aspx?id=current_jobs`

**Baseline expectation:** if you score below 30%, that is normal and it is not a
verdict. It is the number you beat in February.

---

## 2. The 12 weeks

| Week | Dates | Technical theme | Aptitude theme |
|---|---|---|---|
| **1** | 23–29 Nov | Arrays, strings, linked lists, stacks, queues | Percentages, ratios |
| **2** | 30 Nov – 6 Dec | Trees, BST, heaps, hashing | Time & work, speed |
| **3** | 7–13 Dec | Sorting, searching, complexity, recursion | Profit & loss, averages |
| **4** | 14–20 Dec | Greedy, DP basics, graph traversal (BFS/DFS) | Number series, coding-decoding |
| **5** | 21–27 Dec | **DBMS:** ER, normalisation 1NF→BCNF, keys | Data interpretation |
| **6** | 28 Dec – 3 Jan | **SQL:** joins, group by/having, subqueries, **window functions** | DI + tables |
| **7** | 4–10 Jan | **OS:** processes, scheduling, synchronisation, deadlock, paging | Syllogism, blood relations |
| **8** | 11–17 Jan | **Networks:** OSI/TCP-IP, subnetting, routing, TCP/UDP | Clocks, calendars |
| **9** | 18–24 Jan | **C output questions + Python fundamentals** | English: error detection |
| **10** | 25–31 Jan | Software engineering, SDLC, testing, UML | English: comprehension |
| **11** | 1–7 Feb | **Full mocks + repair the three weakest topics** | Mixed timed sets |
| **12** | 8–12 Feb | Daily full mock, review only. No new topics | — |

### The daily block (2 hrs)

| Minutes | What |
|---|---|
| **60** | 40–50 MCQs on the day's topic, timed |
| **30** | **Review every wrong answer and write WHY it was wrong** — this is the highest-value half hour of the day, and the one everyone skips |
| **30** | Spaced repetition: 15 MCQs from topics 1–3 weeks old |

Saturday replaces the block with a **full 2-hour mock + 90-minute review**.
Sunday is light: 1 hr of golden-set revision from `scores.csv` weak list.

---

## 3. Score gates (the only thing that matters)

| Checkpoint | Date | Target | If missed |
|---|---|---|---|
| Baseline | 20 Nov | any number | — |
| Gate 1 | 20 Dec | **45%** | Slow down: you're drilling too broadly. Cut to DS + SQL only |
| Gate 2 | 17 Jan | **55%** | Add 1 extra mock per week; review is the bottleneck, not content |
| Gate 3 | 7 Feb | **65%** | Cut aptitude to maintenance; drill your three worst technical topics |
| Pre-exam | 12 Feb | **70%+** | You're ready. Anything above is margin |

Two full mocks a week from week 9. **Review time must exceed test time** — that's the
difference between someone who has done 500 questions and someone who has learned
from 150.

---

## 4. Free resources — exact use, not "study OS"

| Topic | Resource | How to use it |
|---|---|---|
| DS / Algo | **gateoverflow.in** → tag by topic, "GATE CS previous year" | 40 MCQs per topic. Read the top-voted explanation for every wrong answer |
| DS / Algo | LeetCode easy, 20 problems | For code reading speed, not for hard problems |
| DBMS / OS / Networks | **Sanfoundry** topic quizzes | 50 MCQs per unit, then redo only the wrong ones after 3 days |
| OS / DBMS theory | **Gate Smashers** (YouTube) | Watch only the topic you got wrong. Never watch a full playlist |
| SQL | Your own Postgres/SQLite | Write every query by hand. 20 queries/week with a window function each |
| Networks | Subnetting drills | 10 subnet problems per session until it's automatic |
| Aptitude | **IndiaBix** | Timed sets of 20. Speed matters more than depth |
| Full mocks | Any free GATE-CS full paper | Timed, no notes, same slot each Saturday |

**Rule:** never watch a video before you've missed the question. Videos are repair,
not instruction. This alone cuts preparation time in half.

---

## 5. The AI edge for AI-tagged C-DAC posts

C-DAC Patna works on **sign language translation** and **AI-enabled proctoring**. If
the February advert tags posts as AI/ML, the panel will ask about models, not just DSA.

Two hours a week, Saturdays, is enough — because you already have the systems side:

- Week 3: precision/recall, ROC-AUC, confusion matrix, why accuracy lies on imbalanced data
- Week 5: embeddings, cosine similarity, chunking strategies
- Week 7: RAG pipeline end to end + how you evaluate it (your 0.93/0.89 numbers)
- Week 9: hallucination control, citations, refusal behaviour, prompt injection
- Week 11: pick a model by expected cost, not accuracy — the sentence that separates you

That's five sessions and it's already 80% written in your own repos.

---

## 6. The rule that protects you from this plan

**Preparation does not replace applying.** Two applications every week, no exceptions,
from `placement/applications.csv`:

| Week | Apply to |
|---|---|
| 1–2 | **Srev Evolution** (₹4.5–8.5L, 5-day process), agenticity |
| 3–4 | MultiForgeX, Bit Byte Fly, one BELTRON empanelment watch |
| 5–8 | Deloitte USI, EY GDS, Fractal, Quantiphi |
| 9–12 | Bank GCCs, plus whatever replied |

Reason: a preparation plan with no applications produces a **prepared unemployed
person**. At ₹13,800, income is a bigger constraint than knowledge.

If Srev offers ₹40k in December, take it. You'll prepare better on a full stomach,
and the C-DAC CBT in February doesn't care where you work.

---

## 7. Definition of ready (12 Feb 2027)

| Check | Criterion |
|---|---|
| Score | 70%+ on two consecutive full mocks |
| Profile | Registered on careers.cdac.in, CV variant "Project Engineer — Software/AI" ready |
| SQL | 20 window-function queries written by hand, no reference |
| Speaking | Can explain RAG + retrieval metrics + cost reduction in 3 minutes, on camera |
| Applications | 20+ sent since November, at least 3 interview conversations |
| Money | Employed at ₹25k+ or better |

Five of six is a pass. **All six is what February looks like when November was used
properly.**

# Universal Aptitude Master Plan — Crack Any Company's Aptitude Round

> This plan is company-neutral. It builds a complete aptitude skill set (Quant + Logical + Verbal)
> that clears the aptitude gate at ANY company: TCS NQT, Infosys, Wipro, Accenture, Cognizant,
> Capgemini, Zoho, Deloitte, HCL, Tech Mahindra, Infosys SP, and the cognitive sections of
> product companies that still run them.
>
> Duration: 4 weeks. Time: 1 hour/day minimum (90 minutes recommended).
> Pace: every topic formula memorized cold + 20-30 questions/day + 1 mock per week.

---

## How This Package Is Organized

| Layer | Files | Purpose |
|---|---|---|
| Master plan | `00-any-company-master-plan.md` (this file) | Daily schedule, mocks rotation, benchmarks |
| Theory | `quant-all-topics.md`, `logical-all-types.md`, `verbal-all-sections.md` | All topics with formulas + worked examples |
| Drill banks | `practice/quant-100.md`, `practice/logical-100.md`, `practice/verbal-100.md` | 100 questions each, answers at the end |
| Old drills | `practice/quant-50.md`, `practice/logical-50.md`, `practice/verbal-50.md` | Second pass material |
| Mocks | `practice/mock-any-company-1.md` to `-3.md` + 8 company mocks | Full timed simulations |
| Tooling | `practice/aptitude-drill.py` | Random timed quiz generator with weak-topic flagging |
| Speed kit | `speed-tricks-cheatsheet.md` | ~40 instant-recognition rules |

---

## How Aptitude Batteries Are Scored (Percentile, Not Raw Marks)

Most companies do not compare you to an absolute pass mark. They rank every candidate
who took the same test session against each other and report a **percentile** — the
percentage of candidates you scored equal to or better than.

### Percentile Explained

- If you score the **70th percentile**, you beat 70% of the candidates who took that
  session. It says nothing about your absolute marks (70/100 could be 40th percentile
  on a hard paper or 90th on an easy one).
- The **cut-off is almost always a percentile**, not a raw score. A company may say
  "you need 65th percentile in Quant and 60th in Verbal".
- Because it is a ranking, **attempting more questions usually improves your percentile
  even when you occasionally get one wrong** (in no-negative-marking tests).

### Three Consequences for Strategy

1. **Accuracy and attempt-rate trade against each other.** Getting 25 of 40 right but
   leaving 15 blank often ranks LOWER than getting 32 right with 8 wrong, because the
   benchmark is how many you beat, not your percentage.
2. **Every section matters to its own percentile.** You cannot "buy back" a weak Verbal
   percentile with a strong Quant one — most companies impose sectional cut-offs.
3. **Difficulty shifts with your live performance.** Some adaptive tests (TCS NQT is
   partially adaptive in reasoning) feed you harder questions when you answer correctly.
   A string of correct answers raises the difficulty and the potential top score.

### Percentile → Marks Table (typical, verify at each portal)

| Percentile | Rough meaning | Typical accuracy needed |
|---|---|---|
| 50th | Better than half of candidates | Attempt ~60% with 60%+ accuracy |
| 70th | Common minimum cut-off | Attempt ~75% with 70%+ accuracy |
| 85th | Competitive (Cognizant, Zoho) | Attempt ~85% with 75%+ accuracy |
| 95th | Top-tier (rare) | Attempt ~95% with 85%+ accuracy |

**Takeaway:** You are optimizing for the *rank*, which rewards both attempt-rate and
accuracy. The fastest way to raise your percentile is to (a) lift your attempt-rate by
memorizing the speed tricks, and (b) lift accuracy by feeding your error log.

---

## Topic-wise Weightage (Approximate, by Company)

Weightage varies by year and campus drive, so treat these as *priorities*, not laws.
"High" means almost every paper has at least one question from this topic.

### Quant Weightage by Company

| Topic | TCS | Infosys | Wipro | Accenture | Cognizant | Capgemini | Deloitte | Priority |
|---|---|---|---|---|---|---|---|---|
| Percentages | High | High | Med | High | High | High | Med | Must |
| Profit & Loss / Discount | High | High | High | High | High | High | Med | Must |
| SI & CI | Med | Med | Med | Med | Med | Med | Low | High |
| Ratio & Proportion | High | High | Med | High | High | High | Med | Must |
| Averages | Med | Med | Med | Med | Med | Med | Low | High |
| Time & Work / Pipes | High | High | High | Med | High | High | Med | Must |
| Time-Speed-Distance / Trains | High | High | Med | Med | High | Med | Med | Must |
| Boats & Streams | Med | Low | Low | Med | Med | Low | Low | Mid |
| Ages | Med | Med | Low | Med | Med | Med | Low | Mid |
| Mixtures & Alligation | Med | Med | Low | Med | Med | Med | Low | Mid |
| P&C | Low | Med | Low | Med | Med | Low | High | Mid |
| Probability | Med | Med | Low | Med | Med | Med | High | High |
| Number System / HCF / LCM | High | Med | High | High | High | High | Med | Must |
| Number Series | High | Med | High | High | High | Med | Med | Must |
| Data Interpretation | High | Med | Med | High | High | High | Med | Must |
| Mensuration | Low | Low | Low | Low | Med | Med | Low | Mid |
| Simplification | High | High | High | High | High | High | Med | Must |

### Logical Reasoning Weightage by Company

| Topic | TCS | Infosys | Wipro | Accenture | Cognizant | Capgemini | Deloitte |
|---|---|---|---|---|---|---|---|
| Number/Letter Series | High | Med | Med | High | High | Med | Med |
| Coding-Decoding | High | Med | Med | Med | Med | Med | Low |
| Blood Relations | Med | Med | Med | Med | Med | Med | Low |
| Direction Sense | Med | Med | Med | Med | Med | Med | Low |
| Syllogisms | High | Med | Med | Med | High | Med | High |
| Seating/Puzzles | High | Low | Low | High | High | Med | High |
| Data Sufficiency | High | Med | Med | Low | Med | Low | Med |
| Input-Output | Med | Low | Med | Low | Med | Low | Low |
| Cause-Effect | Low | Low | Low | Low | Low | Low | Med |
| Figure Series | Med | Med | Med | Med | Med | Med | Med |

### Verbal Weightage by Company

| Topic | TCS | Infosys | Wipro | Accenture | Cognizant | Capgemini | Deloitte |
|---|---|---|---|---|---|---|---|
| Grammar / Sentence Correction | High | High | High | High | High | High | High |
| Vocabulary / Synonyms-Antonyms | Med | Med | Med | High | Med | Med | Med |
| Reading Comprehension | High | Med | Med | High | High | High | High |
| Para Jumbles | Med | Med | Med | Med | Med | Med | Med |
| Fill in the Blanks / Cloze | High | High | Med | High | High | High | Med |
| Idioms & Phrases | Low | Low | Low | Med | Low | Low | Med |

**How to use these tables:** spend your early 2 weeks on the "Must"/"High" rows first.
The "Mid"/"Low" rows can be closed on week 3-4 if time is short. Never spend a whole
day on Boats & Streams when Simplification is a daily certainty at every company.

---

## The Universal Skill Pyramid

```
             TOP (interview-ready)
        Full mocks, 80%+ score, 60s/question
        ------------------------------------
        MID (core speed)
        40 speed tricks memorized cold
        100% formula recall from memory (no looking up)
        ------------------------------------
        BOTTOM (foundation)
        16 quant topics, 12 logical types, 10 verbal sections
        Each understood with at least 3 solved examples
```

Every aptitude round at every company tests the same bottom layer.
The companies only differ in **question mix, time pressure and cut-off**.
Master the layer, and every company's pattern becomes a variation you have already seen.

---

## Week-by-Week Schedule

### Week 1 — Quant Foundation (Days 1-7)

| Day | Morning (45 min) | Evening (15 min drill) |
|---|---|---|
| 1 | `quant-all-topics.md` — percentages, profit/loss/discount | 10 random from `quant-100.md` sections 1-2 |
| 2 | SI/CI, time-speed-distance | 10 random from `quant-100.md` sections 3-4 |
| 3 | Time & work, pipes & cisterns | 10 random from `quant-100.md` sections 5-6 |
| 4 | Ratio & proportion, partnership, averages | 10 random from `quant-100.md` sections 7-8, 13 |
| 5 | Mixtures & alligation, ages, boats & streams | 10 random from `quant-100.md` sections 14-16 |
| 6 | P&C, probability, number series, number system | 10 random from `quant-100.md` sections 9-12 |
| 7 | **Mock 1**: `mock-any-company-1.md` (timed 45 min) | Log errors in the error log (below) |

Target: 70%+ on Mock 1.

### Week 2 — Logical + Verbal (Days 8-14)

| Day | Morning (45 min) | Evening (15 min drill) |
|---|---|---|
| 8 | `logical-all-types.md` — series, analogies, odd-one-out | `logical-100.md` sections 1-3 (15 Q) |
| 9 | Syllogisms, coding-decoding, blood relations | `logical-100.md` sections 4-6 (15 Q) |
| 10 | Direction sense, seating arrangement, puzzles | `logical-100.md` sections 7-9 (15 Q) |
| 11 | Data sufficiency, statement-conclusion, figure series | `logical-100.md` sections 10-12 (15 Q) |
| 12 | `verbal-all-sections.md` — grammar, vocab, synonyms/antonyms | `verbal-100.md` sections 1-4 (20 Q) |
| 13 | Sentence correction, fill blanks, para jumbles, RC | `verbal-100.md` sections 5-8 (20 Q) |
| 14 | **Mock 2**: `mock-any-company-2.md` (timed 45 min) | Log errors |

Target: 70%+ on Mock 2.

### Week 3 — Speed + Company Mocks (Days 15-21)

| Day | Focus | Drill |
|---|---|---|
| 15 | Memorize `speed-tricks-cheatsheet.md` rules 1-20 | 20 quant from `quant-100.md` at 60s/question |
| 16 | Memorize rules 21-40 | 20 logical from `logical-100.md` at 60s/question |
| 17 | Verbal speed: RC skim + para jumble shortcuts | 20 verbal from `verbal-100.md` |
| 18 | **Mock 3**: `mock-tcs-nqt.md` (existing, full 85 min) | Error log + weak-topic re-drill |
| 19 | **Mock 4**: `mock-infosys.md` (existing) | Error log + weak-topic re-drill |
| 20 | **Mock 5**: `mock-cognizant.md` + `mock-capgemini.md` (split 2 halves) | Error log |
| 21 | **Mock 6**: `mock-wipro.md` + `mock-accenture.md` (split 2 halves) | Error log |

Target: 75%+ on every mock.

### Week 4 — Final Company Push (Days 22-28)

| Day | Focus | Drill |
|---|---|---|
| 22 | **Mock 7**: `mock-zoho.md` (timed 60 min) | Error log |
| 23 | **Mock 8**: `mock-deloitte.md` (timed 60 min) | Error log |
| 24 | Weak topic closure: re-read the theory file sections you failed | 30 mixed questions from all 3 banks |
| 25 | **Mock 9**: `mock-any-company-3.md` (timed 60 min) | Error log |
| 26 | Full error-log review — redo every question you got wrong | 20 random questions |
| 27 | Speed audit: re-time yourself on 30 questions (50s each) | `aptitude-drill.py` with 60s timer |
| 28 | **Final check**: redo Mock 1 — score must be 85%+ | Rest day |

---

## Mock Rotation Table

| Mock | Pattern | Time | Sectional cut-off target |
|---|---|---|---|
| `mock-any-company-1.md` | Generic 30 Q (12 quant, 9 logical, 9 verbal) | 45 min | 70% overall |
| `mock-any-company-2.md` | Generic 40 Q (16 quant, 12 logical, 12 verbal) | 60 min | 70% overall |
| `mock-any-company-3.md` | Generic hard 45 Q | 60 min | 75% overall |
| `mock-tcs-nqt.md` | TCS NQT 54 Q (24/15/15) | 85 min | Q20+/L12+/V12+ |
| `mock-infosys.md` | Infosys 45 Q | 60 min | 70% overall |
| `mock-cognizant.md` | CTS GenC pattern | 60 min | 75% overall |
| `mock-capgemini.md` | Capgemini pattern | 60 min | 75% overall |
| `mock-wipro.md` | Wipro NLTH pattern | 60 min | 75% overall |
| `mock-accenture.md` | Accenture cognitive pattern | 60 min | 75% overall |
| `mock-zoho.md` | Zoho advanced pattern | 60 min | 70% overall |
| `mock-deloitte.md` | Deloitte reasoning-heavy pattern | 60 min | 70% overall |

---

## Section-wise Time Budgets

Aptitude papers give you a fixed total time split across sections. You must decide
*seconds per question* before the test starts, then stick to it.

### Budget Formula

```
Seconds per question = (Section time in minutes × 60) / Number of questions
Then cut 15-20% for review. That remainder is your hard-stopping-per-question time.
```

### Realistic Budgets by Section

| Section | Example paper | Questions | Time | Time/Q | Hard stop |
|---|---|---|---|---|---|
| Quant | TCS NQT-style | 24 | 40 min | 100s | 75-80s |
| Logical | TCS NQT-style | 15 | 20 min | 80s | 60s |
| Verbal | TCS NQT-style | 15 | 20 min | 80s | 60s |
| Quant | Cognizant GenC | 35 | 40 min | ~69s | 50-55s |
| Logical | Deloitte | 30 | 35 min | 70s | 55-60s |

### Per-Section Time Allocation Rules

1. **Quant:** 60% of questions are "Must" topics. Do those first, in the order you are
   strongest. Budget 40% of the section time to the easy-must topics, 30% to medium,
   30% to hard/seen-last time.
2. **Logical:** Series and coding-decoding are the fastest per question (20-40s each).
   Do them first to bank confident marks. Seating puzzles and data sufficiency can eat
   2+ minutes — schedule them last and skip at the 90s mark.
3. **Verbal:** Grammar and fill-blanks are fastest. Reading comprehension is slowest —
   but a 300-word passage yields 4-5 marks. Read the questions first, spend the passage
   once, do NOT reread.

### The 80/20 Time Reserve Rule

Never use your full allocated time on the last question. Stop the section with 2-3
minutes left to review flagged questions. A flagged-and-rechecked answer is worth more
than a rushed extra attempt.

---

## Mock Strategy: Solve Order, Skipping, and Guessing

Your mock order and skipping rules should be the same every single time. Automate the
decision-making so test-day stress cannot derail you.

### Recommended Solve Order (applies to every section)

1. **Scan the whole section (30 seconds).** Mark the 4-5 questions you can solve
   instantly and the 4-5 that look long.
2. **Do the instant questions first** (maths tables, series, coding, grammar). Bank
   these marks — they are free.
3. **Do the short-but-slow ones next** (one-line quant, single-statement syllogisms).
4. **Do the long ones last** (seating puzzles, data interpretation, reading passages).
5. **Never start with the hardest-looking question.** Front-loading confidence beats
   front-loading difficulty.

### Skipping Rules (the 3-Strike Rule)

- **Strike 1:** 30 seconds in, you don't recognize the formula → skip it, flag it.
- **Strike 2:** 60 seconds in, you've done work but there's no clean path → mark and
  skip.
- **Strike 3:** 90 seconds hard-stop across the board → move on, no exceptions.

A mock solving 30 questions perfectly is worse than one solving 42 with 6 wrong if the
cut-off is 70%. **Attempt-rate is a score multiplier.**

### Guessing Rules

- **No negative marking (TCS, most TCS-style):** never leave a blank. Guess every
  skipped question after eliminating anything obviously wrong.
- **Negative marking (Wipro in some years, some service tests):** only guess when you
  can eliminate at least 2 options. Otherwise leave blank — a wrong guess costs you.
- **Elimination heuristic:** in 4-option MCQs, if two options are near-synonyms and the
  tone is a clear positive/negative split, the odd-tone option is usually the answer.
  Use elimination before random guessing.

---

## How to Use the Practice Mocks in practice/

The practice/ folder contains three tiers of material. Each has a different job:

### Tier 1 — Drill Banks (practice/quant-100.md, logical-100.md, verbal-100.md)

- **Job:** build formula recall, not speed. 100 questions each with answers at the end.
- **How:** work them topic-by-topic *untimed* on first pass. Only after you can do a
  section without looking up a formula do you time yourself.
- **Drill frequency:** 15-20 questions/day, rotating across the 3 banks.

### Tier 2 — Old Drills (practice/quant-50.md, logical-50.md, verbal-50.md)

- **Job:** second pass. Redo the 50 hardest questions from each bank, timed.
- **How:** 50 questions in 50 minutes (60s/question). Track which topics you still miss.

### Tier 3 — Full Mocks (mock-any-company-1/2/3 + company mocks)

- **Job:** simulate the real test end-to-end.
- **How:** sit with a real timer, no distractions, no open notes, cold. Score yourself,
  feed every error into the error log, and ONLY then look at solutions.

### The Mock Reality Rule

A mock only counts if you treat it like the exam: closed book, timed, one sitting,
answers logged before you check. Doing a mock "casually, checking answers as you go"
trains nothing — it just feels productive.

---

## Error Log Template

Copy this into your daily journal after every mock or drill session.

```markdown
## Date: ____  Mock/Drill: ____  Score: __/__

| # | Question (short) | My answer | Correct | Why I got it wrong | Topic | Fix |
|---|---|---|---|---|---|---|
| 1 | | | | | | |
| 2 | | | | | | |

### Wrong-answer categories (tick)
- [ ] Formula not memorized
- [ ] Calculation slip (careless)
- [ ] Misread the question
- [ ] Time pressure (took too long)
- [ ] Concept gap (never seen this type)

### Tomorrow's 3 fixes
1.
2.
3.
```

**Rule: never re-drill a topic until you have written 3 fixes from your error log.**
Repeating questions without understanding the failure wastes time.

---

## Cut-off Benchmarks by Company (approximate, verify at each company's portal)

| Company | Aptitude cut-off | Notes |
|---|---|---|
| TCS NQT | Sectional cut-offs per module | No negative marking — attempt everything |
| Infosys SP / InfyTQ | 70%+ recommended | Coding + aptitude both count |
| Wipro NLTH | 70%+ recommended | Negative marking in some years — be careful |
| Accenture | 70%+ recommended | Cognitive + technical assessment combined |
| Cognizant GenC | 75%+ recommended | Cuts competitive, speed matters |
| Capgemini | 70%+ recommended | Arithmetic-heavy |
| Zoho | 80%+ recommended | Harder quant, no partial marks |
| Deloitte | 70%+ recommended | Reasoning-heavy, verbal matters |

---

## Last-Week Revision Checklist (Days 22-28)

The final week should have ZERO new content. Everything here is consolidation,
rehearsal, and confidence-building. Print this checklist and tick it morning and night.

### Day 22 (2 days before gap)
- [ ] Recite all ~40 speed tricks from memory, twice.
- [ ] Re-read the error log in full. Every wrong topic gets a written fix already done.
- [ ] Do `mock-zoho.md` (harder quant) — brand-new attempt, timed.
- [ ] Re-drill your #1 weakest quant topic with 15 questions.

### Day 23
- [ ] Recite speed tricks 1-40 cold (no prompts).
- [ ] Do `mock-deloitte.md` (reasoning-heavy) — timed.
- [ ] Re-drill your #1 weakest logical topic with 15 questions.
- [ ] Evening: skim `speed-tricks-cheatsheet.md` once, close it, redraw from memory.

### Day 24
- [ ] Recite formulas for the 5 "Must" quant topics from memory (percentages,
      P&L, time-work, TSD, ratio).
- [ ] 30 mixed questions from all 3 banks at 60s each — track accuracy only.
- [ ] Re-drill your #1 weakest verbal topic with 20 questions.

### Day 25
- [ ] Do `mock-any-company-3.md` (hard mixed) — timed, closed book, no breaks.
- [ ] Log errors. Do NOT look at solutions before logging.
- [ ] Re-read every error's fix one final time before bed.

### Day 26
- [ ] Redo every single question you ever got wrong, from your error log (all weeks).
- [ ] Any topic that still fails → quick re-read of that theory file section only.
- [ ] 20 random 60s questions for confidence.

### Day 27 — Mock Retest Day
- [ ] Redo `mock-any-company-1.md` (your Week 1 baseline) cold.
- [ ] Target: 85%+ (Week 1 was 70% — the +15% is your measurable improvement).
- [ ] Time audit: 30 questions in 50s each — confirm you hit the per-question budgets.

### Day 28
- [ ] Light revision only: 5 speed tricks + 10 warm-up questions.
- [ ] Full-night sleep, proper meal, documents/system ready.
- [ ] No new mocks, no panic cramming — rest is part of the strategy.

### The Night-Before Routine
1. Lay out ID, admit card, laptop/power, stationery.
2. Test your device, internet, and the test link EARLY (never first thing on test day).
3. Write the 5 "if I panic, I do this" reminders: skip at 90s, no-blank-if-no-negative,
   read questions before passages, breathe, one question at a time.
4. Sleep 7+ hours. An alert 70% beats a tired 90%.

---

## Common Mistakes That Kill Percentiles

These are the silent score-killers. Read each one — if any describes you, fix it this week.

### 1. Practicing untimed
Aptitude is a speed game first. Every second you spend solving a question you already
know how to solve is a lost percentile point. Time every single drill, without exception.

### 2. Re-doing familiar questions
Repeating a question (or its twin) you already solved correctly feels productive but
trains nothing. It inflates your "accuracy" and hides your real weak spots. Only redo
questions you got WRONG.

### 3. Ignoring the error log
Solving 100 questions and forgetting the 15 you missed means you didn't improve. The 15
missed questions ARE your study plan. Everything else is review of what you know.

### 4. Chasing hard topics at the start
Spending 3 hours on probability when you still can't do percentages quickly is
misallocated effort. Master the "Must" topics to automaticity first; the rare topics
come later if time allows.

### 5. Not attempting questions
In no-negative-marking tests, every blank is a guaranteed non-score. Even a weak guess
after eliminating 2 options is better than a blank. Blank answers are the #1 reason
people miss cut-offs despite "good accuracy".

### 6. Wasting time reading instructions during the test
You should already know the pattern from your mocks. Use the instruction screen time
to calm down and plan your solve order — not to read for the first time.

### 7. Letting one hard question spiral
The 50-90 seconds you spend stressing over a hard question also costs you 2-3 easy
questions you could have banked elsewhere. Skip with discipline, bank the easy marks.

### 8. Skipping the sectional time budget
Without a per-question hard-stop, you will overspend on a seating puzzle and starve the
rest of the section. Write your stop-times BEFORE the mock starts.

### 9. Not doing full mocks
Topic practice builds knowledge; only full mocks build the endurance, pacing, and
decision-making that the real test demands. Minimum one full mock per week.

### 10. Cramming new formulas on the last night
New material on test eve increases anxiety and rarely sticks. Final week = review and
rehearse only.

---

## Daily 60-Minute Template

```
0-5 min    Warm up: 5 speed rules from speed-tricks-cheatsheet.md (recite from memory)
5-50 min   Main block: one theory topic OR one drill bank section OR one mock
50-60 min  Error log: write 3 fixes, plan tomorrow's topic
```

### Why This Exact Template

- **The warm-up is mandatory.** Reciting speed rules cold every day is what turns them
  into reflexes. It also tells you immediately which rules you have NOT memorized yet.
- **The main block rotates on purpose.** Theory one day, drills the next, mock once a
  week. Never two theory days in a row — you lose the application.
- **The error log is not optional admin.** It is the highest-leverage 10 minutes of the
  entire system. Three fixes written daily compound into a sharp, targeted study plan.

### Scaling the Template

- **Week 1-2:** Main block = mostly theory + slow drills (25-30 questions).
- **Week 3:** Main block = timed drills at 60s/question + company mocks.
- **Week 4:** Main block = full mocks + error-log redoes. Theory only to patch gaps.
- **Busy day (30 min):** 5-min warm-up + 20-min timed drill + 5-min error log. Keep
  the habit alive; consistency beats intensity.

---

## Rules That Make This Work

1. **Never look at formulas during drills.** If you must look, that topic is not yet memorized — drill it again.
2. **Always time yourself.** Untimed aptitude practice trains nothing. Every company rounds are time-pressured.
3. **Attempt every question in a mock.** No negative marking is common; even a blind guess beats a blank.
4. **One mock per week minimum.** Mocks are where speed becomes skill.
5. **90% of your improvement comes from the error log.** The questions you miss are the only ones that matter.
6. **Attack weak topics openly.** The topic you avoid is the topic you will fail. Face it early in the week when you are freshest.
7. **Never sit a section without a per-question budget.** Write your stop-times before you start.
8. **Rest is part of the plan.** Sleep debt kills processing speed faster than any trick you can study. Protect sleep in Weeks 3-4.

---

## Tracking Your Progress (Log to the Tracker)

After every mock, update the placement tracker with three numbers:

1. **Attempt rate** = questions attempted / total questions. Goal: 90%+ by week 4.
2. **Accuracy** = correct / attempted. Goal: 75%+ by week 4.
3. **Sectional percentiles** if the mock reports them — watch each one separately.

### The Two-Number Progress Rule

Do not judge a mock by a single score. A 70% with 85% attempt is very different from a
70% with 60% attempt. Track **attempt rate and accuracy independently**:

- **High attempt, low accuracy** → your speed is fine; your formula recall or reading is
  weak. Re-drill theory, not speed.
- **Low attempt, high accuracy** → you are slow; you need mocks and timed drills, not
  more theory.
- **Both low** → you skipped the pyramid base. Go back to untimed topic mastery first.

---

## What "Ready" Looks Like

- You can recite all ~40 speed tricks from memory.
- You score 75%+ on any company mock, first attempt.
- You complete 30 mixed questions in 25 minutes with 80%+ accuracy.
- You know which 3 topics are your weak spots and have a written fix for each.
- Your attempt rate is 90%+ and your accuracy is 75%+ on the final-week mocks.
- You can name, for every wrong answer in your error log, WHY it was wrong and the
  one-line fix. That is a candidate who is genuinely ready for any company's paper.
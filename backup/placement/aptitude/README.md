# Aptitude — Crack ANY Company (Quant, Logical Reasoning & Verbal)

The aptitude round is the **first filter** at nearly every company: TCS NQT, Infosys, Wipro,
Accenture, Cognizant, Capgemini, Zoho, Deloitte, HCL, Tech Mahindra, and the cognitive sections
of many product companies. Time pressure is severe — roughly 1 question/minute — so the goal is
**instant pattern recognition**, not re-deriving math every time.

This folder is built for **any company**. The skill pyramid is the same everywhere
(formulas → speed rules → mocks); the companies only differ in question mix and cut-offs.

## Start Here

| Step | File |
|---|---|
| 1. Follow the 4-week plan | `00-any-company-master-plan.md` |
| 2. Memorize the 40 speed rules | `speed-tricks-cheatsheet.md` |
| 3. Drill daily | `practice/quant-100.md`, `practice/logical-100.md`, `practice/verbal-100.md` |
| 4. Run timed drills | `practice/aptitude-drill.py` |
| 5. Take weekly mocks | `practice/mock-*.md` |

## Universal Theory (all topics)

| Area | File | Topics |
|---|---|---|
| Quantitative | `quant-all-topics.md` | All 16: percentages, profit/loss/discount, SI/CI, TSD, time & work, pipes, ratios, partnership, averages, mixtures, ages, P&C, probability, number series, number system, geometry/DI/clocks/calendar |
| Logical Reasoning | `logical-all-types.md` | All 12 types: series, analogies, odd-one-out, syllogisms, coding-decoding, blood relations, direction, seating, puzzles/input-output, data sufficiency, statement-conclusion, figure series |
| Verbal Ability | `verbal-all-sections.md` | All 10 sections: grammar, vocab, synonyms/antonyms, spelling, sentence correction, fill blanks, para jumbles, RC, cloze, idioms |

## Question Banks (300 questions, answers included)

| Bank | Questions | Topics covered |
|---|---|---|
| `practice/quant-100.md` | 100 | All 16 quant topics, difficulty-tagged |
| `practice/logical-100.md` | 100 | All 12 reasoning types, difficulty-tagged |
| `practice/verbal-100.md` | 100 | All 10 verbal sections, difficulty-tagged |
| `practice/quant-50.md` / `logical-50.md` / `verbal-50.md` | 50 each | Second-pass drills (existing) |
| `practice/practice-set.md` | 30 | Mixed warm-up |

## Mock Tests (11 total)

### Generic (company-neutral, any company)
- `practice/mock-any-company-1.md` — 30 questions, 45 min (entry level)
- `practice/mock-any-company-2.md` — 40 questions, 60 min (standard)
- `practice/mock-any-company-3.md` — 45 questions, 60 min (hard — train harder than the real test)

### Company-pattern mocks
| Mock | Pattern | Focus |
|---|---|---|
| `practice/mock-tcs-nqt.md` | TCS NQT (54 Q, 85 min) | Balanced, no negative marking |
| `practice/mock-infosys.md` | Infosys (45 Q, 60 min) | Quant-heavy + puzzles |
| `practice/mock-cognizant.md` | Cognizant GenC (40 Q, 65 min) | Fast arithmetic, number series |
| `practice/mock-capgemini.md` | Capgemini (42 Q, 65 min) | Profit/loss, SI/CI, mixtures |
| `practice/mock-wipro.md` | Wipro NLTH (44 Q, 80 min) | Arithmetic + reasoning |
| `practice/mock-accenture.md` | Accenture (45 Q, 75 min) | Verbal-heavy cognitive |
| `practice/mock-zoho.md` | Zoho (40 Q, 90 min) | Advanced quant + puzzles |
| `practice/mock-deloitte.md` | Deloitte (44 Q, 90 min) | Reasoning-heavy, data sufficiency |

## Tools

```powershell
cd placement/aptitude

# Formula helpers (verify formulas run correctly)
python practice/aptitude-helpers.py

# Timed random drill — 10 mixed questions, 60s each
python practice/aptitude-drill.py

# 15 quant questions, 45s each
python practice/aptitude-drill.py quant 15

# Full 100-question quant marathon
python practice/aptitude-drill.py quant --all
```

## Core Speed Rules (Memorize Cold)

1. **Net percentage change** `a + b + (ab/100)` — +20% then -20% = **-4%**, not 0.
2. **SI vs CI difference for 2 years** = `P × (R/100)²`.
3. **Average speed (equal distances at a, b)** = `2ab / (a+b)` — harmonic mean.
4. **km/hr → m/s**: × 5/18.
5. **Work rates add**: A in a days + B in b days → together `ab/(a+b)` days.
6. **Successive discounts** 20% + 10% = single discount of **28%** (`100 → 80 → 72`).
7. **B's salary vs A** when A is 25% more: B is **20%** less (25/125), not 25%.
8. **Cyclicity of remainders** (e.g., 2^n mod 7 cycles 2,4,1) for remainder problems.

(Full list of 40: `speed-tricks-cheatsheet.md`.)

## The 4-Week Any Company Plan (summary)

| Week | Focus | End-of-week check |
|---|---|---|
| 1 | All 16 quant topics + quant-100 drills | Mock 1 ≥ 70% |
| 2 | All 12 logical + 10 verbal sections + drills | Mock 2 ≥ 70% |
| 3 | Speed rules + TCS/Infosys/Cognizant/Capgemini/Wipro/Accenture mocks | Mocks ≥ 75% |
| 4 | Zoho/Deloitte/hard mocks + error-log closure | Final mock ≥ 85% |

Full day-by-day schedule, error-log template and cut-off benchmarks per company:
`00-any-company-master-plan.md`.

## Study Plan (classic 3-week)

| Week | Focus |
|---|---|
| 1 | Quant: percentages, profit/loss, SI/CI, time-speed-distance, time-work — 15-20 problems/day |
| 2 | Quant: ratios, P&C, probability, number series + daily logical reasoning |
| 3 | Full-length timed mocks (TCS NQT / Infosys pattern) — at least 5, review every wrong answer |
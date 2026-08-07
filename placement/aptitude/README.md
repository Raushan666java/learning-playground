# Aptitude — Quant, Logical Reasoning & Verbal (TCS NQT / Infosys / Wipro / Accenture)

The aptitude round is the **first filter** at service companies (TCS NQT, Infosys InfyTQ, Wipro Elite/NLTH, Accenture Cognitive, Cognizant GenC, Capgemini). Time pressure is severe — roughly 1 question/minute — so the goal is **instant pattern recognition**, not re-deriving math every time.

## Topics Covered

| Area | File | Topics |
|---|---|---|
| Quantitative | `quantitative.md` | Percentages, Profit/Loss/Discount, SI/CI, Time-Speed-Distance, Time & Work, Ratio & Proportion, Permutations/Combinations/Probability, Number Series & Number System |
| Logical Reasoning | `logical-reasoning.md` | Blood Relations, Coding-Decoding, Syllogisms, Direction Sense, Seating Arrangements, Data Sufficiency |
| Verbal Ability | `verbal-ability.md` | Grammar rules, Para jumbles, Reading Comprehension strategy, Fill in the blanks |
| Practice | `practice/practice-set.md` | Full problem set with answers (drill these daily) |
| Formulas as code | `practice/aptitude-helpers.py` | SI/CI, TSD, P&C, probability helpers you can run & verify |

## Study Plan (2-3 Weeks)

| Week | Focus |
|---|---|
| 1 | Quant: percentages, profit/loss, SI/CI, time-speed-distance, time-work — 15-20 problems/day |
| 2 | Quant: ratios, P&C, probability, number series + daily logical reasoning |
| 3 | Full-length timed mocks (TCS NQT / Infosys pattern) — at least 5, review every wrong answer |

## Core Speed Rules (Memorize Cold)

1. **Net percentage change** `a + b + (ab/100)` — +20% then -20% = **-4%**, not 0.
2. **SI vs CI difference for 2 years** = `P × (R/100)²`.
3. **Average speed (equal distances at a, b)** = `2ab / (a+b)` — harmonic mean.
4. **km/hr → m/s**: × 5/18.
5. **Work rates add**: A in a days + B in b days → together `ab/(a+b)` days.
6. **Successive discounts** 20% + 10% = single discount of **28%** (`100 → 80 → 72`).
7. **B's salary vs A** when A is 25% more: B is **20%** less (25/125), not 25%.
8. **Cyclicity of remainders** (e.g., 2^n mod 7 cycles 2,4,1) for remainder problems.

## Practice

```powershell
cd placement/aptitude
python practice/aptitude-helpers.py   # verify formula helpers
# Then drill practice/practice-set.md daily (timed)
```

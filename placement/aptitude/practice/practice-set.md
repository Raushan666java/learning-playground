# Aptitude Practice Set — Drill Daily (Timed)

> Rule: 60-90 seconds per question. Verify with `python practice/aptitude-helpers.py` where formulas apply.
> Answers at the bottom — no peeking.

## Section A — Quantitative (20 questions)

1. What number is 25% of 25% of 25% of 3200?
2. A's salary is 20% less than B's. By what % is B's salary more than A's?
3. An article is sold at a 10% profit. If CP was ₹450, what is SP?
4. Successive discounts of 25% and 20% equal a single discount of?
5. CI on ₹20,000 at 10% for 2 years compounded annually?
6. SI on ₹8,000 at 12.5% for 3 years?
7. A train 110 m long crosses a pole in 6 seconds. Speed in km/hr?
8. A car travels 200 km at 40 km/hr and 200 km at 60 km/hr. Average speed?
9. A can finish a job in 12 days, B in 18 days. Both work, how many days?
10. Pipe A fills a tank in 8 h, pipe B empties in 12 h. Both open, fill time?
11. If 6 men can do a job in 10 days, how many days for 15 men?
12. Divide ₹1,800 among A, B, C in ratio 2:3:4. Share of C?
13. If a:b = 3:4 and b:c = 2:5, find a:c.
14. How many ways to arrange the letters of "APPLE"?
15. From a deck of 52 cards, P(draw a king)?
16. P(getting at least one head in 2 coin tosses)?
17. Next term: 2, 6, 12, 20, 30, ?
18. Next term: 1, 1, 2, 3, 5, 8, ?
19. Remainder of 7^100 divided by 5?
20. The sum of three consecutive odd numbers is 57. Largest?

## Section B — Logical Reasoning (10 questions)

21. A is the father of B. B is the mother of C. C is the sister of D. How is A related to D?
22. In a code, "STAR" is "TUBS" (+1). Decode "BCDE".
23. All students are people. Some people are tall. Conclusion: some students are tall — valid or invalid?
24. A person walks 4 km North, 3 km East, 4 km South. Distance from start?
25. Five friends sit in a row: P at one end; Q immediately left of R; S between Q and T. Valid arrangement?
26. What is the value of x? (1) x + y = 10 (2) x − y = 4. Sufficient together or alone?
27. Odd one out: 4, 9, 16, 25, 27.
28. If June 1 is Monday, what day is June 25?
29. Series: 2, 6, 18, 54, ?
30. If "DANCE" = 4151435 (A=1, E=5, C=3, D=4, N=14), what is "CODE"?

## Section C — Verbal (10 questions)

31. Choose correct: "Neither of the answers (is/are) correct."
32. "He is junior (than/to) everyone on the team."
33. Synonym of "expedite"?
34. Antonym of "ubiquitous"?
35. Fill: "The findings were ____ — two labs reached opposite conclusions."
36. Fill: "Despite the rain, the match ____ as scheduled."
37. Para jumble: (a) This reduces food waste. (b) Restaurants now track leftovers digitally. (c) Many cities have adopted the practice. → Order?
38. Correct the sentence: "Walking to the store, the rain started."
39. "Less" or "fewer": "There were (less/fewer) applicants this year."
40. The committee ___ divided on the issue. (was/were)

---

## Answers

**A:** 1) 50 (3200×0.25×0.25×0.25) · 2) 25% (20/80) · 3) ₹495 · 4) 40% (100→75→60) · 5) ₹4,200 · 6) ₹3,000 · 7) 66 km/hr (110/6 m/s × 18/5) · 8) 48 km/hr (2×40×60/100) · 9) 7.2 days (12×18/30) · 10) 24 h (1/8 − 1/12 = 1/24) · 11) 4 days (6×10/15) · 12) ₹800 · 13) 3:5 (make b=4→a=3, b=4; b=2→c=5 so b=4→c=10; a:c=3:10 — careful: b=4 and b=2 are same b, scale c: b:c=2:5=4:10 → a:c = 3:10) · 14) 5!/2! = 60 · 15) 4/52 = 1/13 · 16) 3/4 · 17) 42 (n(n+1)) · 18) 13 · 19) 2 (7^n mod 5 cycles 2,4,3,1; 100 mod 4 = 0 → 1... wait: 7 mod 5 = 2, 2^n mod 5 cycles 2,4,3,1; 100 mod 4 = 0 → 1. **Answer: 1**) · 20) 21 (15+17+19=51; 17+19+21=57)

**B:** 21) grandfather · 22) ABCD ("STAR"→"TUBS" is +1; "BCDE"−1 → "ABCD") · 23) Invalid (no conclusion) · 24) 3 km East · 25) P-S-Q-R-T or P-T-S-Q-R (check: Q immediately left of R ✓, S between Q and T ✓, P at end ✓ — e.g., P, T, S, Q, R) · 26) Both together (x=7, y=3) · 27) 27 (only non-perfect-square) · 28) Thursday (June 1 Mon → June 25 = Mon + 24 days = Mon + 3 = Thursday) · 29) 162 · 30) 31545 (C=3, O=15, D=4, E=5)

**C:** 31) is · 32) to · 33) speed up / hasten · 34) rare / scarce · 35) contradictory / conflicting · 36) proceeded / went ahead · 37) b → c → a ("this" in (a) refers to tracking in (b)) · 38) "Walking to the store, I got caught in the rain." · 39) fewer (countable) · 40) was (singular committee as a unit)

## Score Guide

| Score | Level | Next Step |
|---|---|---|
| 36-40 | Ready | Take full TCS NQT-style mocks |
| 26-35 | Good | Target weak sections, re-drill formulas |
| <26 | Needs work | Re-read `quantitative.md` + `logical-reasoning.md`, 15 problems/day |

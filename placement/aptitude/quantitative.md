# Quantitative Aptitude — Formulas + Solved Examples + Practice

## 1. Percentages

**Core formulas:**
```
Percentage = (Part / Whole) × 100
Percentage change = ((New - Old) / Old) × 100
Net change for successive a% and b% = a + b + (ab/100)  [keep signs]
```

**Key insight:** Percentages are just fractions out of 100. Convert to fractions for
speed: 50% = 1/2, 25% = 1/4, 20% = 1/5, 12.5% = 1/8, 33⅓% = 1/3, 10% = 1/10.
The §1 equivalence table lives in `speed-tricks-cheatsheet.md`.

**Solved Example 1:** A number is increased by 20% then decreased by 20%. Net change?
```
Let number = 100 → 120 (increase) → 96 (decrease 20% of 120 = 24).
Net = 96 - 100 = -4, so -4% (NOT 0 — classic trap).
Shortcut: a + b + ab/100 = 20 + (-20) + (20×-20/100) = 0 - 4 = -4%
```

**Solved Example 2:** A candidate got 60% of votes and won by 4000 votes. Total votes?
```
If candidate got 60%, the loser got 40%. Winning margin = 60 - 40 = 20%.
20% of total = 4000 → 1% = 200 → Total = 100 × 200 = 20,000 votes.
```

**Solved Example 3 (price rise / consumption):** Price of sugar rises 25%. By how much
must consumption fall to keep the bill constant?
```
Cut = r/(100+r) × 100% = 25/125 × 100 = 20%.
Sanity: 100 units at ₹100 = ₹10,000. New price ₹125, need 80 units → 100×125 = 12,500?
Wait: 80 units × ₹125 = ₹10,000 ✓. Consumption cut = 20%.
```

**Solved Example 4 (percent more/less asymmetry):** A's income is 25% more than B's.
By what percent is B's income less than A's?
```
Less% = r/(100+r) × 100 = 25/125 × 100 = 20%.
Note: "more than" and "less than" are NOT symmetric. 25% more ≠ 25% less.
```

**Practice:**
1. 25% of 25% of a number is 25. Find the number. *(Answer: 400)*
2. If A's salary is 25% more than B's, by what % is B's salary less than A's? *(Answer: 20%)*
3. Price increases 10%, then decreases 10%. Net effect? *(Answer: -1%)*
4. A number is increased by 12% and then the result is decreased by 12%. Net change?
   *(Answer: -1.44% — use 12 + (-12) + (12×-12/100) = -1.44)*
5. 32% of 250 = ? *(Answer: 80 — think 250 × 32/100)*
6. If 30% of x = 60, then x = ? *(Answer: 200)*

---

## 2. Profit, Loss & Discount

```
Profit = SP - CP                 Loss = CP - SP
Profit % = (Profit / CP) × 100   Loss % = (Loss / CP) × 100
SP = CP × (1 + Profit%/100)      CP = SP / (1 + Profit%/100)
SP = MP × (1 - Discount%/100)    MP = SP / (1 - Discount%/100)
Successive discounts d1, d2 = single d = d1 + d2 - (d1×d2)/100
```

**Key insight:** Profit/loss is ALWAYS on CP; discount is ALWAYS on MP. Chain through
CP = 100 to avoid fractions.

**Solved Example 1:** Item marked 40% above CP, 25% discount given. Profit %?
```
CP = 100 → MP = 140 → SP = 140 × (1 - 0.25) = 140 × 0.75 = 105.
Profit = 105 - 100 = 5 → Profit % = 5%.
```

**Solved Example 2:** Sold at 10% loss; had he sold for ₹80 more, he'd gain 10%. CP?
```
The ₹80 bridges loss% and profit%. Total swing = 10 + 10 = 20% of CP.
20% of CP = 80 → CP = 80 × 5 = ₹400.
```

**Solved Example 3 (successive discounts):** Two successive discounts of 20% and 10%.
Single equivalent discount?
```
d = d1 + d2 - d1×d2/100 = 20 + 10 - (20×10/100) = 30 - 2 = 28%.
Check: MP 100 → 80 → 72. Discount from 100 to 72 = 28% ✓.
```

**Solved Example 4 (CP from two selling conditions):** A man sells an article at 15%
profit. If he had sold it at 5% profit, he would get ₹20 less. Find CP.
```
Difference in profit = 10% of CP = ₹20 → CP = ₹200.
```

**Practice:**
4. Sold at 10% loss; had he sold for ₹80 more, he'd gain 10%. CP? *(Answer: ₹400)*
5. Successive discounts of 20% and 10% = single discount of? *(Answer: 28%)*
6. A shopkeeper marks goods 25% above CP and gives 20% discount. Profit %?
   *(Answer: 0% — 100 → 125 → 100)*
7. CP = ₹500, sold at 8% profit. SP? *(Answer: ₹540)*
8. MP = ₹800, discount 15%. SP? *(Answer: ₹680)*

---

## 3. Simple Interest & Compound Interest

```
SI = (P × R × T) / 100
Amount (SI) = P + SI = P(1 + RT/100)
CI = P × (1 + R/100)^T - P
Amount (CI) = P × (1 + R/100)^T
CI - SI (2 years) = P × (R/100)²
CI - SI (3 years) = P × (R/100)² × (3 + R/100)
SI doubling time = 100/R years
```

**Key insight:** Under SI the principal stays fixed each year; under CI it grows. For
2 years, CI - SI = P(R/100)² exactly. Also, a sum doubles at SI rate R in `100/R` years.

**Solved Example 1:** CI on ₹10,000 for 2 years at 10% p.a.
```
Amount = 10000 × (1.10)² = 10000 × 1.21 = 12,100.
CI = 12,100 - 10,000 = ₹1,210.
```

**Solved Example 2:** Difference between CI and SI for 2 years at 10% is ₹100. Find sum.
```
CI - SI = P × (R/100)² → 100 = P × (0.10)² = P × 0.01 → P = 10,000.
```

**Solved Example 3:** A sum doubles in 8 years at simple interest. Find rate.
```
Si doubling: R = 100/T = 100/8 = 12.5% p.a.
Rule: R = 100/n where n = number of years to double.
```

**Solved Example 4:** A sum amounts to ₹1,210 in 2 years at CI at 10%. Find the sum.
```
A = P(1.10)² = P × 1.21 = 1210 → P = 1210/1.21 = ₹1,000.
(Rapid: 1.21 reciprocal is 100/121; 1210 × 100/121 = 1000.)
```

**Solved Example 5 (SI only):** SI on ₹2,000 for 3 years at 5% p.a.?
```
SI = (2000 × 5 × 3)/100 = ₹300.
```

**Practice:**
6. Difference between CI and SI for 2 years at 10% is ₹100. Find sum. *(Answer: ₹10,000)*
7. A sum doubles in 8 years at SI. Find rate. *(Answer: 12.5%)*
8. CI on ₹5,000 for 2 years at 5% p.a.? *(Answer: ₹512.50 — 5000×1.1025 - 5000)*
9. SI on ₹8,000 for 4 years at 6% p.a.? *(Answer: ₹1,920)*

---

## 4. Time, Speed & Distance

```
Speed = Distance / Time
Distance = Speed × Time
km/hr → m/s: ×5/18          m/s → km/hr: ×18/5
Avg speed (equal distances a, b) = 2ab/(a+b)
Relative speed: same direction → subtract; opposite → add
Train crossing pole = train length / speed
Train crossing platform = (train + platform) / speed
```

**Key insight:** Convert units FIRST. A train crossing anything adds its own length.
Average speed over equal distances is the harmonic mean `2ab/(a+b)`, never the
arithmetic mean.

**Solved Example 1:** Train 150m long crosses a 250m platform in 20s. Speed in km/hr?
```
Total distance = 150 + 250 = 400m.
Speed = 400/20 = 20 m/s → ×18/5 = 72 km/hr.
```

**Solved Example 2:** Car covers 300 km at 60 km/hr, returns at 40 km/hr. Avg speed?
```
Equal distances → Avg = 2ab/(a+b) = 2×60×40/(60+40) = 4800/100 = 48 km/hr.
```

**Solved Example 3 (relative speed, opposite):** Trains 120m and 180m move opposite at
60 and 40 km/hr. Time to cross each other?
```
Relative speed = 60 + 40 = 100 km/hr = 100 × 5/18 = 27.78 m/s.
Total length = 120 + 180 = 300m. Time = 300/27.78 ≈ 10.8 s.
```

**Solved Example 4 (relative speed, same direction):** A 200m train at 72 km/hr overtakes
a man walking at 4 km/hr in the same direction. Time?
```
Relative speed = 72 - 4 = 68 km/hr = 68 × 5/18 = 18.89 m/s.
Time = 200/18.89 ≈ 10.6 s.
```

**Solved Example 5:** A person covers a distance at 5 km/hr and returns at 10 km/hr.
Average speed?
```
Avg = 2×5×10/(5+10) = 100/15 = 6.67 km/hr.
```

**Practice:**
8. Trains 120m and 180m, opposite directions at 60 and 40 km/hr. Time to cross?
   *(Answer: ≈10.8 s)*
9. Car covers 300 km at 60 km/hr, returns at 40 km/hr. Average speed? *(Answer: 48 km/hr)*
10. A 150m train at 54 km/hr crosses a 90m platform. Time? *(Answer: length 240m,
    speed 15 m/s → 16 s)*
11. Two trains running toward each other at 45 and 55 km/hr cover a combined distance
    of 500m. Time to pass? *(Answer: rel speed 100 km/hr = 27.78 m/s → 18 s)*

---

## 4b. Boats & Streams

```
Downstream speed (D) = boat speed (b) + stream speed (s)
Upstream speed (U) = b - s
Boat speed b = (D + U) / 2
Stream speed s = (D - U) / 2
```

**Key insight:** The two unknowns are boat speed and stream speed and you get exactly
two equations from downstream/upstream. Memorize the (D+U)/2 and (D-U)/2 formulas.

**Solved Example 1:** A boat travels 30 km downstream in 3 hours and 30 km upstream in
5 hours. Find boat and stream speed.
```
D = 30/3 = 10 km/hr; U = 30/5 = 6 km/hr.
b = (10+6)/2 = 8 km/hr; s = (10-6)/2 = 2 km/hr.
```

**Solved Example 2:** Boat speed in still water is 8 km/hr, stream 2 km/hr. Time to go
30 km downstream and return?
```
Downstream = 8+2 = 10 km/hr → 30/10 = 3 h.
Upstream = 8-2 = 6 km/hr → 30/6 = 5 h. Total = 8 hours.
```

**Practice:**
12. Time downstream = 6 h, upstream = 10 h for same distance. Ratio of boat to stream
    speed? *(Answer: 2:1 — since d/(b+s)=6, d/(b-s)=10 → (b+s)/(b-s)=10/6 → b/s=4/1,
    so b:s = ... solve: 6(b+s)=10(b-s) → 6b+6s=10b-10s → 16s=4b → b:s=4:1)*
13. A boat goes 10 km upstream in 2 hours and 15 km downstream in 3 hours. Stream speed?
    *(Answer: U=5, D=5 → stream = 0 km/hr)*

---

## 5. Time & Work

```
A in a days → rate 1/a of the work per day.
Combined rate = sum of rates.
Together A(a) and B(b): ab/(a+b) days.
Man-days = men × days = constant for fixed work.
If A is k times as good as B → rates ratio k:1.
```

**Key insight:** Convert everyone to a "per day" fraction, add fractions, invert.
The `ab/(a+b)` shortcut only works when the whole work = 1 and both work together to
completion with no one leaving early.

**Solved Example 1:** A does a job in 10 days, B in 15. Together?
```
A rate = 1/10, B rate = 1/15.
Combined = 1/10 + 1/15 = 3/30 + 2/30 = 5/30 = 1/6 → 6 days.
Shortcut: 10×15/(10+15) = 150/25 = 6 days.
```

**Solved Example 2:** A: 20 days, B: 30 days. They work 5 days together, A leaves.
Days for B to finish?
```
Together rate = 1/20 + 1/30 = 5/60 = 1/12 → 12 days together.
In 5 days they do 5/12. Remaining = 7/12.
B alone does 1/30 per day → days = (7/12)/(1/30) = 7/12 × 30 = 17.5 days.
```

**Solved Example 3 (men-days):** 20 men complete a job in 12 days. How many men for
8 days?
```
Man-days = 20 × 12 = 240. For 8 days: 240/8 = 30 men.
```

**Solved Example 4 (A twice as good):** A is twice as good as B. Together they finish
in 12 days. Time for A alone?
```
If B rate = x, A rate = 2x. Total rate = 3x = 1/12 → x = 1/36.
A alone rate = 2x = 2/36 = 1/18 → A alone = 18 days.
```

**Practice:**
10. A: 20 days, B: 30 days. They work 5 days together, A leaves. Days for B to finish?
    *(Answer: 17.5 days)*
11. A does a job in 12 days, B in 18 days. Together? *(Answer: 7.2 days)*
12. X and Y finish a work in 20 days; Y alone in 30 days. X alone? *(Answer: 60 days)*
13. 15 men do a job in 10 days. How many days for 25 men? *(Answer: 6 days — 150/25)*

---

## 5b. Pipes & Cisterns

```
Fill pipes → positive rate (+1/t).
Empty/leak pipes → negative rate (-1/t).
Combined fill time = 1 / (sum of signed rates).
```

**Key insight:** When a leak (emptying pipe) is slower than the fill rate, the net rate
is still positive but the tank fills slower — the resulting time is LONGER than the fill
time alone. Sanity-check big numbers against small rates.

**Solved Example 1:** Pipes A, B fill in 12, 15 h; C empties in 20 h. All open together,
time to fill?
```
Net rate = 1/12 + 1/15 - 1/20.
LCM of 12,15,20 = 60 → 5/60 + 4/60 - 3/60 = 6/60 = 1/10 → 10 hours.
```

**Solved Example 2:** A pipe fills a tank in 6 hours. A leak empties it in 9 hours.
If both are open, time to fill?
```
Rate = 1/6 - 1/9 = 3/18 - 2/18 = 1/18 → 18 hours (longer than 6 — sanity check ✓).
```

**Solved Example 3:** Two pipes fill in 4 and 6 hours; a third empties in 8 hours.
All together?
```
LCM 24 → 6/24 + 4/24 - 3/24 = 7/24 → 24/7 ≈ 3.43 hours.
```

**Practice:**
14. Pipes A, B fill in 12, 15 h; C empties in 20 h. All open together? *(Answer: 10 h)*
15. A fills in 8 h, a leak empties it in 12 h. Time to fill? *(Answer: 24 h)*
16. Two pipes fill in 10 and 15 h. Together, how long? *(Answer: 6 h)*

---

## 6. Ratio & Proportion

```
a : b = a/b. Ratio is dimensionless.
If a:b = x:y, then a = kx, b = ky for some k.
Compound ratios: a:b and b:c → a:b:c by scaling b to LCM.
Proportion: a/b = c/d → ad = bc (cross multiply).
```

**Key insight:** Introduce the common multiplier k (a = kx, b = ky) to turn ratio
problems into a single equation. Use this for age, money division, and "adding to both"
problems.

**Solved Example 1:** ₹4200 divided among A, B, C in ratio 2:3:5.
```
Total parts = 2+3+5 = 10. Each part = 4200/10 = 420.
A = 2×420 = 840, B = 3×420 = 1260, C = 5×420 = 2100.
```

**Solved Example 2:** Numbers in ratio 3:5; adding 9 to both gives 3:4. Find numbers.
```
Let numbers = 3k and 5k. After adding 9: (3k+9)/(5k+9) = 3/4.
Cross multiply: 4(3k+9) = 3(5k+9) → 12k+36 = 15k+27 → 3k = 9 → k = 3.
Numbers = 9 and 15. Check: (9+9)/(15+9) = 18/24 = 3/4 ✓.
```

**Solved Example 3:** a:b = 2:3 and b:c = 4:5 → a:b:c?
```
Make b equal in both. b = 3 in first, 4 in second → LCM = 12.
Scale first by 4: a:b = 8:12. Scale second by 3: b:c = 12:15.
a:b:c = 8:12:15.
```

**Solved Example 4 (partnership):** A invests ₹2000 for 6 months, B ₹3000 for 4 months.
Share ₹1800 profit.
```
A's capital × time = 2000 × 6 = 12000; B's = 3000 × 4 = 12000. Ratio 1:1.
Each gets ₹900.
```

**Practice:**
12. Numbers in ratio 3:5; adding 9 to both gives 3:4. Find numbers. *(Answer: 9 and 15)*
13. a:b = 2:3 and b:c = 4:5 → a:b:c? *(Answer: 8:12:15)*
14. Divide ₹1500 in ratio 2:3. Larger share? *(Answer: ₹900)*
15. If x:y = 4:5, the value of x when y = 20? *(Answer: 16)*

---

## 6b. Averages

```
Average = Sum / Number of items.
Sum = Average × Number.
New average after adding/removing = new sum / new count.
Weighted average = (n1×a1 + n2×a2) / (n1 + n2).
```

**Key insight:** Convert average problems to SUM problems (multiply average by count).
When one number replaces another, track the SUM change, not the average change.

**Solved Example 1:** Average of 5 numbers is 16. Sum?
```
Sum = 16 × 5 = 80.
```

**Solved Example 2:** Average of 10 numbers is 20. One number 25 is replaced by 45.
New average?
```
Old sum = 200. New number raises sum by 20 → new sum = 220.
New average = 220/10 = 22.
```

**Solved Example 3 (weighted):** Class of 20 boys averaging 60 and 10 girls averaging 45.
Overall average?
```
Total = 20×60 + 10×45 = 1200 + 450 = 1650. Count = 30. Avg = 1650/30 = 55.
```

**Solved Example 4:** Average age of 4 people is 25. A 30-year-old joins. New average?
```
Old sum = 100. New sum = 130. Count 5. Avg = 130/5 = 26.
```

**Practice:**
16. Average of 6 numbers is 12. One number 8 is replaced by 20. New average?
    *(Answer: old sum 72, new 84, /6 = 14)*
17. Average speed is a special average: a car goes 30 km/hr for 1h and 50 km/hr for 3h.
    Average speed? *(Answer: total distance 30+150=180, total time 4h → 45 km/hr)*
18. Mean of 5 numbers is 15; mean of another 5 is 25. Combined mean?
    *(Answer: (75+125)/10 = 20)*

---

## 7. Permutations, Combinations & Probability

```
nPr = n! / (n-r)!                 nCr = n! / (r!(n-r)!)
nPr = nCr × r!                    nC0 = nCn = 1, nC1 = n
Probability = Favorable / Total
"At least one" = 1 - P(none)
Order matters → permutation; order doesn't → combination ("arranged" = P, "chosen" = C)
```

**Key insight:** Decide P vs C by asking "does the ORDER matter?" Desk arrangement
(which seat) = P; choosing a team (who's on it) = C. For probability, always define the
total sample space first.

**Solved Example 1:** 5 people in a row: 5! = 120 ways.
```
Arranging = permutation with all 5 → 5! = 5×4×3×2×1 = 120.
```

**Solved Example 2:** Committee of 4 from 5 men + 3 women with ≥2 women.
```
Case 1: 2 women + 2 men = C(3,2)×C(5,2) = 3×10 = 30.
Case 2: 3 women + 1 man = C(3,3)×C(5,1) = 1×5 = 5.
Total = 30 + 5 = 35.
```

**Solved Example 3:** Two dice, sum = 8.
```
Favorable outcomes: (2,6)(3,5)(4,4)(5,3)(6,2) = 5.
Total = 36 → P = 5/36.
```

**Solved Example 4:** 4-digit numbers from digits 1-9 without repetition.
```
Arrange 4 chosen digits in order → 9P4 = 9×8×7×6 = 3024.
```

**Solved Example 5 (at least one):** 3 coins tossed, at least one head.
```
P(none) = all tails = 1/8. P(at least one head) = 1 - 1/8 = 7/8.
```

**Solved Example 6:** Bag with 4 red, 6 blue. P(draw 2 red).
```
Favorable = C(4,2) = 6. Total = C(10,2) = 45. P = 6/45 = 2/15.
```

**Practice:**
14. 4-digit numbers from digits 1-9 without repetition? *(Answer: 9P4 = 3024)*
15. Bag: 4 red, 6 blue. P(draw 2 red)? *(Answer: 2/15)*
16. Ways to arrange the letters of the word "APPLE" (P repeats). *(Answer: 5!/2! = 60)*
17. P(rolling a sum of 9 with two dice)? *(Answer: 4/36 = 1/9 — (3,6)(4,5)(5,4)(6,3))*
18. Team of 3 from 6 people. *(Answer: C(6,3) = 20)*

---

## 8. Number Series & Number System

**Recognize instantly:**
- Arithmetic: 2, 5, 8, 11… (constant difference)
- Geometric: 3, 6, 12, 24… (constant ratio)
- Squares/Cubes: 1, 4, 9, 16… / 1, 8, 27, 64…
- n(n+1): 2, 6, 12, 20, 30…
- Fibonacci: 2, 3, 5, 8, 13, 21…
- Alternating operators, prime series, digit-sum patterns

**Solved Example 1:** Next term in 1, 4, 9, 16, 25, ? → 36 (squares).

**Solved Example 2 (cyclicity):** Remainder when 2^100 ÷ 7?
```
2^n mod 7 cycles: 2, 4, 1 (length 3). 100 mod 3 = 1 → remainder = 2.
```

**Solved Example 3 (cyclicity, last digit):** Last digit of 7^250?
```
7^n cycles: 7, 9, 3, 1 (length 4). 250 mod 4 = 2 → position 2 → last digit 9.
```

**Solved Example 4:** Find the 15th term of sequence 3, 6, 9, 12...
```
Arithmetic with d = 3. nth term = a + (n-1)d = 3 + 14×3 = 45.
```

**Practice:**
16. 2, 3, 5, 8, 13, 21, ? *(Answer: 34)*
17. Remainder of 3^100 ÷ 8? *(Answer: 1 — 3^n mod 8 cycles 3,1)*
18. Last digit of 2^100? *(Answer: 6 — cycle 2,4,8,6; 100 mod 4 = 0 → 6)*
19. 0, 7, 26, 63, 124, ? *(Answer: 215 — n³-1: 0=1³-1, 7=2³-1, 26=3³-1...)*

---

## 9. Numbers — HCF, LCM & Divisibility

```
HCF(a,b) × LCM(a,b) = a × b
Prime factorization method: HCF = product of common LOWEST powers,
  LCM = product of ALL highest powers.
Divisibility: 2 (even), 3 (digit sum multiple of 3), 4 (last 2 digits),
  5 (ends 0/5), 9 (digit sum multiple of 9), 11 (alternating sum multiple of 11).
Remainder: N mod d via cyclicity or digit rules.
```

**Key insight:** HCF-LCM-of-two-numbers first move is always `HCF × LCM = product`.
For three+ numbers, use prime factorizations.

**Solved Example 1:** HCF and LCM of 12 and 18.
```
Prime factors: 12 = 2²×3, 18 = 2×3².
HCF = 2×3 = 6. LCM = 2²×3² = 36. Check: 6×36 = 216 = 12×18 ✓.
```

**Solved Example 2:** Two numbers have HCF 6 and LCM 72; one is 18. The other?
```
HCF × LCM = product → 6 × 72 = 18 × other → other = 432/18 = 24.
```

**Solved Example 3:** Divisibility of 729 by 9?
```
Digit sum = 7+2+9 = 18, divisible by 9 → 729 divisible by 9 (729 = 9×81).
```

**Solved Example 4:** Is 1210 divisible by 11?
```
Alternating sum: (0 - 1 + 2 - 1) using digits from right: 1210 → (0+2) - (1+1) = 2-2 = 0,
divisible → yes (1210 = 11×110).
```

**Practice:**
20. HCF of 24 and 36? *(Answer: 12)*
21. LCM of 8, 12, 18? *(Answer: 72 — 2³×3²)*
22. Two numbers with product 2880 and HCF 24 → LCM? *(Answer: 120 — 2880/24)*

---

## 10. Simplification & Approximation

```
Follow BODMAS: Brackets, Orders (powers/roots), Division, Multiplication, Addition,
Subtraction.
Approximation: round to friendly numbers, then correct.
% shortcuts: 10% = /10, 20% = /5, 25% = /4, 50% = /2.
```

**Key insight:** BODMAS errors are the #1 careless loss. Always resolve brackets inner
to outer, then orders, then divide/multiply (left to right), then add/subtract.
Approximation lets you answer MCQs whose options are far apart without exact arithmetic.

**Solved Example 1:** 24 ÷ 3 × 2 + 4 = ?
```
No brackets: division then multiplication left to right: 24÷3 = 8, ×2 = 16, +4 = 20.
(Common MCQ trap puts 8 as the answer if someone adds 3+4 first — BODMAS forbids it.)
```

**Solved Example 2:** 15 + 3 × (10 - 4) = ?
```
Brackets: 10-4 = 6. Then 3 × 6 = 18. Then 15 + 18 = 33.
```

**Solved Example 3 (approx):** Which is closest to 47.8% of 199?
```
≈ 50% of 200 = 100. Exact closer: 0.478 × 199 ≈ 95. Options widely spaced → pick near 95.
```

**Solved Example 4:** Compute 2^5 × 2^3 = ?
```
2^8 = 256 (exponent addition rule).
```

**Practice:**
23. 18 - 3 × (4 + 2) = ? *(Answer: 0 — 4+2=6, 3×6=18, 18-18=0)*
24. 100/4 × 5 = ? *(Answer: 125 — /4=25, ×5=125)*
25. Approximate 31% of 402? *(Answer: ≈124)*

---

## 11. Clocks & Calendar

```
Angle between hands for time H:M = |30H - 5.5M|  (take smaller angle if >180°)
Hands overlap every 65 5/11 minutes.
Hands are opposite every 65 5/11 min after each overlap.
Odd days: normal year = 1, leap year = 2.
Day of week = (reference day + odd days) mod 7.
```

**Key insight:** The clock is a relative-speed problem: minute hand gains 5.5° per
minute on the hour hand (360°/60 - 30°/60 = 6 - 0.5 = 5.5). Calendar questions need
only odd-day counting.

**Solved Example 1:** Angle at 4:30.
```
|30×4 - 5.5×30| = |120 - 165| = 45°.
```

**Solved Example 2:** Angle at 3:00.
```
|30×3 - 5.5×0| = |90 - 0| = 90°.
```

**Solved Example 3:** If today is Monday, what day after 15 days?
```
15 mod 7 = 1 → Monday + 1 = Tuesday.
```

**Solved Example 4:** How many odd days in 3 consecutive normal years?
```
3 × 1 = 3 odd days.
```

**Practice:**
26. Angle at 6:30? *(Answer: |180 - 165| = 15°)*
27. Angle at 2:10? *(Answer: |60 - 55| = 5°)*
28. Today is Wednesday; after 20 days? *(Answer: Tuesday — 20 mod 7 = 6 → Wed+6 = Tue)*

---

## 12. Data Interpretation (Tables, Bar & Line Graphs)

**Method:**
1. Read the table/graph headers and units FIRST (percent, ₹, thousands, etc.).
2. Identify what each row/column represents before computing.
3. Answer questions by locating the exact cell/sector, then one calculation.
4. For percentages from a pie/bar, percent × total = value; value / total = percent.

**Solved Example (table):**

| Year | Sales (₹ lakh) | Expenses (₹ lakh) |
|---|---|---|
| 2020 | 120 | 90 |
| 2021 | 150 | 100 |
| 2022 | 180 | 120 |

Q1: Profit (sales - expenses) in 2022?
```
180 - 120 = ₹60 lakh.
```

Q2: Profit percentage in 2021?
```
Profit = 150 - 100 = 50. Profit % = 50/100 × 100 = 50% (on expenses) OR 50/150
on sales = 33.33%. Always match the question's base.
```

Q3: Percent increase in sales from 2020 to 2022?
```
(180 - 120)/120 × 100 = 60/120 × 100 = 50%.
```

**Solved Example (pie chart concept):** A circle representing 900 students, 40% study
commerce. Number studying commerce?
```
40% of 900 = 0.40 × 900 = 360 students.
```

**Practice:**
29. From the year table, profit in 2020? *(Answer: ₹30 lakh)*
30. Percent increase in expenses 2021 → 2022? *(Answer: (120-100)/100 = 20%)*
31. If 25% of 800 = engineering students, count? *(Answer: 200)*

---

## 13. Mensuration

```
Square: P = 4a, A = a². Rectangle: P = 2(l+b), A = lb.
Circle: C = 2πr, A = πr². Triangle: A = ½bh.
Right triangle: a² + b² = c². Triples 3-4-5, 5-12-13, 8-15-17.
Cube: V = a³, surface = 6a². Cuboid: V = lwh.
Cylinder: V = πr²h, curved SA = 2πrh. Sphere: V = 4/3πr³.
Perimeter of combined figures = sum of external edges only.
```

**Key insight:** Rectangle-area problems (max area with fixed perimeter = square) and
path/rug questions (subtract inner area from outer) are common. Use π ≈ 3.14 or 22/7.

**Solved Example 1:** A square has diagonal 10. Area?
```
Area = d²/2 = 100/2 = 50.
```

**Solved Example 2:** A rectangular field 30m × 20m, a path 2m wide inside the border.
Area of path?
```
Outer = 30×20 = 600. Inner = (30-4)×(20-4) = 26×16 = 416.
Path = 600 - 416 = 184 m².
```

**Solved Example 3:** Circumference of a circle is 88 cm (π=22/7). Radius?
```
2πr = 88 → r = 88/(2×22/7) = 88×7/44 = 14 cm.
```

**Solved Example 4:** Volume of a cube with edge 5.
```
V = 5³ = 125 cubic units.
```

**Practice:**
32. Area of a square with perimeter 40? *(Answer: side 10 → area 100)*
33. Diameter of a circle with area 154 (π=22/7)? *(Answer: r² = 154×7/22 = 49 → r=7,
    diameter 14)*
34. Volume of a cuboid 2 × 3 × 4? *(Answer: 24)*

---

## 14. Formulas Cheat-Sheet (Memorize Cold)

```
Percentages:      Change = change/base × 100; net a,b = a+b+ab/100
Profit/Loss:      P% = P/CP ×100; SP = CP(1+P%/100); CP = SP/(1+P%/100)
Discount chain:   CP → MP = CP(1+m%) → SP = MP(1-d%) → profit% on CP
SI:               SI = PRT/100; Amount = P + SI
CI:               A = P(1+R/100)^T; CI = A - P
CI-SI 2yr:        P(R/100)²;  3yr: P(R/100)²(3+R/100)
Speed:            v = d/t; m/s↔km/hr ×5/18 or ×18/5
Avg speed (equal d): 2ab/(a+b)
Relative speed:   opposite = sum, same = difference
Boats:            b=(D+U)/2, s=(D-U)/2
Work:             combined days = ab/(a+b); man-days constant
Pipes:            net rate = sum of signed rates
Ratio:            a:b = k → a=kx,b=ky; cross-multiply for proportion
Averages:         Sum = avg × count; weighted avg
P&C:              nPr = n!/(n-r)!; nCr = n!/(r!(n-r)!)
Probability:      P = favorable/total; at-least-one = 1 - P(none)
Cyclicity:        last digit via mod 4 cycles; remainder via mod cycles
HCF×LCM:          = product of the two numbers
Clock:            angle = |30H - 5.5M|
Mensuration:      square A=a²; rect A=lb; circle A=πr²,C=2πr; tri A=½bh
```

---

## 15. Common Mistakes (Check Yourself)

1. **Percent more vs less asymmetry:** 25% more than B ⇒ B is 20% less, not 25% less.
2. **Discount on MP, profit on CP:** never compute profit directly from final SP without
   the CP chain.
3. **`ab/(a+b)` only for full-together work:** fails when someone leaves early.
4. **Average speed ≠ arithmetic mean:** it is `2ab/(a+b)` for equal distances.
5. **Forgetting train's own length** when crossing a platform/another train.
6. **BODMAS order:** division before multiplication left-to-right; students often add
   before dividing.
7. **CI vs SI base:** CI recomputes on the growing amount each year.
8. **P vs C confusion:** "arranged/seated/ordered" → permutation; "chosen/team" →
   combination.
9. **x² = 9 ⇒ x = ±3:** never forget the negative root in sufficiency/absolute problems.
10. **Rounding trap in DI:** read whether the base is sales or expenses before computing
    percent.
11. **Leak pipe makes fill time LONGER** (smaller net rate), not shorter.
12. **Cyclicity mod handling:** use exponent mod cycle LENGTH, and map remainder 0 to the
    last digit/position.

---

## Rapid-Fire Quick Test (Answer in <60s each)

1. A 20% discount on a marked price of ₹500 gives what SP? → ₹400
2. 60 km/hr in m/s? → 16.67
3. A and B together finish in 6 days; A alone in 10. B alone? → 15 days
4. 5! + 3! = ? → 126
5. P(rolling a 6 on one die) = ? → 1/6
6. CI − SI for 3 years at 10% on ₹10,000? → ₹310 (use P(R/100)²(3 + R/100))
7. Next: 3, 6, 12, 24, ? → 48
8. x increased by 50% then reduced by 33⅓% → net? → 0% change
9. HCF of 16 and 24? → 8
10. Angle between clock hands at 3:30? → |90 - 165| = 75°
11. Average of first 5 natural numbers? → 3
12. Downstream speed 10, upstream 6 → boat speed? → 8

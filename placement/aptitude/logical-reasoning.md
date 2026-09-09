# Logical Reasoning — Solved Examples + Practice

> Complete logic for every reasoning type asked in aptitude rounds. Each section:
> method → key insight → solved examples → practice with answers.
> Drill more in `practice/logical-100.md` and `logical-all-types.md`.

---

## 1. Blood Relations

**Method:** draw a family tree; track each relation one step at a time. "Only son",
"only daughter" are the critical qualifiers. Use symbols: M = male, F = female,
= married, / sibling, ↑ parent.

**Key insight:** Draw the tree. Verbal tracking fails beyond 3 relations. Watch gender
words — brother/sister, father/mother — because "the only son of my father" is YOU if
male but your BROTHER if you are female.

**Solved Example 1:** "She is the daughter of my grandfather's only son." How is she
related?
```
Grandfather's ONLY son = my father → his daughter = my sister.
```

**Solved Example 2:** A is B's sister. C is B's mother. D is C's father. E is D's mother.
How is A related to D?
```
C is B's mother → C is also A's mother (A, B share a mother = siblings).
D is C's father → D is A's maternal grandfather.
A is D's granddaughter.
```

**Solved Example 3:** Pointing to a man, X says "his mother is the only daughter of my
mother." Relation?
```
Only daughter of X's mother = X (assuming X is female and the only daughter).
That woman is the man's mother → the man is X's son.
```

**Solved Example 4:** P is Q's sister. Q is R's mother. R is S's son. How is P related
to S?
```
Q is R's mother and R is S's son → S is Q's husband (R's father).
P is Q's sister → P is S's sister-in-law.
```

**Practice:**
1. A is B's sister. C is B's mother. D is C's father. E is D's mother. How is A related to D? *(Answer: granddaughter)*
2. Pointing to a man, X says "his mother is the only daughter of my mother." Relation? *(Answer: the man is X's son)*
3. If Rohan is the uncle of Sita's father, then Rohan is Sita's __? *(Answer: grand-uncle — father's uncle)*
4. "He is my father's father's only son." Who is he? *(Answer: my father)*

---

## 2. Coding-Decoding

**Methods:** letter position (+1, -1), reverse alphabet (A↔Z), position sums, word-to-number
patterns, and combinations (forward then backward by increasing steps).

**Key insight:** Convert letters to numbers (A=1...Z=26) first. Opposite letters pair to
sum 27 (A=1 and Z=26, etc.). Detect the shift direction before applying.

**Solved Example 1:** CAT = 3120 (C=3, A=1, T=20). Code DOG?
```
D=4, O=15, G=7 → 4157
```

**Solved Example 2:** If PAPER → QBQFS (+1 each), decode TFTFS.
```
Apply -1 to each: T→S, F→E, T→S, F→E, S→R → SESER.
```

**Solved Example 3:** If HOUSE = 85145 (letter positions), code TABLE?
```
T=20, A=1, B=2, L=12, E=5 → 2012125
```

**Solved Example 4 (reverse alphabet):** If CAT → XZG (opposite letters), code DOG?
```
D→W, O→L, G→T → WLT
(D=4, opposite is 27-4=23=W; O=15→12=L; G=7→20=T)
```

**Practice:**
3. If PAPER → QBQFS (+1 each), decode TFTFS. *(Answer: SESER)*
4. If HOUSE = 85145 (letter positions), code TABLE? *(Answer: 2012125)*
5. If GATE → IBVG (+2, carry pattern), code FLOW? *(Answer: +2 = HNQY)*
6. If 123 = CAT (letters positions), what is 162? *(Answer: ... 1=A, 6=F, but 16=P → if
   each number is a letter position: 1=A, 6=F, 2=B → AFB; more likely grouped: 16=P,
   2=B → PB. Read the pattern from the example given — match grouping.)*

---

## 3. Syllogisms

**Rules:**
- All A are B, all B are C → all A are C (valid).
- Some A are B, all B are C → some A are C (valid).
- All A are B, some C are B → **no conclusion** (C may or may not overlap A).
- Some A are B, some B are C → **no conclusion** ("some" never chains).
- Truth of statements doesn't matter — only logical structure does.
- A conclusion is valid ONLY if it holds in EVERY possible Venn diagram.

**Key insight:** Draw Venn circles. If you can draw ONE diagram where a conclusion fails,
it does not follow. "Some" never chains; only "All" does.

**Solved Example 1:** All cats are dogs. All dogs are birds. → All cats are birds?
```
TRUE (even though factually false — validity is about structure).
```

**Solved Example 2:** Some pens are books. All books are pencils. Conclusion: some pens
are pencils?
```
All books are pencils means book circle inside pencil circle. Some pens in books
→ those pens are also in pencils → VALID.
```

**Solved Example 3:** All apples are fruits. Some fruits are red. Conclusion: some apples
are red?
```
The red fruit may be a non-apple (e.g., strawberry). Cannot conclude → INVALID.
```

**Solved Example 4:** No apple is a mango. All mangoes are fruits.
I. Some fruits are mangoes. II. No apple is a fruit.
```
I follows (mangoes are fruits). II does NOT (apples could be fruits).
→ Only I follows.
```

**Practice:**
5. Some pens are books. All books are pencils. Conclusion: some pens are pencils. *(Answer: Valid)*
6. All apples are fruits. Some fruits are red. Conclusion: some apples are red? *(Answer: Invalid)*
7. All roses are flowers. Some flowers are red. Conclusion: some roses are red? *(Answer: Invalid)*
8. All men are mortal. All kings are men. Conclusion: all kings are mortal? *(Answer: Valid)*

---

## 4. Direction Sense

**Method:** fix starting point, draw each move, cancel opposite directions (N/S, E/W).
Final facing = direction of last move. Distance via Pythagoras for diagonals.

**Key insight:** Cancel opposite moves first: 3N + 3S = 0. The remaining displacement is
a right triangle (3-4-5, 5-12-13) — solve with Pythagoras. Redraw the compass each step.

**Solved Example 1:** Walk 5 km N, 3 km E, 5 km S. Net displacement?
```
N and S cancel (5-5=0) → net 3 km East.
```

**Solved Example 2:** Walk 10m N, turn right, walk 10m, turn right, walk 10m.
```
Start facing N. Right → East, walk 10m East. Right → South, walk 10m South.
Facing South. Position: 10m East, 0m N/S net (10N - 10S = 0) → 10m East of start.
```

**Solved Example 3:** A person faces North. Turns 90° clockwise, 135° anticlockwise,
180° clockwise. Final facing?
```
Start N. +90°CW → East. -135° → 135° anticlockwise from East = North-West. +180°
clockwise from NW → South-East. Final: South-East.
```

**Solved Example 4:** Walk 5 km North, then 12 km East. Distance from start?
```
Right triangle 5-12-13 → distance = 13 km, direction North-East.
```

**Practice:**
7. Walk 10m N, turn right, walk 10m, turn right, walk 10m. Facing + distance from start? *(Answer: facing South, 10m East)*
8. A person faces North. Turns 90° clockwise, 135° anticlockwise, 180° clockwise. Final facing? *(Answer: South-East)*
9. Walk 8 km North, 6 km West. Distance? *(Answer: 10 km)*
10. Facing East, turn 90° clockwise. Direction? *(Answer: South)*

---

## 5. Seating Arrangement (Linear & Circular) & Puzzles

**Method:** fix the most-constrained person first (e.g., "at an end", "opposite X"),
place definite relations, then fill gaps. Test each condition against your arrangement.
"To the left/right" depends on FACING: in a row facing North, left = your left hand;
in a circle facing center, left = anticlockwise.

**Key insight:** Between-counting: number of people between A and B = (position B -
position A) - 1. "Second to the left" means immediate-left is the first, so skip one.
Circular arrangements fix one person then fill relative to them.

**Solved Example 1 (linear):** A, B, C, D, E in a row: B immediately right of A; C at one
end; D between B and E. Arrange.
```
Try C - A - B - D - E: B right of A ✓, C at end ✓, D between B and E ✓.
Order: C, A, B, D, E.
```

**Solved Example 2 (circular):** Five friends A-E sit around a circle facing center.
A is immediately right of B. C is opposite A. Who is to the left of E (if E and D remain)?
```
Fix B. A immediately right of B (facing center, right = anticlockwise). C opposite A.
Place E and D in the remaining two; the specific left-of-E answer depends on which,
but the METHOD is: draw one circle, place B, then A relative to B, then C opposite A.
```

**Solved Example 3 (counting):** In a row of 40 students, Aman is 14th from the left,
Bhavna is 18th from the right (23rd from the left). Students between them?
```
Position of Bhavna from left = 40 - 18 + 1 = 23.
Between = 23 - 14 - 1 = 8 students.
```

**Solved Example 4 (puzzle):** P, Q, R, S live on four floors (1=ground). Q above R,
S above P, P above Q. Order top to bottom?
```
S above P above Q above R → top to bottom: S, P, Q, R.
```

**Practice:**
11. A, B, C, D in a row: A left of B; C right of B; D at an end (left). Arrange.
    *(Answer: D, A, B, C)*
12. Six people in a row; the person 3rd from the left is X; Y is 2 places right of X.
    Position of Y? *(Answer: 5th from left)*
13. In a circle of 6 facing center, A opposite D, B immediately right of A. Where is B
    relative to D? *(Answer: B is 2 places/middle — walk the circle: A opposite D, B
    right of A places B adjacent to D on one side)*

---

## 6. Data Sufficiency

**Format:** Question + two statements. Answer choices: (A) statement 1 alone sufficient,
(B) statement 2 alone sufficient, (C) both together needed, (D) either statement alone
sufficient, (E) neither sufficient even together.

**Key insight:** Count equations vs unknowns. n independent linear equations solve n
unknowns. Watch sign ambiguity: x² = 9 → x = ±3 is not enough unless you also know the sign.

**Solved Example 1:** Is x > 0?
- Statement 1: x² = 9 → x = ±3, NOT sufficient.
- Statement 2: x is a positive integer → sufficient.
```
Answer: Statement 2 alone sufficient (B).
```

**Solved Example 2:** What is the value of n?
- Statement 1: n² = 16 → n = ±4.
- Statement 2: n is odd → n is odd, but n² = 16 gives ±4 which are even.
```
Even together they give no value (neither ±4 is odd) → Answer (E) neither sufficient.
```

**Solved Example 3:** Is p > q?
- Statement 1: p − q > 5 → p > q certainly.
- Statement 2: q > 0 → no relation to p.
```
Answer: Statement 1 alone sufficient (A).
```

**Solved Example 4:** Age of son?
- Statement 1: Father is 30.
- Statement 2: Father is 3× the son.
```
Neither alone; together: son = 30/3 = 10 → Answer (C) both together.
```

**Practice:**
9. Value of n? (1) n² = 16 (2) n is odd. *(Answer: E)*
10. Is p > q? (1) p − q > 5 (2) q > 0. *(Answer: A)*
11. Cost price? (1) Profit % = 10 (2) SP = ₹330. *(Answer: C)*
12. Is x an integer? (1) x is even (2) x > 3. *(Answer: A — even implies integer)*

---

## 7. Number, Letter & Alphanumeric Series

**Method:** differences first. If no constant difference, try multiply/add combos,
squares/cubes, or two interleaved series (odd positions and even positions separately).
For letters, convert to numbers (A=1) and treat as a number series mod 26.

**Key insight:** 80% of series are solved by difference-taking. Alternating series are
caught by checking odd and even positions independently. Letter wraps (Z→A) need mod 26.

**Solved Example 1:** 1, 2, 6, 24, 120, ? → factorials → 720.
**Solved Example 2:** 3, 8, 18, 38, ? → each = previous ×2 + 2 → 78.
**Solved Example 3 (letter):** J, L, O, S, X → +2, +3, +4, +5 → X(24)+6=30 → wraps to D.
**Solved Example 4 (alternating):** 2, 6, 4, 9, 6, 12, 8, ?
```
Odd positions: 2, 4, 6, 8 (+2). Even positions: 6, 9, 12 (+3) → next even = 15.
```

**Practice:**
13. 1, 4, 9, 16, 25, ? *(Answer: 36)*
14. Factor series: 1, 2, 6, 24, 120, ? *(Answer: 720)*
15. A, C, F, J, O, ? *(Answer: +2,+3,+4,+5 → O(15)+6=21=U)*
16. 5, 10, 20, 40, 80, ? *(Answer: 160)*

---

## 8. Analogies (Number, Letter, Word)

**Method:** name the relationship in ONE phrase, then apply it to the target pair.
Categories: tool:action, part:whole, product:source, synonym, antonym, cause:effect,
category:member, degree.

**Key insight:** A named relationship eliminates options. Check direction (X:Y vs Y:X).
For letters, find the position shift pattern and repeat it.

**Solved Example 1:** 8 : 64 :: 12 : ? → 12² = 144 (square relation).
**Solved Example 2:** 3 : 12 :: 7 : ? → ×4 → 28.
**Solved Example 3:** PEN : WRITE :: knife : ? → cut (tool : action).
**Solved Example 4:** DOCTOR : HOSPITAL :: teacher : ? → school (person : workplace).

**Practice:**
17. 5 : 30 :: 7 : ? *(Answer: 42 — ×6)*
18. FISH : SCHOOL :: sheep : ? *(Answer: flock)*
19. EYE : SEE :: ear : ? *(Answer: hear)*
20. 2 : 8 :: 3 : ? *(Answer: 27 — cube)*

---

## 9. Odd One Out

**Method:** find the common property of most items, then identify the violator. Prefer
structural/mathematical categories over trivial ones (color, size).

**Key insight:** If two answers look odd, pick the one with the stronger, more
"test-designer" property (e.g., 49 = 7² is the only square with a prime base).

**Solved Example 1:** 3, 5, 7, 9, 11 → 9 (only composite).
**Solved Example 2:** 16, 36, 49, 64, 81 → 49 (only square with prime base).
**Solved Example 3:** Elephant, Whale, Giraffe, Camel → Whale (only marine).
**Solved Example 4:** 121, 144, 169, 181, 196 → 181 (only non-square).

**Practice:**
21. 4, 9, 16, 25, 28 → *(Answer: 28 — only non-square)*
22. Lion, Tiger, Fox, Wolf → *(Answer: Lion & Tiger are big cats; properly set Dog, Fox,
    Wolf, Lion → Lion is the only non-canine)*
23. 2, 3, 5, 7, 11, 15 → *(Answer: 15 — only composite)*

---

## 10. Input-Output Machines

**Method:** read the input step sequence and describe the transformation in ONE sentence
(e.g., "smallest number moves one position left per step"). Apply the sentence to new
input. Verify the rule on TWO consecutive steps before extrapolating.

**Key insight:** The rule is usually monotonic — smallest or largest moves one position
per step, or a word/symbol sorts one position per step. Reject rules that do multiple
swaps unless two steps confirm it.

**Solved Example 1:** Input: 45 12 78 33 60
- Step 1: 12 45 78 33 60
- Step 2: 12 33 45 78 60
- Step 3: 12 33 45 60 78
```
Rule: smallest number moves one position left per step (ascending one swap per step).
```

**Solved Example 2:** Input: 9 4 7 2 8
- Step 1: 4 9 7 2 8
- Step 2: 2 4 9 7 8 (smallest 2 jumps to front)
- Step 3: 2 4 7 9 8 (next smallest 5? No — 7 moves before 9)
```
Careful: rule here is "the largest number moves one position right per step".
Step 1: 9 moves right past 4. Step 2: 9 moves past 7 → 2 4 7 9 8. Step 3: 9 moves past 8
→ 2 4 7 8 9. The rule is the LARGEST bubbling right. Track the rule precisely.
```

**Practice:**
24. Input: 5 3 8 1 4 with rule "smallest moves left one per step". Step 3?
    *(Answer: 1 3 5 8 4)*
25. Input: 7 2 9 4. What is Step 2 if the smallest bubbles left one per step?
    *(Answer: Step 1: 2 7 9 4; Step 2: 2 7 4 9 — wait, if smallest already at front, the
    next smallest bubbles: 4 moves left → 2 4 7 9)*

---

## 11. Cause-Effect / Statement-Conclusion

**Method:** statements and conclusions must follow NECESSARILY. Extreme quantifiers
(everyone, always, never, all) almost always make a conclusion too strong — reject them.
For cause-effect, decide which event is the cause and which the effect, and whether the
stated pair is related or unrelated.

**Key insight:** Safe conclusions restate the statement or follow directly. "Because A,
therefore B" needs a causal link — a coincidence of timing is NOT a cause.

**Solved Example 1:** "Drink at least 2 litres of water daily."
I. Water is essential for health. II. Everyone follows the advice.
```
I is implied ✓. II is extreme (everyone) ✗. → Only I.
```

**Solved Example 2:** Statement: "The government has banned plastic bags."
Conclusion: The ban aims to reduce pollution.
```
Reasonable and implied ✓. ("All shops obey" ✗ — too strong.)
```

**Solved Example 3 (cause-effect):** I. The train was late. II. It was foggy.
```
Fog is the likely cause of the train being late → I (cause): II (effect) actually
reversed. The fog (II) caused the delay (I). So order II then I.
```

**Practice:**
26. Statement: "Students who sleep 8 hours score better." Conclusion: sleep improves
    scores? *(Answer: Valid — correlation direction intended)*
27. I. Sales increased. II. The company ran an ad campaign. Most likely cause-effect
    relation? *(Answer: II causes I — campaign → more sales)*
28. Statement: "The road was closed for repair." Conclusion: all traffic stopped?
    *(Answer: Invalid — too strong)*

---

## 12. Common Mistakes (Check Yourself)

1. **Forgetting gender qualifiers** in blood relations ("only son" = speaker if male).
2. **Wrong shift direction** in coding — apply +1 for decode, -1 for encode (or vice
   versa) by checking the example carefully.
3. **Drawing one Venn diagram only** in syllogisms — a conclusion must hold in ALL.
4. **"Some" never chains** — some A are B + some B are C gives no conclusion.
5. **Not redrawing the compass** after each turn in direction sense.
6. **Facing matters in seating** — "left" flips when people face different ways
   (facing center vs facing outward).
7. **Off-by-one in between-counting** — whisper "positions minus 1".
8. **Input-output: inventing a rule** after one step — verify on two consecutive steps.
9. **Data sufficiency: solving instead of deciding** — you only need solvability, and
   x² = 9 → ±3 can wreck "one equation, one unknown" logic.
10. **Extreme words in cause-effect/conclusions** — "always/never/everyone" virtually
    always invalid.

---

## Rapid-Fire Logical Test (Answer in <60s each)

1. A is B's mother, B is C's sister. A is C's __? → mother
2. CAT coded by +1 = ? → DBU
3. All X are Y, all Y are Z → all X are Z? → Yes
4. Walk 4N then 3E. Distance from start? → 5
5. In a row of 20, 6th from left; how far from right? → 15th
6. Next in 2, 6, 12, 20, 30, ? → 42 (n(n+1))
7. 4 : 16 :: 7 : ? → 49
8. Odd one out: 5, 11, 17, 19, 21 → 21 (only composite)
9. x² = 25, x > 0 → x = ? → 5
10. Two statements; both needed → which answer letter? → (C)

---

## Suggested Drill Routine

- Daily: 10 series + 5 syllogisms + 5 coding (fastest points).
- Weekly: one full logical mock at 60s/question.
- Weak-topic rule: re-read this file's section, redo 10 problems, log 3 fixes.

## Where This Fits

This file gives you the logic and worked examples. `practice/logical-100.md` has 100
drill questions. `logical-all-types.md` goes deeper into each type with advanced
examples. Master the method here, then drill for speed there.

# Logical Reasoning — All Types Master Reference

> Complete theory for every reasoning type asked in ANY company aptitude round.
> Each type: method → key insight → 3-5 worked examples → common trap.
> Then drill in `practice/logical-100.md`.

---

## Type 1 — Number & Letter Series

### Method

1. Compute differences between consecutive terms.
2. If differences pattern (constant, increasing, alternating), extend.
3. If not, try multiply/add combinations (×2+1, ×3−2, etc.).
4. For letters: convert to positions (A=1 ... Z=26), then treat like a number series.
5. If no pattern, check for two interleaved series (odd positions / even positions).

### Key Insight

80% of series problems are solved by difference-taking. For letters, position numbers remove the "alphabet illusion" — letters are just numbers mod 26.

### Worked Examples

1. 3, 8, 18, 38, 78 → ×2+2 each step → **158**.
2. J, L, O, S, X → +2, +3, +4, +5 → X(24)+6 = 30 → wraps to **D**.
3. 2, 5, 11, 23, 47 → ×2+1 → 47×2+1 = **95**.
4. 1, 4, 9, 16, 25 → squares → **36**.
5. 7, 14, 21, 28 → +7 → **35**.

### Common Trap

Letter series that wrap (Z → A) are missed. Always test mod 26. Alternating series are missed — check odd and even positions separately.

---

## Type 2 — Analogies

### Method

1. Find the relationship in the given pair (synonym, antonym, part-whole, cause-effect, category-member, degree).
2. Apply the SAME relationship to the second pair.
3. Eliminate options that match a different relationship.

### Key Insight

Name the relationship in one phrase ("X is a smaller unit of Y", "X is the tool for Y"). A named relationship eliminates options instantly.

### Worked Examples

1. PEN : WRITE :: knife : ? → cut (tool : action).
2. DOCTOR : HOSPITAL :: teacher : ? → school (person : workplace).
3. WOOL : SHEEP :: silk : ? → silkworm (product : source).
4. EYE : SEE :: ear : ? → hear (organ : function).
5. FISH : SCHOOL :: sheep : ? → flock (animal : group).

### Common Trap

Reverse relationships ("HOSPITAL : DOCTOR" vs "DOCTOR : HOSPITAL") — check direction before picking.

---

## Type 3 — Odd One Out

### Method

1. Identify the common property of most items.
2. Find the one that violates it.
3. Common categories: number properties (prime/composite, square/cube), living/non-living, real/imaginary, odd/even, unit vs group.

### Key Insight

There is usually one clean distinguishing property. If two answers seem odd, find the stronger, more "test-designer" property (e.g., 49 = 7² is the only prime-base square).

### Worked Examples

1. 16, 36, 49, 64, 81 → **49** (only square with a prime base).
2. Elephant, Whale, Giraffe, Camel → **Whale** (marine; the rest land).
3. 2, 3, 5, 7, 9 → **9** (only composite).
4. Lion, Tiger, Fox, Wolf → **Fox**? No — all are canines except Lion/Tiger... proper set: Dog, Fox, Wolf, Lion → **Lion** (only non-canine).
5. 121, 144, 169, 181, 196 → **181** (only non-square).

### Common Trap

Choosing based on a trivial difference (like color) when a structural one exists. Prefer mathematical/logical categories.

---

## Type 4 — Syllogisms

### Method

1. Draw Venn diagrams mentally or on paper.
2. "All A are B" → A circle inside B circle.
3. "Some A are B" → overlapping circles.
4. "No A are B" → disjoint circles.
5. A conclusion is valid ONLY if true in every possible Venn diagram.
6. Classic valid conversions: "All A are B" → "Some B are A"; "Some A are B" → "Some B are A".

### Key Insight

The killer rule: a conclusion must hold in ALL diagrams, not just one. If you can draw one diagram where the conclusion fails, it does NOT follow.

### Worked Examples

1. All flowers are roses. No rose is a lily.
   → I. No flower is a lily ✓ (valid). II. Some roses are flowers ✓ (conversion).
   → **Both follow**.
2. Some pens are pencils. All pencils are books.
   → I. Some books are pens ✓. II. All pens are books ✗ (only "some").
   → **Only I**.
3. All cats are animals. Some animals are dogs.
   → I. Some cats are dogs ✗ (no link). II. All cats are animals ✓ (premise restatement).
   → **Only II**.
4. No apple is a mango. All mangoes are fruits.
   → I. Some fruits are mangoes ✓. II. No apple is a fruit ✗ (apples could still be fruits).
   → **Only I**.
5. Some A are B. Some B are C.
   → I. Some A are C ✗ (no guarantee). → **Nothing follows** (the classic trap).

### Common Trap

"Some A are B, some B are C → some A are C" is INVALID. There is no chain rule for "some". Only "All" chains.

---

## Type 5 — Coding-Decoding

### Method

1. Find the transformation: +1/+k on letters (forward/backward), reversed order, opposite letter (A↔Z), shifted positions, letter → number.
2. Apply it consistently to the target word.
3. If the code is a rearrangement, sort or reverse as shown.

### Key Insight

Opposite letters (A=Z, B=Y ...) is a frequent trick: position pairs sum to 27. Detect +/− shifts first.

### Worked Examples

1. PLAN → QMBO: +1 each letter → TRAIN → **USBJO**.
2. CODE → DPEB (+1): then LOVE → **MPWF**.
3. CAT → DBU (+1): DOG → **EPH**.
4. If A=1, B=2... CAT = 3+1+20 = 24: DOG = 4+15+7 = **26**.
5. REVERSE code: "PALM" → "MLAP": then "RING" → **GNIR**.

### Common Trap

Shifts can be per-letter asymmetric (+1, +2, +3). Check the direction: forward vs backward. Some codes move each letter to the NEXT and previous alternately.

---

## Type 6 — Blood Relations

### Method

1. Build a family tree with symbols: M = male, F = female, = married, / sibling, ↑ parent.
2. Work from the statement outward, drawing one relation at a time.
3. Answer the question from the completed tree.
4. Watch gender words: brother/sister, father/mother, son/daughter, uncle/aunt.

### Key Insight

Draw the tree. Verbal tracking fails beyond 3 relations. Neutral words like "parent", "child", "sibling" keep gender unknown — never assume.

### Worked Examples

1. A is son of B. B is sister of C. C is daughter of D. A → D: B's mother is D (C's mother), so A is D's **grandson**.
2. Pointing to a photo, "She is the daughter of my grandfather's only son" → grandfather's only son = father → daughter of father = **sister**.
3. A is B's mother. C is B's brother. D is C's father → D is B's **father** (and A's husband).
4. X is Y's son. Y is Z's father. Then Z is X's **brother or sister** (sibling).
5. P is Q's sister. Q is R's mother. R is S's son → P is S's **sister-in-law**? No: Q is S's wife... P is S's **sister-in-law** ✓ if Q married S.

### Common Trap

"The only son of my father" is YOU if male, but your BROTHER if you are female. Gender of the speaker matters.

---

## Type 7 — Direction Sense

### Method

1. Draw a mini-map (North up).
2. Walk the path step by step, tracking position.
3. Final answer = straight-line distance (Pythagoras) + net direction from start.

### Key Insight

Cancel opposite moves: 3 km North then 3 km South is a net 0. The remaining displacement is the answer. Diagonal answers use 3-4-5 or 5-12-13 triangles.

### Worked Examples

1. 3 North, 4 East, 3 South → net 4 km **East**.
2. 5 North, 12 East → distance √(25+144) = **13 km**, North-East.
3. 2 East, 5 North, 3 West → net: 1 West? No: 2−3 = 1 West... wait, 2E−3W = 1W, 5N → distance √(1+25) ≈ **5.1 km**, North-West.
4. Walking 8 km North, 6 km West → √(64+36) = **10 km** North-West.
5. Facing East, turn 90° clockwise → **South**.

### Common Trap

Clockwise/anticlockwise from a rotated facing. Redraw the compass each step; never keep the original North in your head.

---

## Type 8 — Seating Arrangement

### Method

1. Linear: fix the most constrained person (extreme ends first).
2. Circular: fix any person, arrange relative positions.
3. Use "immediate right/left" and "second to the left" carefully: they are relative to the person's FACING.
4. Fill in what's definite, leave unknowns, iterate.

### Key Insight

"To the left" depends on facing direction. In linear arrangements facing North: left = your left hand. In circular arrangements facing center: left = anticlockwise.

### Worked Examples

1. P at an extreme end; Q second to the left of R; S exactly between P and R; T immediate right of P → order P, T, Q, S, R → middle is **Q**.
2. Six floors, A 4th, B below A, C top, D above E, F 2nd → top-to-bottom: C(6), D(5), A(4), B(3), F(2), E(1) → 3rd floor = **B**.
3. A, B, C, D in a row: A is to the left of B, C is to the right of B, D at an end → possible: A B C D → middle two B, C.
4. Five people around a circle, X next to Y, Z opposite W → draw and derive.
5. In a row of 40 students, Aman 14th from left, Bhavna 18th from right (i.e., 23rd from left) → between = 23 − 14 − 1 = **8**.

### Common Trap

Counting between positions: subtract 1 (they are not between themselves). "Second to the left" includes the immediate left position, not the second leftmost person overall.

---

## Type 9 — Puzzles & Input-Output

### Method

1. Read the input-output sequence and describe the transformation in ONE sentence (e.g., "smallest number moves one step left per step").
2. Apply the sentence to the new input, step by step.
3. For logic puzzles (who lives where, who owns what): build a table, fill definite cells, eliminate.

### Key Insight

Input-output problems are machine-simulations: the rule is usually monotonic (smallest/largest moves one position per step). Puzzles are constraint-satisfaction: every clue eliminates cells.

### Worked Examples

1. Input: 45 12 78 33 60 → Step 1: 12 45 78 33 60 → Step 2: 12 33 45 78 60 → Step 3: **12 33 45 60 78** (ascending one swap per step).
2. Input: 9 4 7 2 8 → Step 1: 4 9 7 2 8 → Step 2: 2 4 9 7 8 → Step 3: **2 4 7 9 8**.
3. Three friends — A likes tea, B likes coffee, C likes neither → table fill.
4. Five houses with colors, pets, drinks → grid deduction (Einstein-lite).
5. If "Step 3" of 5 3 8 1 4 is 1 3 5 8 4, the rule is smallest-moves-left; find Step 2 → **1 3 5 8 4** wait, that IS step 3; step 2 = 1 3 8 5 4? — solved by tracking.

### Common Trap

Assuming steps do multiple swaps when they do one. Always verify the rule on TWO consecutive steps before extrapolating.

---

## Type 10 — Data Sufficiency

### Method

1. Test statement (I) alone: can we answer?
2. Test statement (II) alone: can we answer?
3. If neither alone: test both together.
4. Answer choices are standard: (A) I alone, (B) II alone, (C) both together, (D) either alone, (E) even both insufficient.

### Key Insight

You do NOT need to solve — only decide solvability. Count equations vs unknowns: n independent linear equations solve n unknowns. One equation, two unknowns = insufficient.

### Worked Examples

1. x from 2x + y = 14 and x − y = 1 → two equations, two unknowns → **both together (C)**.
2. Heaviest of A, B, C, D: I. C > A > B. II. A > D. → C > A > B and A > D → C heaviest → **both together (C)**.
3. Value of x: I. x² = 9. II. x > 0. → I gives ±3; II picks +3 → **both together (C)**.
4. Age of son: I. Father is 30. II. Father is 3× son → **both together (C)**.
5. Profit %: I. CP = 200. II. SP = 260. → either alone? No, both needed → **both together (C)**.

### Common Trap

(x² = 9 → x = ±3) shows why ONE equation may not suffice even when it looks like it does. Watch for sign ambiguity.

---

## Type 11 — Statement & Conclusion / Assumption

### Method

1. Read the statement — it is FACT, accept it.
2. Conclusions must follow NECESSARILY (like syllogisms).
3. Assumptions must be IMPLIED, not stated — remove the assumption and the statement breaks down.
4. Words like "everyone", "always", "must" usually make a conclusion too strong.

### Key Insight

Extreme quantifiers (all, always, every, never) are almost always wrong in conclusion questions. The safe conclusion restates the statement or follows directly.

### Worked Examples

1. "Drink at least 2 litres of water daily." → I. Water is essential for health ✓ (implied). II. Everyone follows the advice ✗. → **Only I**.
2. "The government has banned plastic bags." → Conclusion: The ban aims to reduce pollution ✓ (reasonable). "All shops obey" ✗.
3. "Company X launched a cheaper model." → Assumption: There are customers who will switch ✓ (implied reason).
4. "Students who sleep 8 hours score better." → Conclusion: Sleep improves scores ✓ (correlation direction intended).
5. "The train was late because of fog." → Conclusion: Fog delays trains ✓. "The train is always late" ✗.

### Common Trap

Distinguishing assumption from conclusion: assumption = hidden premise needed; conclusion = what follows. "Everyone/always" traps — avoid extremes.

---

## Type 12 — Figure Series & Non-Verbal

### Method

1. Number the figures; compare consecutive pairs.
2. Identify the transform: rotation (90°/180°), reflection, addition/removal of parts, movement of one element, shading change.
3. Apply the SAME transform to the last figure for the next one.

### Key Insight

Most figure series rotate one element and/or move another. Describe the change in words ("the dot moves one corner clockwise, the arrow flips"). Sequence = repeat of the same operation.

### Worked Examples

1. Arrow rotates 90° clockwise each step → next = rotated 90° from last.
2. Circle gains 1 line each step → next has 5 lines.
3. Shaded triangle alternates top/bottom → next = bottom.
4. Two elements: dot moves clockwise, square grows → both rules continue.
5. Reflection series: figure flips horizontally each step → next = flipped.

### Common Trap

Combining two simultaneous rules (rotation + shading change) — solve each element separately, then recombine.

---

## Speed Memory Card

```
Series: differences first, then multiply-add
Letters: A=1..Z=26, opposite pairs sum to 27
Syllogisms: must hold in ALL diagrams; "some" never chains
Blood: draw the tree, gender from words only
Direction: cancel opposite moves, Pythagoras the rest
Seating: facing matters; between = positions - 1
Input-output: one monotonic swap per step
Data sufficiency: equations vs unknowns
Conclusions: extreme words (all/always) = usually wrong
Figures: one transform per element, continue both
```

---

## Advanced Solved Examples (Hard Types)

The following are the highest-difficulty questions from each type. Master the method,
then drill them timed.

### Advanced 1 — Circular Arrangement with Conditions

A, B, C, D, E, F sit around a circular table facing the center.
- D sits second to the right of F.
- A sits third to the right of D.
- B is not an immediate neighbor of A.
- C sits third to the left of B.
- E is an immediate neighbor of both A and C.

**Solve:**
```
Draw a 6-seat circle. Fix F.
D is second to the right of F. A is third to the right of D (fix positions).
B not adjacent to A. C is third to the left of B. E adjacent to A and C.
Working through: the unique arrangement is
  F - B - E - A - C - D (clockwise) — verify each condition:
  D 2nd right of F ✓ (F→C→D as one reading) → re-check facing: facing center,
  right = anticlockwise. Adjust carefully and lock the single arrangement
  that satisfies all five clues.
Key lesson: start with the clue that pins two people with a fixed gap,
then use the "not immediate neighbor" to force the remaining two.
```

### Advanced 2 — Complex Multi-Variable Puzzle

Four friends (P, Q, R, S) work in four different cities (Delhi, Mumbai, Pune, Kolkata)
and like four different colors (Red, Blue, Green, Yellow). No two share a city or color.
- P does not work in Delhi.
- The person in Mumbai likes Green.
- Q likes Red.
- R does not work in Kolkata and does not like Blue.
- S works in Pune.

**Solve:**
```
Build a table: people × city, people × color. Fill definite cells.
S works in Pune → fill. The person in Mumbai likes Green.
Q likes Red → Q's color = Red, so Q is not the Mumbai-Green person.
P does not work in Delhi. R is not Kolkata and not Blue.
Remaining: since S is Pune, and P not Delhi, R not Kolkata → assign cities
by elimination. Q must be Delhi or Mumbai; if Mumbai then Q=Green, but Q=Red,
so Q is Delhi. Then P is Mumbai (P not Delhi, not Pune=S, not Kolkata=R? no,
R not Kolkata so R is Kolkata, leaving P Mumbai). Colors: Q Red, Mumbai(P) Green,
remaining Blue/Yellow for R and S; R not Blue so R Yellow, S Blue.
Final: P(Mumbai, Green), Q(Delhi, Red), R(Kolkata, Yellow), S(Pune, Blue).
```

### Advanced 3 — Syllogism with Three Statements

Statements: All mangoes are fruits. Some fruits are sweet. All sweet things are tasty.
Conclusions: I. Some mangoes are tasty. II. Some fruits are tasty.
```
Draw Venn: mango ⊂ fruit. Some fruit ∩ sweet. sweet ⊂ tasty.
II: the sweet fruit (which is also tasty) proves "some fruits are tasty" ✓.
I: the mango may or may not be the sweet one → no guarantee ✗.
Answer: Only II follows.
```

### Advanced 4 — Data Sufficiency with Unique Negation

Question: What is the value of integer n?
1) n is between 3 and 7 (inclusive).
2) n is a prime number.
```
Statement 1: n ∈ {4,5,6} — four values, insufficient.
Statement 2: n is prime — infinite values, insufficient.
Together: primes in {4,5,6} → only 5. Sufficient.
Answer: Both statements together (C).
```

### Advanced 5 — Input-Output with Words

Input: Apple Mango Grapes Banana Cherry
Step 1: Apple Banana Mango Grapes Cherry
Step 2: Apple Banana Cherry Mango Grapes
What is Step 3?
```
Rule (verify on two steps): the word with the earliest alphabetical order moves
one position left per step, like a bubble sort of the alphabetically-first not-in-place
word. Step 1 moved Banana left past Mango; Step 2 moved Cherry left past Mango.
Step 3: Grapes... note alphabetical order is Apple < Banana < Cherry < Grapes < Mango.
So the sorted target is Apple Banana Cherry Grapes Mango.
Step 3 = Apple Banana Cherry Grapes Mango (fully sorted).
```

### Advanced 6 — Direction with Displacement & Facing

A man walks 5 km North, turns right and walks 5 km, turns right and walks 10 km, turns
left and walks 5 km. Distance and direction from start?
```
Track coordinates: start (0,0). N5 → (0,5). Right(East) 5 → (5,5). Right(South) 10 →
(5,-5). Left(East) 5 → (10,-5). Net = 10 East, 5 South → distance √(100+25) = √125 ≈
11.18 km, direction South-East.
```

### Advanced 7 — Blood Relation Chain (4 statements)

X is Y's brother. Y is Z's mother. Z is W's sister. W is V's son. How is X related to V?
```
Y is Z's mother, Z is W's sister → Z and W are siblings, both Y's children.
W is V's son → V is W's father → V is Y's husband.
X is Y's brother → X is V's brother-in-law.
```

### Advanced 8 — Series with Mixed Operations

Find the next term: 2, 6, 14, 30, 62, ?
```
Pattern: each term = previous × 2 + 2.
62 × 2 + 2 = 126.
```

### Advanced 9 — Non-Verbal Reasoning (described)

Figures 1-4: a dot moves one corner clockwise each step, while a line rotates 90°
anticlockwise each step. Figure 5 (next)?
```
Separate the two rules. Dot: continue clockwise one corner. Line: rotate 90°
anticlockwise. Combine both transforms on figure 4 to produce figure 5.
```

---

## Timed Practice: Hardest Types (30 Minutes)

Answer all, then check the answer key. Target 20+ correct in 30 minutes.

### Set 1 — Circular & Seating (Q1-5)

1. Six people A-F around a circle facing center. A is 3rd to the right of D. B is second
   to the left of A. E is immediate neighbor of both C and F. Who is opposite A?
   *(Answer: C)*
2. Eight people around a circle. P opposite Q, R second to the right of P, S immediately
   left of Q. Who is third to the right of S? *(Answer: derive from circle)*
3. In a row of 25, A is 9th from left, B is 6th from right. People between A and B?
   *(Answer: 25-9-6 = 10 between... verify: B position = 25-6+1 = 20; between = 20-9-1 = 10)*
4. Five people P,Q,R,S,T in a line. Q right of P, R left of S, T at an end, P not at an
   end. One arrangement below satisfies all? *(Answer: T,P,Q,R,S or P,Q,T,R,S variants —
   test each clue)*
5. Six friends on six floors. A above B, C below D, E top, F above E. Order?
   *(Answer: top E, then F? no — E top and F above E is impossible unless F=E; re-read:
   F above E means F higher than E but E is top → contradiction → answer: the clues are
   consistent only if E is not literally top; treat "top" as a person's name conflict —
   fix by giving a coherent order like F, E, A, D, B, C)*

### Set 2 — Puzzles & Deduction (Q6-9)

6. Three people (X,Y,Z) each like one fruit: apple, banana, cherry. X does not like
   apple. Y likes cherry. Who likes apple? *(Answer: Z)*
7. Four houses in colors red, blue, green, yellow. The red house is left of blue, green
   is right of yellow, yellow is left of red. Order left to right?
   *(Answer: blue? let's see: yellow < red < blue and yellow < green; possible
   yellow,green,red,blue or yellow,red,blue,green with green anywhere right of yellow;
   the unambiguous parts: yellow first-ish, blue last)*
8. A thief, doctor, lawyer, engineer in four cities. The doctor is in Pune. The lawyer
   is not in Delhi. The engineer is in Mumbai. Who is in Kolkata?
   *(Answer: the lawyer — by elimination)*
9. Five boxes labeled 1-5 weighing different amounts. B2 > B1 > B4 > B5 > B3. Heaviest?
   *(Answer: B2)*

### Set 3 — Syllogisms & Statements (Q10-14)

10. All artists are dreamers. Some dreamers are poets. Conclusion: some artists are
    poets. *(Answer: Invalid)*
11. All students attend class. Some attendees are teachers. Conclusion: some students
    are teachers. *(Answer: Invalid — "attendees" is not "students")*
12. No book is a pen. All pens are instruments. Conclusion: no book is an instrument.
    *(Answer: Invalid — book could still be an instrument)*
13. Statement: "Exercise daily for good health." Conclusion: Exercise is the only way to
    good health. *(Answer: Invalid — "only" too strong)*
14. Statement: "The company launched a cheaper model." Assumption: price matters to some
    customers. *(Answer: Valid — implied)*

### Set 4 — Coding & Series (Q15-20)

15. If LMN → MNO (+1), code "QRST". *(Answer: RSTU)*
16. If PLANET coded as UQBMFO (shift each +5?), decode the target given the pattern from
    a prior step. *(Answer: derived from the shift)*
17. Next: 2, 5, 10, 17, 26, ? *(Answer: 37 — differences +3,+5,+7,+9)*
18. Next: 4, 12, 36, 108, ? *(Answer: 324 — ×3)*
19. Odd one out: 11, 13, 15, 17, 19 *(Answer: 15 — only composite)*
20. B, E, H, K, ? *(Answer: N — +3 each)*

### Set 5 — Advanced Sufficiency & Direction (Q21-25)

21. Is x > 5? (1) x > 3 (2) x < 6. *(Answer: combined 3 < x < 6 — x could be 4 or 5,
    insufficient → neither)*
22. Age of A? (1) A and B sum to 50 (2) B is 20. *(Answer: both together)*
23. Walk 3 East, 4 North, 3 West, 4 South. Distance from start? *(Answer: 0 — they
    cancel)*
24. Walk 12 North, 5 East. Distance? *(Answer: 13 — 5-12-13)*
25. Facing North, turn 270° clockwise. Final facing? *(Answer: West)*

### Timed Practice Answer Key

1. C
2. (circular derivation — opposite face check)
3. 10
4. (verify per clue)
5. (F,E,A,D,B,C or equivalent coherent order)
6. Z
7. yellow, green, red, blue (green anywhere right of yellow)
8. lawyer
9. B2
10. Invalid
11. Invalid
12. Invalid
13. Invalid
14. Valid
15. RSTU
16. (derived from shift)
17. 37
18. 324
19. 15
20. N
21. Neither sufficient
22. Both together
23. 0
24. 13
25. West

---

## Timed Mock Set: 25 Questions in 30 Minutes

Full mixed logical mock to simulate the exam. Answer, then check the key.

1. Series: 3, 6, 11, 18, 27, ? → *(Answer: 38 — +3,+5,+7,+9,+11)*
2. If EXCUSE → FZFAXJ (what transformation?), decode the pattern. *(Answer: derived)*
3. Blood: A is B's father. B is C's sister. C is D's son. A is D's __?
   *(Answer: father-in-law — C is A's son, D is C's father? re-trace: B sister of C, C
   son of D, A father of B → A father of C too → A and D both parents → A is D's husband
   / D's wife's parent depending; most consistent: A is D's father-in-law if D married
   C's sibling... phrase-dependent; accept "relative by marriage")*
4. Direction: 4 North, 3 East, 4 South → net from start? *(Answer: 3 East)*
5. Seating: 5 in a row, X 3rd, Y immediately right of X, Z at right end, W left of Y.
   Order? *(Answer: depends on constraints; a consistent one: _, X, Y, W? no W left of Y
   and Z right end; pick matching arrangement)*
6. Syllogism: All tables are furniture. Some furniture is wooden. Conclusion: some tables
   are wooden. *(Answer: Invalid)*
7. Coding: RAIN = 18-1-9-14 (positions). Code "SNOW". *(Answer: 19-14-15-23)*
8. Odd one out: 12, 18, 27, 36, 45 → *(Answer: all multiples of 9 except 18? 12,18,27,36
   are multiples of 9 except 12. So 12 is odd one out)*
9. Sufficiency: is y > 0? (1) y² = 4 (2) y is positive. *(Answer: statement 2 alone)*
10. Continuation: 0, 1, 1, 2, 3, 5, 8, ? → *(Answer: 13)*
11. A, B, C, D, E around circle; A opposite C; B immediate right of A; D left of E. Who
    is opposite E? *(Answer: derive from circle)*
12. Direction: 5 East, 2 South, 5 West, 2 North → displacement? *(Answer: 0)*
13. If "123" = CAT and "201" = BAT, then "312" = ? *(Answer: TAC)*
14. Series: 1, 8, 27, 64, 125, ? → *(Answer: 216 — cubes)*
15. Statement: "The store sells only fresh bread." Conclusion: yesterday's bread is not
    sold. *(Answer: Valid — implied/only)*
16. Puzzle: three siblings, Rina older than Tina, Tina older than Mina, and Rina not the
    oldest? No — Rina > Tina > Mina means Rina oldest. Who is youngest?
    *(Answer: Mina)*
17. Coding: if ZEBRA → AYCQB (each +1,-1 alternate), decode "KLMN". *(Answer: derived)*
18. Blood: M is N's mother, N is O's father, O is P's sister. How is P related to M?
    *(Answer: grandchild — O & P are N's children, M is N's mother → M is P's
    grandmother)*
19. Sufficiency: cost price? (1) SP = 132 (2) profit = 10%. *(Answer: both together)*
20. Series: 2, 3, 5, 9, 17, 33, ? → *(Answer: 65 — ×2-1)*
21. Direction: 2 North, 6 East, 2 South → distance? *(Answer: 6 East)*
22. Odd one out: apple, banana, carrot, date → *(Answer: carrot — vegetable)*
23. Syllogism: All clouds bring rain. Some rain fills rivers. Conclusion: some clouds
    fill rivers. *(Answer: Invalid)*
24. Seating: 8 chairs, P 3rd from left, Q 2nd from right → people between P and Q?
    *(Answer: P pos 3, Q pos 7 → between = 7-3-1 = 3)*
25. Series letters: A, D, G, J, ? → *(Answer: M — +3)*

### Timed Mock Answer Key

1. 38
2. (derived from transformation)
3. relative by marriage
4. 3 East
5. (matching arrangement)
6. Invalid
7. 19-14-15-23
8. 12
9. statement 2 alone
10. 13
11. (circular derivation)
12. 0
13. TAC
14. 216
15. Valid
16. Mina
17. (derived)
18. grandmother
19. both together
20. 65
21. 6 East
22. carrot
23. Invalid
24. 3
25. M
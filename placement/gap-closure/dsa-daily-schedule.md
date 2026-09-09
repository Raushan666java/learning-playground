# DSA 6-Week Daily Schedule

> Built on the 246-problem bank in `../03-dsa/practice/problem-bank.md` (18 patterns).
> This schedule turns the bank into repetition with timed, tracked solves.
> Target after 6 weeks: 200+ problems solved with written complexity analysis and
> 8 timed mock rounds. Tied to the 300-problem target list.

---

## Protocol for Every Problem (45 min max)

1. **0-25 min: solo solve.** No hints, no solution. Write brute force first, then optimize.
2. **25-45 min: study the best solution.** Compare YOUR approach.
3. **Log it** in `solved-log.csv`: problem, pattern, time, complexity, 1-line lesson.
4. **Mark difficulty:** solved cold / solved with nudge / could NOT solve (repeat within 72h).
5. **Weekly repeat:** every Sunday re-solve 5 "could NOT solve" problems from the week.
6. **Time/space complexity on EVERY submission** — interviewers ask this always.

### Practice Session Structure (Per-Day Detail)

Every day has TWO blocks: a **practice block** (new problems, the main content) and a
**review block** (re-solving from your weak list — this is what actually makes problems stick).

**Practice block (new problems, ~40 min):**
- 5 min: recite the pattern template(s) for today's topic out loud from memory
- 25 min: solve the FIRST problem cold (brute force, then optimize)
- 10 min: study the best solution, note the gap between your approach and the optimal one

**Review block (re-solves from weak list, ~30 min):**
- Re-solve 1-2 problems from the "could NOT solve" or "solved with nudge" list
- Aim for it to be within 72 hours of the original attempt (spaced repetition)
- If you solve it cold now, mark it as "retired" in the log. If still struggling, schedule a 3rd attempt.
- Every 3rd new topic, do a full review day instead of new problems

**Verbal walkthrough (10 min/day):**
- Pick one solved problem, explain it OUT LOUD as if to an interviewer (approach, complexity, edge cases)
- Record once a week and rewatch for filler words and hesitation

---

## Week 1 — Foundations (Days 1-7) | Target: 39 problems

### Day 1 — Arrays + Two Pointers (6 problems)
- Two Sum (hash map), Max Subarray (Kadane's), Rotate Array (in-place)
- Valid Palindrome (two pointers), Valid Anagram (count map), Container With Most Water (two pointers)
- Templates: prefix-sum, Kadane's, two-pointer swap/in-place
- Evening log: 6 rows. Target: 5/6 solved under 20 min each.

### Day 2 — Sliding Window + Hash Maps (6 problems)
- Max Average Subarray (fixed window), Min Size Subarray Sum (variable window)
- Longest Substring No Repeat (hash map + window), Group Anagrams (sort key)
- Subarray Sum Equals K (prefix sum + map), Top K Frequent Elements (heap)
- Templates: fixed window (right++ / left++ when size reached), variable window (shrink while invalid)
- Evening log: 6 rows.

### Day 3 — Stacks, Queues, Monotonic Stack (5 problems) + Mock Round 1
- Valid Parentheses, Min Stack, Daily Temperatures, Next Greater Element, Decode String
- Template: monotonic stack (push while maintaining order; pop when violated)
- **Mock round 1 (35 min):** 2 mediums + 1 easy, timer, recorded.

### Day 4 — Linked Lists (6 problems)
- Reverse Linked List, Merge Two Sorted Lists, Middle of LL, Linked List Cycle
- Remove Nth Node, Intersection of Two Linked Lists
- Templates: fast/slow pointers, dummy head, prev/curr/next reversal
- Evening log: 6 rows.

### Day 5 — Binary Trees (6 problems)
- Invert Tree, Max Depth, Level Order, Diameter, Validate BST, Lowest Common Ancestor
- Templates: recursive DFS (pass state down, return state up), BFS queue, inorder property
- Evening log: 6 rows.

### Day 6 — Heaps + Tries (5 problems)
- Kth Largest Element, K Closest Points, Top K Frequent, Implement Trie, Word Search II
- Templates: heapq (Python), heapify vs push-pop, trie node with children + isEnd
- Evening log: 5 rows.

### Day 7 — Graphs I (5 problems) + Mock Round 2
- Number of Islands, Clone Graph, Course Schedule (topo sort), Connected Components, Rotting Oranges
- Templates: BFS/DFS adjacency, Kahn's indegree topo sort, grid BFS (4-dir)
- **Mock round 2 (45 min):** 1 graph + 1 medium, timer, recorded.
- **Sunday repeat:** redo 5 "could NOT solve" from the week.

**Week 1 total: 39 problems.**

---

## Week 2 — The Heavy Hitters (Days 8-14) | Target: 37 problems

### Day 8 — DP 1D (6 problems)
- Climbing Stairs, House Robber, Coin Change, Longest Increasing Subsequence, Word Break, Decode Ways
- Templates: state definition, recurrence, base case, order of evaluation, tabulation vs memoization
- Evening log: 6 rows.

### Day 9 — DP 2D (5 problems)
- Longest Common Subsequence, Edit Distance, Unique Paths, 0/1 Knapsack, Longest Palindromic Subsequence
- Templates: 2D table, first-row/col initialization, dependency direction
- Evening log: 5 rows.

### Day 10 — Backtracking (5 problems)
- Subsets, Permutations, Combination Sum, N-Queens, Word Search
- Template: choose, recurse, un-choose; prune with feasibility checks
- Evening log: 5 rows.

### Day 11 — Graphs II + Intervals (6 problems) + Mock Round 3
- Dijkstra (Network Delay Time), Pacific Atlantic, Merge Intervals, Insert Interval
- Non-Overlapping Intervals, Meeting Rooms II
- Templates: Dijkstra priority queue, interval sort-by-start, greedy overlap
- **Mock round 3 (45 min):** 1 graph + 1 interval, timer, recorded.

### Day 12 — Matrix + Bit Manipulation (5 problems)
- Spiral Matrix, Rotate Image, Set Matrix Zeroes, Number of 1 Bits, Missing Number
- Templates: layer-by-layer spiral, transpose+reverse, XOR tricks, bit counting
- Evening log: 5 rows.

### Day 13 — Blitz: 10 Weakest Problems
- From "could NOT solve" list, pick the 10 hardest, re-solve with 3-pass method.
- Evening log: 10 rows. Update solved-log with second-attempt times.

### Day 14 — Mock Round 4 (full 60 min LeetCode-style)
- 1 easy + 2 medium + 1 hard (from top-100 lists), strict timer, code in editor
- Verbal walkthrough out loud, then rate with rubric in `mock-interview-scripts.md`.

**Week 2 total: 37 problems (+ 10 repeats). Grand total: ~86 fresh + repeats = 100+ rows.**

---

## Week 3 — Advanced Patterns (Days 15-21) | Target: 35 problems

### Day 15 — Trie + Union Find (5 problems)
- Word Search II, Implement Trie, Longest Word in Dictionary
- Number of Provinces (Union Find), Accounts Merge
- Templates: trie with DFS for word search, Union Find with path compression + union by rank

### Day 16 — Monotonic Stack II + Priority Queue (5 problems)
- Largest Rectangle in Histogram, Trapping Rain Water
- Find Median from Data Stream, Merge K Sorted Lists, Task Scheduler
- Templates: monotonic decreasing stack, two-heap median, greedy with counts

### Day 17 — BFS/DFS Variations (5 problems)
- Word Ladder, Alien Dictionary, Graph Valid Tree, Number of Provinces
- Clone Graph with collections
- Templates: bidirectional BFS, topological sort for ordering, cycle detection

### Day 18 — DP on Strings + Trees (6 problems)
- Minimum Edit Distance, Distinct Subsequences, Burst Balloons
- Binary Tree Maximum Path Sum, Serialize/Deserialize Binary Tree, House Robber III
- Templates: tree DP (return value + global max), interval DP

### Day 19 — Binary Search Variations (5 problems)
- Search in Rotated Sorted Array, Find Minimum in Rotated Sorted Array
- Median of Two Sorted Arrays, Koko Eating Bananas, Search a 2D Matrix II
- Templates: binary search on answer space, search with predicate function

### Day 20 — Greedy + Intervals (5 problems)
- Jump Game, Jump Game II, Partition Labels, Hand of Straights
- Minimum Number of Arrows to Burst Balloons
- Templates: greedy choice + proof, interval sorting + sweep

### Day 21 — Mock Round 5 (90 min full loop) + Review
- 20 min behavioral (STAR), 30 min DSA (1 hard-ish + 1 medium), 20 min ML derivation
- Sunday repeat: redo 5 hardest from week 3.

**Week 3 total: 35 problems. Grand total: ~135.**

---

## Week 4 — Hard Problem Week (Days 22-28) | Target: 30 problems

### Day 22 — Hard DP (5 problems)
- Regular Expression Matching, Wildcard Matching, Maximal Rectangle
- Longest Valid Parentheses, stone game variants

### Day 23 — Hard Graph + Trie (5 problems)
- Word Ladder II, Minimum Cost to Make at Least One Valid Path in a Grid
- Palindrome Pairs, Word Break II, Stream of Characters

### Day 24 — Hard Array + String (5 problems)
- Minimum Window Substring, Sliding Window Maximum, First Missing Positive
- count of Smaller Numbers After Self, Reverse Pairs

### Day 25 — Hard Trees + Linked Lists (5 problems)
- Binary Tree Maximum Path Sum, Serialize/Deserialize Binary Tree
- Reverse Nodes in k-Group, LRU Cache, LFU Cache

### Day 26 — Hard Backtracking + DP (5 problems)
- N-Queens II, Sudoku Solver, Expression Add Operators
- Edit Distance with operations, Burst Balloons

### Day 27 — Blitz: 10 Hardest from Weeks 1-3
- Re-solve with focus on clean code and verbal explanation
- Record yourself solving 1 problem from memory

### Day 28 — Mock Round 6 (90 min full loop)
- 20 min behavioral, 45 min DSA (1 hard + 1 medium), 25 min system design lite

**Week 4 total: 30 problems (+ 10 repeats). Grand total: ~175.**

---

## Week 5 — Mock Interview Intensive (Days 29-35) | Target: 25 problems

### Day 29 — Mock Round 7: Company-Specific DSA (45 min)
- Pick target company, solve their top-5 tagged problems
- Service company: 2 easy + 1 medium, aptitude questions
- Product company: 1 medium + 1 hard, full verbal walkthrough

### Day 30 — Mock Round 8: Full Loop (90 min)
- 20 min behavioral, 30 min DSA, 20 min ML, 20 min system design

### Day 31 — Weak Pattern Blitz (5 problems)
- Re-solve your bottom-5 patterns from the log
- Focus on the template, not the specific problem

### Day 32 — Speed Run: 5 Easy Problems in 30 Minutes
- Target: under 6 min each, code clean, state complexity
- Builds speed and confidence for the easy problem in every round

### Day 33 — Medium Speed Run: 3 Mediums in 45 Minutes
- Target: under 15 min each, no hints
- Record yourself, watch for hesitation and filler words

### Day 34 — Hard Problem Day: 2 Hards in 60 Minutes
- Even if you cannot solve, practice the approach for 30 min, then study solution
- Log what pattern you were missing

### Day 35 — Sunday Review + Mock Round 9
- Redo 10 "could NOT solve" from the month
- Mock round: 45 min DSA, strict timer

**Week 5 total: 25 problems (+ repeats). Grand total: ~200.**

---

## Week 6 — Final Polish (Days 36-42) | Target: 20 problems

### Day 36-37 — Top 20 Most-Asked Company Problems
- Solve 5 per day from the top-100 LeetCode list
- Focus on speed: under 15 min per medium

### Day 38-39 — Derivation + System Design Integration
- 3 derivations per day from the derivations workbook
- 1 system design drill (45 min timed)
- 1 ML question drill (15 min)

### Day 40 — Mock Round 10: Full Loop Under Pressure
- 90 min, strict timer, record everything
- Score with the rubric, identify final weak spots

### Day 41 — Targeted Fix
- Study only the specific weakness identified yesterday
- 5 problems from that exact pattern

### Day 42 — Rest + Light Review
- Review solved-log, read notes
- No new problems — your brain consolidates during rest
- Recite pitch, do 2 fire-drills

**Week 6 total: 20 problems. Grand total: 200+.**

---

## Beyond Week 6 (maintenance, 3x/week)

- 3 problems per session: 1 from weak list, 2 new
- Every 2 weeks: full 90-min mock round
- Hard problems (locked in bank): aim for 1/week
- Keep the solved-log as lifetime evidence for "how many problems have you done?"

---

## Weekly Milestone Checklists

Use these every week to confirm you actually retained the material, not just solved it.

### Week 1 Milestones

- [ ] 39 new problems logged in `solved-log.csv`
- [ ] 2 mock rounds completed and scored
- [ ] Sunday re-solve: 5 "could NOT solve" problems all solved cold
- [ ] 3 pattern templates explained out loud (two-pointer, sliding window, monotonic stack)
- [ ] 15+ problems solved under 20 min each

### Week 2 Milestones

- [ ] 37 new problems + 10 repeats logged
- [ ] Mock round 3 + Mock round 4 (full 60-min) completed
- [ ] DP state-definition template recitable from memory
- [ ] Backtracking choose-explore-un-choose template internalized
- [ ] "Could NOT solve" list has shrunk by half via 72h repeat

### Week 3 Milestones

- [ ] 35 new problems logged
- [ ] Mock round 5 (90-min full loop) scored >= 60/100
- [ ] Union Find with path compression implemented from scratch in < 10 min
- [ ] Binary search on answer space (predicate) understood, 3 variants solved cold

### Week 4 Milestones

- [ ] 30 hard problems + 10 repeats logged
- [ ] Mock round 6 (90-min full loop) scored >= 65/100
- [ ] At least 1 hard DP problem solved cold under 40 min
- [ ] Verbal walkthrough of a hard problem recorded and reviewed

### Week 5 Milestones

- [ ] 25 problems + 10 repeats logged
- [ ] Mock rounds 7, 8, 9 all completed and logged
- [ ] Bottom-5 weak patterns identified and re-drilled
- [ ] Speed runs: 5 easies under 6 min, 3 mediums under 15 min, 2 hards attempted

### Week 6 Milestones

- [ ] 20 top-company problems logged
- [ ] Mock round 10 (90-min full loop) scored >= 70/100
- [ ] Solved-log complete with complexity for every problem
- [ ] 200+ total problems documented — this is your interview evidence

---

## Mock Round Schedule (with Difficulty Ramp)

| Mock | Week | Focus | Difficulty | Pass Bar |
|------|------|-------|-----------|----------|
| 1 | Day 3 | 2 mediums + 1 easy | Easy-Medium | 60/100 |
| 2 | Day 7 | 1 graph + 1 medium | Medium | 60/100 |
| 3 | Day 11 | 1 graph + 1 interval | Medium | 65/100 |
| 4 | Day 14 | 1 easy + 2 medium + 1 hard | Medium-Hard | 65/100 |
| 5 | Day 21 | 90-min full loop (behavioral + DSA + ML) | Full stack | 60/100 |
| 6 | Day 28 | 90-min full loop (behavioral + DSA + system design) | Full stack | 65/100 |
| 7 | Day 29 | Company-specific DSA | Targeted | 65/100 |
| 8 | Day 30 | 90-min full loop | Full stack | 65/100 |
| 9 | Day 35 | 45-min strict DSA timer | Medium-Hard | 70/100 |
| 10 | Day 40 | 90-min full loop under pressure | Hard | 70/100 |

Each mock: record audio/video, score with the rubric, name 2 strengths + 2 weaknesses,
schedule the next mock before ending.

---

## Difficulty Ramp (the staircase)

Do not jump to hard problems too early. Follow the staircase so confidence stays high:

```
Week 1-2:     Easy focus (60%) + Medium (40%) — build volume and speed
Week 3-4:     Medium focus (70%) + Hard (30%) — build pattern depth
Week 5:       Medium (40%) + Hard (60%) — build interview difficulty
Week 6:       Company-specific mix — match your target companies' difficulty
Beyond Week 6: Maintain with 1 hard / 2 medium per session
```

If you are below 60% solve rate at a level, drop back a level for 2-3 days rather than
frustrating yourself. Confidence compounds.

---

## Revision System (the 4-layer approach)

Layer 1 — **Same-day**: after solving, write a 1-line lesson in the log immediately.

Layer 2 — **72-hour repeat**: re-solve every "could NOT solve" within 72 hours (crucial for encoding).

Layer 3 — **Sunday re-solve**: re-solve 5 hardest from the week, mark retired if cold.

Layer 4 — **Monthly blitz**: on Days 13, 27, 35 re-solve the 10 hardest from the past weeks.

Track how many problems are "retired" (solved cold on repeat) vs "in rotation" (still weak).
Your goal is to shrink the in-rotation list each month.

---

## Common Mistakes (avoid all)

1. Moving to a new topic before mastering the old — patterns compound.
2. Looking at solutions too early. Always try brute force + optimize before the solution.
3. Not logging complexity analysis — interviews always ask, and you lose the habit.
4. Skipping the review block in favor of new problems — new problems feel productive but retention comes from re-solving.
5. Spending 3 hours on one impossible problem — cap at 45 min, study the solution, return in 72h.
6. Solving only easy problems for confidence — you stagnate; push into medium/hard.
7. Not talking aloud / not recording — verbal practice is a separate skill from solving.
8. Ignoring the weak list — it is the highest-ROI material you have.
9. Cramming the day before a mock — solve lightly, rest instead.
10. Comparing problem counts with others — your goal is patterns mastered, not a magic number.

---

## Solved-Log Template

```csv
date,problem,pattern,time_min,solved(1=yes,0=no),time_complexity,space_complexity,lesson
2026-08-07,two-sum,hash-map,12,1,O(n),O(n),complement lookup not double pass
2026-08-07,container-most-water,two-pointer,18,1,O(n),O(1),move shorter pointer
2026-08-08,coin-change,dp-1d,22,0,O(n*amount),O(amount),missed base case init
```

Copy to `practice/solved-log.csv` and keep updated daily — this file IS the evidence
you show when asked "how many problems have you done?"

---

## Complexity Cheat-Sheet (say these out loud daily)

| Pattern | Typical Time | Why |
|---------|-------------|-----|
| Two pointers / sliding window | O(n) | each element touched constant times |
| Hash map | O(n) avg | O(1) lookups amortized |
| Sorting | O(n log n) | comparison lower bound |
| BST ops | O(h), O(log n) balanced | height of balanced tree |
| Binary search | O(log n) | halves space each step |
| Heap (per op) | O(log n), O(n) build | sift-down bound |
| Trie (per op) | O(L) | string length |
| DFS/BFS on graph | O(V + E) | each vertex + edge visited once |
| Dijkstra | O((V+E) log V) | heap operations |
| DP | O(states x transitions) | fill the table |
| Backtracking | O(branches^depth) worst | combinatorial explosion |
| Union Find | O(alpha(n)) amortized | inverse Ackermann |

---

## Problem Count Tracker

| Week | Fresh | Repeat | Cumulative |
|------|-------|--------|------------|
| 1 | 39 | 0 | 39 |
| 2 | 37 | 10 | 86 |
| 3 | 35 | 10 | 131 |
| 4 | 30 | 10 | 171 |
| 5 | 25 | 10 | 206 |
| 6 | 20 | 5 | 231 |
| **Total** | **186** | **45** | **231** |

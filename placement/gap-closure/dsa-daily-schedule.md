# DSA 14-Day Grind Schedule

> Built on the existing 246-problem bank in `../03-dsa/practice/problem-bank.md` (18 patterns).
> The inventory exists — this schedule turns it into REPETITION with timed, tracked solves.
> Target after 14 days: 100+ problems solved with written complexity analysis + 3 timed mock rounds.

---

## Protocol for every problem (45 min max)

1. **0-25 min: solo solve.** No hints, no solution. Write brute force first, then optimize.
2. **25-45 min: study the best solution.** LeetCode editorial / top discussion. Compare YOUR approach.
3. **Log it** in `solved-log.csv` (below): problem, pattern, your time, complexity, 1-line lesson.
4. **Mark difficulty:** solved cold / solved with nudge / could NOT solve (repeat within 72h).
5. **Weekly repeat:** every Sunday re-solve 5 "could NOT solve" problems from the previous week.

Time/space complexity on EVERY submission — interviewers ask "what's the complexity and why" always.

---

## Week 1 — Foundations (Days 1-7)

### Day 1 — Arrays + Two Pointers (bank sections 1, 2, 4)
- Solve 6: Two Sum, Max Subarray, Rotate Array, Valid Palindrome, Valid Anagram, Container With Most Water
- Learn cold: prefix-sum template, Kadane's, two-pointer swap/in-place patterns
- Evening log: 6 rows. Target: 5/6 solved ≤ 20 min each.

### Day 2 — Sliding Window + Hash Maps (sections 3, 5)
- Solve 6: Max Average Subarray, Min Size Subarray Sum, Longest Substring No Repeat, Group Anagrams,
  Subarray Sum Equals K, Top K Frequent Elements
- Templates: fixed window (right++ / left++ when size reached), variable window (shrink while invalid),
  count-map pattern
- Evening log: 6 rows.

### Day 3 — Stacks, Queues, Monotonic Stack (section 7)
- Solve 5: Valid Parentheses, Min Stack, Daily Temperatures, Next Greater Element, Decode String
- Template: monotonic stack (push while maintaining order; pop when violated)
- **Mock round #1 (35 min):** 2 mediums + 1 easy with a timer, recorded.

### Day 4 — Linked Lists (section 6)
- Solve 6: Reverse Linked List, Merge Two Sorted Lists, Middle of LL, Linked List Cycle, Remove Nth Node,
  Intersection of Two Linked Lists
- Templates: fast/slow pointers, dummy head, prev/curr/next reversal
- Evening log: 6 rows.

### Day 5 — Binary Trees (section 8)
- Solve 6: Invert Tree, Max Depth, Level Order, Diameter, Validate BST, Lowest Common Ancestor
- Templates: recursive DFS (pass state down, return state up), BFS queue, inorder property of BST
- Evening log: 6 rows.

### Day 6 — Heaps + Tries (sections 10, 11)
- Solve 5: Kth Largest Element, K Closest Points, Top K Frequent, Implement Trie, Word Search II
- Templates: heapq (Python) / PriorityQueue, heapify vs push-pop, trie node with children + isEnd
- Evening log: 5 rows.

### Day 7 — Graphs I (section 12)
- Solve 5: Number of Islands, Clone Graph, Course Schedule (topo), Number of Connected Components,
  Rotting Oranges
- Templates: BFS/DFS adjacency, topo sort (Kahn's indegree), grid BFS (4-dir)
- **Mock round #2 (45 min):** 1 hard-ish (Course Schedule style) + 1 medium, recorded.

**Week 1 total: 39 problems. Repeat: redo 5 "could NOT solve" on Sunday evening.**

---

## Week 2 — The Heavy Hitters (Days 8-14)

### Day 8 — DP 1D (section 13)
- Solve 6: Climbing Stairs, House Robber, Coin Change, Longest Increasing Subsequence, Word Break,
  Decode Ways
- Templates: state definition → recurrence → base case → order of evaluation; tabulation vs memoization
- Evening log: 6 rows.

### Day 9 — DP 2D (section 14)
- Solve 5: Longest Common Subsequence, Edit Distance, Unique Paths, 0/1 Knapsack, Longest Palindromic
  Subsequence
- Templates: 2D table, first-row/col initialization, dir of dependency
- Evening log: 5 rows.

### Day 10 — Backtracking (section 15)
- Solve 5: Subsets, Permutations, Combination Sum, N-Queens, Word Search
- Template: choose → recurse → un-choose; prune with feasibility checks
- Evening log: 5 rows.

### Day 11 — Graphs II + Intervals (sections 12, 16)
- Solve 6: Dijkstra (Network Delay Time), Pacific Atlantic, Merge Intervals, Insert Interval,
  Non-Overlapping Intervals, Meeting Rooms II
- Templates: Dijkstra priority queue, interval sort-by-start, greedy overlap checks
- **Mock round #3 (45 min):** 1 graph + 1 interval problem, recorded.

### Day 12 — Matrix + Bit Manipulation (sections 17, 18)
- Solve 5: Spiral Matrix, Rotate Image, Set Matrix Zeroes, Number of 1 Bits, Missing Number
- Templates: layer-by-layer spiral, transpose+reverse, XOR tricks, bit counting
- Evening log: 5 rows.

### Day 13 — Blitz: your 10 weakest
- From the "could NOT solve" list pick the 10 hardest; re-solve with the 3-pass method.
- Evening log: 10 rows. Update solved-log with second-attempt times.

### Day 14 — Mock round #4 — full 60-min LeetCode-style round
- 1 easy + 2 medium + 1 hard (from top-100 lists), strict timer, code in editor, verbal walkthrough
  out loud, then rate with the rubric in `../gap-closure/mock-interview-scripts.md`.

**Week 2 total: 37 problems (+10 repeat). Grand total: ~86 fresh + repeats → 100+ log rows.**

---

## Beyond Day 14 (maintenance, 3×/week)
- 3 problems per session, alternating: one from "weak" list, two new from bank sections not yet exhausted
- Every 2 weeks: one full timed mock round (keep the bank's 246 problems as a lifetime queue)
- Hard problems (marked 🔒 in bank) — aim for 1/week; these separate FAANG offers from no-offers

---

## solved-log.csv

```csv
date,problem,pattern,time_min,solved(1=yes,0=no),time_complexity,space_complexity,lesson
2026-08-07,two-sum,hash-map,12,1,O(n),O(n),complement lookup not double pass
```

Copy to `practice/solved-log.csv` in this module and keep it updated daily — this file IS the
evidence you show when asked "how many problems have you done?"

---

## Complexity cheat-sheet (say these out loud daily)

| Pattern | Typical time | Why |
|---------|--------------|-----|
| Two pointers / sliding window | O(n) | each element touched constant times |
| Hash map | O(n) avg | O(1) lookups |
| Sorting | O(n log n) | comparison lower bound |
| BST ops | O(h), O(log n) balanced | height |
| Binary search | O(log n) | halves space each step |
| Heap | O(log n) per op, O(n) build | sift-down bound |
| Trie | O(L) per op | string length |
| DFS/BFS on graph | O(V + E) | each vertex+edge once |
| Dijkstra | O((V+E) log V) | heap ops |
| DP | O(states × transitions) | fill the table |
| Backtracking | O(branches^depth) worst | combinatorial |
| Matrix spiral | O(mn) | each cell once |
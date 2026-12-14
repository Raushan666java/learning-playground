# RAPID COVERAGE — THE 30-DAY BATTLE MAP

> Goal: cover the **entire DSA syllabus fast** without burning out.
> Method: fixed daily quota + zero decisions + 15-minute cap + memory re-solves.
> Truth: **166 problems remain** (4 done). This file makes every day mechanical.

---

## 0. REALITY CHECK

```
Total problems in bank : 170
Solved so far          : 4    (Two Sum, Kadane, Valid Anagram, Binary Search)
REMAINING              : 166
```

At **3 problems/day** → 166 / 3 ≈ **56 days** to full coverage.
At **2 problems/day** → **83 days**.

**But:** Tier A core (the ~80% actually asked in screens) = **46 problems** → **16 days at 3/day**.
That 46 is what gets you through screening. The rest is depth.

---

## 1. THE 6 SPEED RULES (this is the actual answer to "cover fast")

| # | Rule | Why |
|---|---|---|
| **1** | **15-minute hard cap.** Stuck >15 min → read the solution, *understand* it, close it, re-solve tomorrow from memory. | Sitting for 45 min on one problem costs you 3 problems/day. Speed = throughput, not suffering. |
| **2** | **Never re-read before attempting.** Cold attempt only. | Re-reading feels productive but destroys the recall muscle you're building. |
| **3** | **Say the pattern out loud BEFORE coding** (10 seconds). "Sliding window, fixed size K." | Naming the pattern is 80% of the solve. This is the whole Pass-2 step. |
| **4** | **Batch by pattern.** Do all sliding-window problems the same day, all tree problems together. | Your brain learns the *pattern*, not the problem. Same day = pattern consolidation. |
| **5** | **Re-solve yesterday's problem from memory, 5 min, first thing.** Non-negotiable. | THIS is what makes it stick. Solving once = you learned it. Re-solving = you own it. |
| **6** | **Log in 30 seconds.** One line. No essays. | Logging time you don't have kills the habit. |

> **The core insight:** speed does NOT come from solving faster. It comes from
> **never stalling**, **batching patterns**, and **re-solving from memory**.
> A 15-min cap with a read-the-answer is FASTER overall than 45 min of struggling.

---

## 2. THE DAILY TEMPLATE (90 minutes — non-negotiable slots)

```
[00:00–00:05]  RE-SOLVE yesterday's problem from memory.  1 problem, no notes.
[00:05–00:10]  Say today's patterns out loud (name each one).
[00:10–00:50]  PROBLEM 1 — full attempt (15 min cap + 15 min buffer for re-read)
[00:50–01:20]  PROBLEM 2 — full attempt
[01:20–01:25]  Log all 3 in the tracker (30 sec each).
```

**If a day gets skipped:** do NOT double up. Just continue from the map. The map is the
source of truth, not the calendar.

---

## 3. THE 30-DAY BATTLE MAP (zero decisions — just follow the numbers)

> Solved already: **#1, #2, #7** (+ Binary Search). Everything else is fair game.

### WEEK 1 — Arrays & Strings (A1 remainder)
| Day | Problems | Patterns to name first |
|---|---|---|
| 1 | **3, 4, 5** | prefix/suffix, reverse trick, prefix sum + hash |
| 2 | **6, 8, 9** | two pointers, two pointers, sliding window |
| 3 | **10, 11, 12** | parsing, sorted key hash, expand center |
| 4 | **13, 14, 15** | sliding/KMP, sort + two pointers, set |

### WEEK 2 — Hash Maps & Sliding Window (A2)
| Day | Problems | Patterns |
|---|---|---|
| 5 | **16, 17, 18** | freq + heap, set expansion, **Boyer-Moore** |
| 6 | **19, 20, 21** | sliding window, sliding window, sliding window |
| 7 | **22, 23, 24** | sliding window, sliding window, set |
| 8 | **25, 26** | set + cycle detect (Floyd), char counts |

### WEEK 3 — Two Pointers + Linked Lists
| Day | Problems | Patterns |
|---|---|---|
| 9 | **27, 28, 29** | two pointers, two pointers (sorted), two pointers |
| 10 | **30, 31, 32** | sort + two pointers, two pointers, two pointers |
| 11 | **33, 34, 35** | linked list pointer chase |
| 12 | **36, 37, 38** | linked list |

### WEEK 4 — Stacks/Queues/Heaps + **Binary Trees & BST** (your weak spot)
| Day | Problems | Patterns |
|---|---|---|
| 13 | **39, 40, 41** | stack, monotonic stack, queue |
| 14 | **42, 43, 44** | heap, heap, deque |
| 15 | **45, 46, 47** | BST inorder, BST validate, BST insert |
| 16 | **48, 49, 50** | BST, level order (BFS), tree DFS |
| 17 | **51, 52, 53** | tree recursion, tree, tree |

### WEEK 5 — Graphs (BFS/DFS)
| Day | Problems | Patterns |
|---|---|---|
| 18 | **54, 55, 56** | BFS, DFS, BFS shortest path |
| 19 | **57, 58, 59** | DFS, graph, topo sort |

### WEEK 6 — Dynamic Programming (the big one)
| Day | Problems | Patterns |
|---|---|---|
| 20 | **60, 61, 62** | DP 1D (fib/climb/stairs) |
| 21 | **63, 64, 65** | DP 1D (knapsack / house robber) |
| 22 | **66, 67, 68** | DP 1D (LIS / coin change) |
| 23 | **69, 70, 71** | DP 2D (grid) |

### WEEK 7 — Backtracking + Intervals/Matrix
| Day | Problems | Patterns |
|---|---|---|
| 24 | **72, 73, 74** | backtracking (subsets/permutations) |
| 25 | **75, 76, 77** | backtracking (combinations/sum) |
| 26 | **78, 79, 80** | intervals (merge/insert) |

### WEEK 8 — Binary Search (deep) + Bit Manipulation
| Day | Problems | Patterns |
|---|---|---|
| 27 | **81, 82, 83** | binary search on answer |
| 28 | **84, 85, 86** | bit manipulation |
| 29 | **87, 88, 89** | bit manipulation |
| 30 | **90, 91** | bit manipulation + **FULL RE-ATTEMPT of any 3 you failed** |

> Days 1-30 at 3/day ≈ **90 problems**. Then continue the map for the remainder.

---

## 4. WEEKEND MOCK (every Saturday — 60 min, non-negotiable)

Pick **3 problems you have NOT seen** (from the remaining bank) + **1 from 3 weeks ago**.
Solve like a real interview: no notes, 20 min each, talk through your reasoning out loud.
This is the metric that matters — not "problems solved" but "problems solved cold."

---

## 5. THE TRACKER ONE-LINER (log in 30 sec each)

```bash
python tracker/study_tracker.py log <qid> "150-CUR: <name> OK <pattern> <complexity>" 1
python tracker/study_tracker.py skill "<pattern>" mastered
```

---

## 6. THE HONEST PART

**166 problems in 56 days is real but tight.** So protect the order:

```
PRIORITY 1  (must solve)   #3-15  arrays/hash/two-pointer        = 12 problems
PRIORITY 2  (screen asks)  sliding window + BST + graphs        = 38 problems
PRIORITY 3  (depth)        DP + backtracking + bit             = 48 problems
PRIORITY 4  (stretch)      Tier B                               = 16 problems
```

**If you fall behind, cut Priority 4 first. Never cut Priority 1-2.**
And **never let a day become zero** — even 1 problem keeps the streak alive.

---

## 7. THE TRUTH ABOUT "COVERING FAST"

You will not retain 166 problems by solving each once. **You retain what you re-solve.**
That's why Rule #5 (re-solve from memory) is non-negotiable — it's the difference between
*having seen a problem* and *being able to produce it in an interview*.

**Coverage is table stakes. Recall is what gets you hired.**
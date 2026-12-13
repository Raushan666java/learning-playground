# Module 7 — DSA: the ticket, not the differentiator

At 3 years, Indian MNC screens use DSA as a gate. You need to pass a 45-minute
live round — no AI, no autocomplete, shared editor. That is the whole reason
this module exists; it is also the answer to "AI made me forget syntax":
hand-writing these problems restores exactly that muscle.

---

## The rule

**No AI, no autocomplete, no IDE hints.** Editor + terminal. If you can't
write `collections.defaultdict(list)` from memory, that's the muscle to build.

## The 40 problems, by pattern (not by difficulty)

Patterns are the unit; each pattern needs 4-6 reps until recognition is
instant. Python makes them short — leverage that.

| Pattern | Reps | Recognise when… |
|---|---|---|
| Hashmap lookup | 6 | "have I seen this?" / counting |
| Two pointers | 6 | sorted array, pair/interval from both ends |
| Sliding window | 5 | "longest/shortest substring satisfying…" |
| Stack | 4 | matching/nesting/monotonic next-greater |
| Binary search | 4 | sorted, or "minimise the maximum" |
| BFS/DFS (grid+graph) | 6 | "levels", "connected", "shortest unweighted" |
| Trees | 4 | recursion with return values |
| DP basics | 5 | overlapping subproblems: fib, knapsack, LIS, coin change |
| Heaps | 2 | "top k" / "kth largest" |
| Intervals/sorting | 3 | merge overlaps |

Recommended sources: NeetCode 150 list filtered to these patterns, or any
curated list — the pattern matters, not the site.

## The 45-minute script (what the round feels like)

1. Restate the problem + one example back to the interviewer (2 min). Buys
   clarification and catches misunderstanding early.
2. Say the brute force, then the pattern, BEFORE typing (3 min). Silence while
   typing reads as guessing; narrated reasoning reads as competence.
3. Code with types and clear names (20 min). Python verbosity works for you:
   `from collections import defaultdict, deque` is half the syntax you need.
4. Trace your example by hand (5 min) — catches your own bugs before they do.
5. State complexity out loud (2 min).

## When stuck

- Write the brute force. It's better than nothing and it usually reveals the
  pattern (what are you recomputing? that's the DP/cache).
- Say what you'd do with more time. Honest > heroic.

## Schedule

5 problems/week × 8 weeks = 40. Weekend review: re-solve 2 from memory.
After week 4, do one timed 45-min mock (I'll run it).

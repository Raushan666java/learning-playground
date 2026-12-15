# 03 — Data Structures & Algorithms (Python, 16 Patterns, 300+ Problems)

## What's Here

| Resource | Path | What it gives you |
|---|---|---|
| **Master book (300 problems)** | `books/master-dsa-300-problems.md` | 16 pattern chapters: theory + templates + full solutions + company playbooks |
| **Python pattern book (380 problems)** | `books/python-dsa-300-problems.md` | Every pattern with a reproduce-from-memory Python template + curated problem bank |
| **Complete 0-2 YOE book** | `books/complete-interview-0-2yoe.md` | 80 full DSA solutions + MySQL + Aptitude + company-wise prep (all-in-one) |
| **Runnable solutions (8 files, all tested)** | `solutions/` | Full Python solutions with test cases per pattern — run them to verify |
| Problem bank (LeetCode links + hints) | `practice/problem-bank.md` | Drill list sorted by pattern & difficulty |
| Interview Q&A | `interview/qa.md` | Conceptual questions with answers |
| TODO drills | `practice/patterns.py` | Solve these yourself with the 3-pass method |

## The 16 Patterns (Learn These, Not 300 Answers)

1. Arrays & Strings (Two Pointers, Sliding Window, Prefix Sum)
2. Hashing
3. Linked Lists
4. Stacks & Queues (Monotonic Stack)
5. Binary Search (incl. Search-on-Answer)
6. Trees (Binary Trees & BST)
7. Heaps / Priority Queues
8. Graphs (BFS, DFS, Union-Find, Topo Sort, Dijkstra)
9. Backtracking
10. Dynamic Programming (1D, 2D, Knapsack)
11. Greedy
12. Trie
13. Bit Manipulation
14. Math & Number Theory
15. Design Problems (LRU Cache, etc.)
16. Interview Strategy & Complexity Cheat Sheet

## Run the Solutions

```powershell
cd placement/03-dsa/solutions
python 01-arrays-strings.py
python 02-hashing-linked-lists.py
python 03-stacks-queues-binary-search.py
python 04-trees-heaps.py
python 05-graphs.py
python 06-backtracking-dp.py
python 07-greedy-trie-bit.py
python 08-matrix-math-design.py
# Every file prints "ALL TESTS PASSED" when correct
```

## Daily DSA Workflow

```python
# 1. Understand (5 min)      — restate the problem out loud
# 2. Pattern match (5 min)   — which of the 16 patterns? (see books/cheat sheet)
# 3. Brute force first       — state complexity, THEN optimize
# 4. Code with edge cases    — empty, single element, duplicates
# 5. Log in tracker/daily-log-template.md
```

## Company Weight (from master book Ch. 15)

- **Amazon:** arrays/sliding window, heaps, grid BFS
- **Google:** DP, graphs, backtracking — deepest algorithmic rounds
- **Microsoft:** linked lists, trees, design
- **Meta:** speed on arrays/hashing, trees, graphs
- **Service companies (TCS/Infosys/Wipro):** Chapters 1-6 Easy-Medium + aptitude matters more

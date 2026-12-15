# THE 150 + PYTHON MASTER — Curated Problems × Full Python Depth

> One plan. Two tracks, running together:
> **Track 1 — 150 curated problems** (studied from the 220+ in `03-dsa/practice/problem-bank.md`)
> **Track 2 — Python fundamentals → advanced, in depth** (every topic, no shortcuts)
> **Output:** interview-coding-ready in 10 weeks with a re-drill loop.

---

## HOW THIS WORKS

### The 3-pass solve method (from `learning-methods/3-pass-dsa.md`)
1. **PASS 1 — Understand (5 min):** rephrase the problem aloud, identify input/output
2. **PASS 2 — Pattern (5 min):** what family is this? (hash/sliding/tree/DP/backtrack)
3. **PASS 3 — Code (15-25 min):** write it, then run on 3 test cases by hand
Stuck >20 min? Read the solution, understand it, re-solve tomorrow from memory.

### Weekly rhythm (5 weeks × 2 = 10 weeks, or compress to 5 by doubling)
- **Mon-Thu:** 2 problems/day + 1 Python topic deep-dive
- **Fri:** Python advanced topic + 1 big problem
- **Sat:** 3 problem sprint + weekly self-test (wave method: drill → catch → re-drill)
- **Sun:** review + re-solve 3 missed problems from memory + tracker log

### Logging rule (non-negotiable)
Every problem solved → tracker log:
`python tracker/study_tracker.py log <qid> "150-CUR: <problem name> — <pattern>, <complexity>" 1`
Every Python topic mastered → `skill "<topic>" mastered`

---

# TRACK 1 — THE CURATED 150 (by priority tier, from the full bank)

> Tier A = high interview frequency (solve ALL, target 100%), Tier B = often asked
> (target 80%), Tier C = depth/interview-hard (target 50-60%). Total = 150.

## TIER A — The 100 Core (Weeks 1-6)

### A1. Arrays & Strings — 14 (W1)
| # | Problem | Pattern | Diff |
|---|---------|---------|------|
| 1 | Two Sum | dict complement | Easy |
| 2 | Maximum Subarray | Kadane | Easy |
| 3 | Product of Array Except Self | prefix/suffix | Medium |
| 4 | Rotate Array | reverse trick | Easy |
| 5 | Subarray Sum Equals K | prefix sum + hash | Medium |
| 6 | Move Zeroes | two pointers | Easy |
| 7 | Valid Anagram | char counts | Easy |
| 8 | Valid Palindrome | two pointers | Easy |
| 9 | Longest Substring Without Repeating Characters | sliding window | Medium |
| 10 | String to Integer (atoi) | parsing | Medium |
| 11 | Group Anagrams | sorted key hash | Medium |
| 12 | Longest Palindromic Substring | expand center | Medium |
| 13 | Find the Index of the First Occurrence | sliding/KMP | Easy |
| 14 | 3Sum | sort + two pointers | Medium |

### A2. Hash Maps & Sliding Window — 12 (W1-2)
| 15 | Contains Duplicate | set | Easy |
| 16 | Top K Frequent Elements | freq + heap | Medium |
| 17 | Longest Consecutive Sequence | set expansion | Medium |
| 18 | Majority Element | Boyer-Moore | Easy |
| 19 | Find All Anagrams in a String | fixed window | Medium |
| 20 | Permutation in String | fixed window + freq | Medium |
| 21 | Longest Repeating Character Replacement | variable window | Medium |
| 22 | Max Consecutive Ones III | variable window | Medium |
| 23 | Longest Substring with At Most K Distinct | variable window | Medium |
| 24 | Contains Duplicate II | window + set | Easy |
| 25 | Happy Number | set cycle | Easy |
| 26 | Ransom Note | counts | Easy |

### A3. Two Pointers — 10 (W2)
| 27 | Squares of a Sorted Array | two ends | Easy |
| 28 | Two Sum II (Sorted) | left+right | Medium |
| 29 | Container With Most Water | two ends | Medium |
| 30 | 3Sum Closest | sort + pointers | Medium |
| 31 | Remove Duplicates from Sorted Array | slow/fast | Easy |
| 32 | Sort Colors | Dutch flag | Medium |
| 33 | Trapping Rain Water | two pointers + max | Hard |
| 34 | 4Sum | nested + pointers | Medium |
| 35 | Two Sum IV (BST) | inorder + pointers | Easy |
| 36 | Reverse String | swap pointers | Easy |

### A4. Linked Lists — 10 (W3)
| 37 | Reverse Linked List | iterative/recursive | Easy |
| 38 | Merge Two Sorted Lists | dummy head | Easy |
| 39 | Linked List Cycle | Floyd's | Easy |
| 40 | Middle of Linked List | slow/fast | Easy |
| 41 | Remove Nth Node From End | fast n advanced | Medium |
| 42 | Add Two Numbers | carry + dummy | Medium |
| 43 | Reorder List | mid + reverse + interleave | Medium |
| 44 | Intersection of Two Linked Lists | align/two-pointer | Easy |
| 45 | LRU Cache | DLL + hash | Medium |
| 46 | Palindrome Linked List | mid + reverse | Easy |

### A5. Stacks, Queues, Heaps — 12 (W3-4)
| 47 | Valid Parentheses | stack match | Easy |
| 48 | Min Stack | two stacks | Easy |
| 49 | Daily Temperatures | monotonic stack | Medium |
| 50 | Implement Queue Using Stacks | in/out stacks | Easy |
| 51 | Decode String | stack of counts | Medium |
| 52 | Kth Largest Element in a Stream | min-heap k | Easy |
| 53 | Kth Largest Element in an Array | heap/quickselect | Medium |
| 54 | Top K Frequent Elements | freq + heap | Medium |
| 55 | Last Stone Weight | max-heap | Easy |
| 56 | Car Fleet | sort + stack | Medium |
| 57 | Largest Rectangle in Histogram | monotonic stack | Hard |
| 58 | Sliding Window Maximum | deque | Hard |

### A6. Binary Trees & BST — 16 (W4-5)
| 59 | Binary Tree Inorder Traversal | DFS | Easy |
| 60 | Binary Tree Preorder Traversal | DFS | Easy |
| 61 | Binary Tree Level Order Traversal | BFS queue | Medium |
| 62 | Maximum Depth of Binary Tree | recursion | Easy |
| 63 | Invert Binary Tree | swap children | Easy |
| 64 | Balanced Binary Tree | height check | Easy |
| 65 | Lowest Common Ancestor (Binary Tree) | recursive | Medium |
| 66 | Binary Tree Right Side View | BFS last | Medium |
| 67 | Diameter of Binary Tree | depth max | Easy |
| 68 | Same Tree | recursion | Easy |
| 69 | Subtree of Another Tree | recursion | Easy |
| 70 | Search in a BST | value compare | Easy |
| 71 | Insert into a BST | recurse leaf | Medium |
| 72 | Validate Binary Search Tree | min/max range | Medium |
| 73 | Kth Smallest Element in a BST | inorder count | Medium |
| 74 | Convert Sorted Array to BST | middle root | Easy |

### A7. Graphs (BFS/DFS basics) — 10 (W5)
| 75 | Number of Islands | DFS/BFS | Medium |
| 76 | Flood Fill | DFS/BFS | Easy |
| 77 | Max Area of Island | DFS area | Medium |
| 78 | Clone Graph | hash map DFS | Medium |
| 79 | Rotting Oranges | multi-source BFS | Medium |
| 80 | Course Schedule | topo sort | Medium |
| 81 | Course Schedule II | Kahn's | Medium |
| 82 | Pacific Atlantic Water Flow | DFS from oceans | Medium |
| 83 | Word Ladder | BFS word graph | Hard |
| 84 | Surrounded Regions | DFS border | Medium |

### A8. DP 1D & 2D — 16 (W6-7)
| 85 | Climbing Stairs | dp[i-1]+dp[i-2] | Easy |
| 86 | House Robber | max(dp[i-1], dp[i-2]+n) | Medium |
| 87 | Coin Change | 1+min(dp[a-c]) | Medium |
| 88 | Longest Increasing Subsequence | 1+max(dp[j]) | Medium |
| 89 | Word Break | dp[j] & set[j:i] | Medium |
| 90 | Best Time to Buy and Sell Stock | min-price track | Easy |
| 91 | Unique Paths | dp[i-1]+dp[i][j-1] | Medium |
| 92 | Longest Common Subsequence | dp match/else max | Medium |
| 93 | Partition Equal Subset Sum | knapSack bool | Medium |
| 94 | Minimum Path Sum | min(top,left) | Medium |
| 95 | Edit Distance | min(ins,del,rep) | Hard |
| 96 | Coin Change II | dp[a]+=dp[a-c] | Medium |
| 97 | Min Cost Climbing Stairs | min dp | Easy |
| 98 | House Robber II | two passes | Medium |

### A9. Backtracking — 8 (W7)
| 99 | Subsets | include/skip | Medium |
| 100 | Permutations | used[] build path | Medium |
| 101 | Combination Sum | index DFS | Medium |
| 102 | Combinations | start DFS | Medium |
| 103 | Letter Combinations of a Phone Number | digit map DFS | Medium |
| 104 | Generate Parentheses | close ≤ open | Medium |
| 105 | Word Search | DFS cell | Medium |
| 106 | Subsets II | sort + skip | Medium |

### A10. Intervals & Matrix — 14 (W8)
| 107 | Merge Intervals | sort merge | Medium |
| 108 | Insert Interval | 3-phase | Medium |
| 109 | Non-Overlapping Intervals | greedy end | Medium |
| 110 | Meeting Rooms II | heap ends | Medium |
| 111 | Rotate Image | transpose reverse | Medium |
| 112 | Spiral Matrix | 4 boundaries | Medium |
| 113 | Set Matrix Zeroes | markers | Medium |
| 114 | Valid Sudoku | row/col/box sets | Medium |
| 115 | Search a 2D Matrix II | top-right walk | Medium |
| 116 | 01 Matrix | BFS zeros | Medium |

### A11. Binary Search — 10 (W2)
| 117 | Binary Search | split | Easy |
| 118 | First and Last Position of an Element | two bounds | Medium |
| 119 | Search in Rotated Sorted Array | pivot logic | Medium |
| 120 | Find Minimum in Rotated Sorted Array | pivot | Medium |
| 121 | Search Insert Position | lower bound | Easy |
| 122 | Sqrt(x) | bs on range | Easy |
| 123 | Two Sum II (bs variant) | bs | Medium |
| 124 | Koko Eating Bananas | bs on rate | Medium |
| 125 | Time-Based Key-Value Store | bs on list | Medium |
| 126 | Peak Index in a Mountain Array | bs peak | Medium |

### A12. Bit Manipulation — 8 (W9)
| 127 | Single Number | XOR | Easy |
| 128 | Number of 1 Bits | n&(n-1) | Easy |
| 129 | Power of Two | n&(n-1)==0 | Easy |
| 130 | Reverse Bits | LSB build | Easy |
| 131 | Counting Bits | dp[i>>1]+(i&1) | Easy |
| 132 | Sum of Two Integers | xor+carry | Medium |
| 133 | Missing Number | XOR all | Easy |
| 134 | Single Number III | diff bit split | Medium |

## TIER B — The 16 stretch problems (W8-10, target 80%)
| 135 | Find the Duplicate Number | Floyd cycle | Medium |
| 136 | Merge k Sorted Lists | heap heads | Hard |
| 137 | Serialize and Deserialize Binary Tree | preorder+null | Hard |
| 138 | Binary Tree Maximum Path Sum | node path | Hard |
| 139 | Construct BST from Preorder/inorder | recursion | Medium |
| 140 | N-Queens | backtrack | Hard |
| 141 | Longest Valid Parentheses | stack/DP | Hard |
| 142 | Sliding Window Median | two heaps | Hard |
| 143 | Binary Search Tree Iterator | controlled inorder | Medium |
| 144 | Design Add and Search Words | trie + DFS | Medium |
| 145 | Cheapest Flights Within K Stops | Bellman-Ford | Medium |
| 146 | Network Delay Time | Dijkstra | Medium |
| 147 | Word Search II | trie + board | Hard |
| 148 | Reorganize String | max-heap | Medium |
| 149 | Find Median from Data Stream | two heaps | Hard |
| 150 | Number of Islands II | union-find | Hard(optional) |

**Total TN = 150.** Difficulty mix: ~50 easy / ~80 medium / ~20 hard.
**Placement-ready when:** Tier A ≥ 90 solved, Tier B ≥ 12, weekly self-test ≥ 75%.

---

# TRACK 2 — PYTHON FUNDAMENTALS → ADVANCED, IN DEPTH

> Each topic: theory (30 min) + 5 code reps (45 min) + one-liner to recite. Done in
> the evening block alongside Track 1's morning problems.

## PHASE 1 — FUNDAMENTALS (Week 1-2, in depth)
| Topic | Must be able to | One-liner |
|---|---|---|
| Variables & data types | int/float/str/bool, type(), conversions | "str() before concat ints" |
| Operators | +,-,*,/,//,%,**,==,is, in | "// floors, % remains, ** powers" |
| Strings deep | slicing (excl stop), immutability, methods | "stop is exclusive; strings don't change" |
| Lists deep | mutation vs copy, sort vs sorted, grid trap | "= points, .copy() copies, comp makes rows" |
| Tuples | comma = tuple, packing/unpacking, hashable keys | "the comma makes a tuple, not parens" |
| Dicts deep | get/setdefault, merge right-wins, dict comprehension | "right wins; d.get never KeyErrors" |
| Sets | braces vs set(), algebra, membership O(1) | "{ } is dict, set() is set" |
| Control flow | if/elif/else, loops, break/continue/else-clause | "for-else runs when no break" |
| Functions | def, params, return, scope, global | "defaults go LAST, evaluated once" |
| Comprehensions | list/set/dict, nested, conditional | "comprehension = loop + result in one line" |

## PHASE 2 — OOP & MODULES (Week 3-4, in depth)
| Topic | Must be able to | One-liner |
|---|---|---|
| Classes | self = instance, __init__, attributes/methods | "self is the object you called it on" |
| Inheritance | class B(A), super(), MRO basics | "super() = parent::" |
| Magic methods | __str__, __repr__, __eq__, __len__, __add__ | "double-underscore = Python's wiring" |
| Dataclasses | @dataclass, frozen=True, fields | "dataclass = class minus boilerplate" |
| Property | @property, setter, encapsulation | "property = method that looks like attribute" |
| Modules & imports | import/from/as, __name__=="__main__", packages | "__name__ guard stops import side-effects" |
| Exceptions | try/except/else/finally, raise, custom | "finally ALWAYS runs; str(e) reads the error" |
| *args/**kwargs | packing, forwarding, keyword-only | "* positional, ** named, inbound both ways" |
| Decorators | @wraps, args forwarding, common decos | "decorator = function that wraps another" |
| Generators | yield, next(), lazy, generator expressions | "generator yields; executes only when asked" |

## PHASE 3 — ADVANCED PYTHON (Week 5-7, in depth)
| Topic | Must be able to | One-liner |
|---|---|---|
| Iterators/Iterables | iter(), next(), StopIteration, custom __iter__ | "iterator protocol = iter+next+Stop" |
| Closures | enclosing scope, nonlocal | "closure = function that remembers its home" |
| Lambdas & higher-order | lambda, map/filter/reduce, sorted key | "key= is Python's sort-and-max superpower" |
| functools | partial, lru_cache, reduce | "lru_cache memorizes recursion for free" |
| itertools | chain, combinations, permutations, groupby, zip_longest | "itertools = batteries for loops" |
| collections (advanced) | Counter ops, defaultdict, deque maxlen, namedtuple, OrderedDict | "Counter miss = 0; deque both ends O(1)" |
| Context managers | with, __enter__/__exit__, contextlib | "with closes; exit always fires" |
| Typing | annotations, Optional/List/Union, Type hints | "annotations document; mypy enforces" |
| Async | async/await, asyncio.run, gather | "await = I release the CPU while I wait" |
| Functional bits | currying in practice, pmap | "map = apply one fn to every element" |

## PHASE 4 — PRODUCTION PYTHON (Week 8-10, depth)
| Topic | Must be able to | One-liner |
|---|---|---|
| File I/O | open/read/write, with, json, csv | "with open = auto-close, always" |
| Pathlib | Path(), glob, mkdir, rename | "pathlib = os.path, modern" |
| venv & pip | create/activate, freeze to requirements.txt | "venv fixes global-hell; requirements freezes it" |
| Testing | unittest & pytest basics, fixtures, assert | "test the public API, not internals" |
| Logging | logging module, levels, handlers | "logging over print in production" |
| FastAPI basics | routes, pydantic models, uvicorn | "FastAPI = type-annotated Python => API" |
| SQL/interfaces | sqlite3, parameters, ORM idea | "placeholders stop SQL injection" |
| NumPy/Pandas intro | arrays, Series/DataFrame, common ops | "vectorised ops replace for-loops" |
| Packaging | project folder, __init__, setup/extras | "a package = folder + __init__" |
| Performance | timeit/cProfile, big-O thinking in code | "profile first, optimise the real hot spot" |

## PHASE 5 — INTERVIEW DEEP DIVE (Week 10, revisit)
- Read-in-depth: GIL and threading vs multiprocessing vs asyncio
- Memory model: references, garbage collection, ref counts
- Common internals: how lists/dicts/strs are stored
- "What's the time complexity of X in Python?" drill bank
- Write-level: implement dict, deque, list sorting from scratch

---

# MASTER MILESTONE CHECKLIST (check each Friday)

| # | Milestone | Deadline | Check |
|---|---|---|---|
| 1 | Tier A1-A3 solved (36 probs) | end W2 | ☐ |
| 2 | Python Phase 1 fully (10 topics) | end W2 | ☐ |
| 3 | Tier A4-A5 + A11 solved (32) | end W4 | ☐ |
| 4 | Python Phase 2 fully | end W4 | ☐ |
| 5 | Tier A6-A7 solved (26) | end W5 | ☐ |
| 6 | Python Phase 3 fully | end W7 | ☐ |
| 7 | Tier A8-A10 + A12 (48) | end W8 | ☐ |
| 8 | Python Phase 4 production | end W10 | ☐ |
| 9 | Tier B (16) | end W10 | ☐ |
| 10 | Full self-test: 75%+ on random 30 | end W10 | ☐ |

---

## WEEK-BY-WEEK BATTLE MAP (both tracks fused)

| Week | Problems (Track 1) | Python (Track 2) |
|---|---|---|
| 1 | A1+A2 (26) | Phase 1: types→comprehensions |
| 2 | A3+A11 (20) → 46 done | Phase 1 finish + self-test |
| 3 | A4+A5 (22) | Phase 2: OOP start (classes→inheritance) |
| 4 | A5 rest + A6 start (26) | Phase 2 finish (deco→generators) |
| 5 | A6+A7 (26) | Phase 3: iterators→lambdas |
| 6 | A8 (DP) (16) | Phase 3: itertools→context |
| 7 | A9 (8) + A6 stretch | Phase 3 finish (async/typing) |
| 8 | A10+A12 (22) | Phase 4: files→FastAPI |
| 9 | Tier B (10) | Phase 4 finish (numpy→profiling) |
| 10 | Tier B rest (6)+ full self-test | Phase 5 deep dive + re-drill |

---

## THE 3-STREAM DAILY (today onward, 5h)

```
MORNING  2h  Track 1 — solve 2 problems (3-pass, timed)
LUNCH  15m   rapid-fire MCQ from tomorrow's topic
EVENING  2h  Track 2 — one Python topic in depth + 5 code reps
CLOSE  20m   tracker log + revision note + push
```

## REALITY LEVERS (read weekly)

- **Tier A is 100% your interview target.** Tier B/C is optional depth; do NOT let it
  block completing Tier A first.
- Missed a problem twice? It joins your "re-drill pile" and gets solved from memory on
  its own on the next Sunday. This pile is your real enemy, so it's your real focus.
- This plan lives in the repo. Clone elsewhere = auto full context (`/learning` command).

**10 weeks of this = interview coding answered with a pattern, not a guess.**
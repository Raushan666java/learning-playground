## Chapter 15: Company-Specific Playbooks

### 15.1 Amazon
- **Format:** 4-5 rounds including 1 "Bar Raiser." Every round (including pure coding ones) may include Leadership Principle behavioral questions — prepare 2-3 STAR stories per major LP (Customer Obsession, Ownership, Bias for Action, Dive Deep).
- **DSA weight:** Medium-tier heavy — arrays/strings, trees, graphs (especially BFS/grid problems reflecting their logistics domain), heaps (scheduling-flavored). Backtracking and heavy DP less common than at Google.
- **High-yield chapters for Amazon specifically:** Ch. 1 (Arrays/Sliding Window), Ch. 7 (Heaps), Ch. 8 (Graphs — grid BFS especially).

### 15.2 Google
- **Format:** 4-5 technical rounds, no fixed behavioral round structure but "Googleyness" assessed throughout.
- **DSA weight:** heaviest emphasis on clean code, edge-case handling, and algorithmic depth — Hard-tier DP, advanced graph algorithms, and precise complexity analysis are expected more than at most companies.
- **High-yield chapters:** Ch. 10 (DP — the deepest problems), Ch. 8 (Graphs — including Dijkstra/Union-Find), Ch. 9 (Backtracking — N-Queens/Sudoku-tier).

### 15.3 Microsoft
- **Format:** 4-5 rounds, generally more collaborative/conversational tone than Google/Amazon; a design-thinking round is common even at lower experience levels.
- **DSA weight:** Medium-tier overall, strong emphasis on Linked Lists, Trees, and clean OOP-style code — reflects their broader platform/enterprise software emphasis.
- **High-yield chapters:** Ch. 3 (Linked Lists), Ch. 6 (Trees), Ch. 14 (Design).

### 15.4 Meta (Facebook)
- **Format:** famously fast-paced — expect to solve 2 problems in 35-45 minutes, optimal solution expected quickly.
- **DSA weight:** heavy on arrays/strings/hashmap speed-solving, plus graph and tree problems; a behavioral round ("Jedi round") assesses culture fit separately.
- **High-yield chapters:** Ch. 1 (Arrays/Hashing — speed matters most here), Ch. 6 (Trees), Ch. 8 (Graphs).

### 15.5 Indian Product Companies (Flipkart, Swiggy, Zomato, PhonePe, etc.)
- **Format:** similar structure to FAANG but often 3-4 rounds instead of 5, sometimes combines DSA with a light system-design or SQL round even at 0-2 YOE for backend roles.
- **DSA weight:** Medium-tier — practical, product-flavored problems (rate limiters, scheduling, inventory-style array/DP problems) over pure theoretical Hard-tier puzzles.
- **Relevant to you specifically:** given your Laravel/FastAPI background, expect these companies to weight practical backend + SQL knowledge alongside DSA more than pure-algorithm-only companies would.

### 15.6 Service-Based Companies (TCS, Infosys, Wipro, Cognizant, Accenture)
- **Format:** aptitude test first (biggest filter) → 1-2 Easy-Medium coding problems → technical interview leaning on resume/fundamentals over live Hard coding.
- **DSA weight:** light — Chapters 1-6 (Arrays through Trees) at Easy-Medium level covers the overwhelming majority of what's actually asked. Backtracking/advanced DP/advanced graphs (Ch. 9, 10-Hard-tier, 8-Hard-tier) are rarely tested here.
- **Bigger lever for these companies:** the Aptitude section of your existing prep material matters more than deep DSA grinding.

### 15.7 NVIDIA / AI-Silicon Companies
- **Format:** combine DSA with deep ML/systems fundamentals; some rounds are pure ML theory (optimization, memory, kernels) while others are classic coding.
- **DSA weight:** Medium — arrays, matrices, and bit-manipulation flavored by CUDA/hardware thinking; expect questions about memory layout, parallelism, and numerical stability.
- **Preparation tip:** pair each DSA solution with "how would this parallelize / how much memory" — showing hardware-awareness is the differentiator.

### 15.8 Apple / Hardware + Software House
- **Format:** 4-6 rounds, mix of algorithm rounds and architecture/behavioral; strong product-thinking emphasis.
- **DSA weight:** Medium — trees, linked lists, graphs (dependency/ordering), and clean object-oriented code; concurrency questions are common given OS/framework work.
- **High-yield chapters:** Ch. 3 (Linked Lists), Ch. 6 (Trees), Ch. 14 (Design), plus the Python concurrency Q&A.

### 15.9 OpenAI / Anthropic / Frontier AI Startups
- **Format:** problem-solving + ML fundamentals + a systems/tooling round; generally smaller loop, extremely fast-paced, and interviewers often look for "research-flavored thinking."
- **DSA weight:** Medium-Heavy on graphs/DP and on reasoning about trade-offs; expect questions that map DSA to attention/transformer internals or agent orchestration.
- **Preparation tip:** be able to trace an algorithm, discuss complexity precisely, and connect it to how models/agents actually run. Knowing LangGraph/retrieval internals is a strong signal.

### 15.10 AI Product Startups (RAG, agents, SaaS applied AI)
- **Format:** practical build-flavored loop — a take-home or live-coding where you wire a small system (FastAPI + vector store) and explain design choices; DSA is a filter, not the focus.
- **DSA weight:** Light-Medium — arrays, hashmaps, BFS/DFS sufficient; what matters most is shipping a working end-to-end slice (API + retrieval + eval).
- **Relevant to you:** your FastAPI + RAG + agent project portfolio is exactly the evidence these teams want — emphasize system design and production-rag spec in interviews.

---

## Playbook Summary Grid

| Company | Rounds | DSA Weight | Top Chapters | X-Factor |
|---------|--------|-----------|--------------|----------|
| Amazon | 4-5 + Bar Raiser | Medium | 1, 7, 8 | Leadership Principles (STAR) |
| Google | 4-5 | Heavy | 10, 8, 9 | Edge cases + complexity |
| Microsoft | 4-5 | Medium | 3, 6, 14 | Clean OOP + collaboration |
| Meta | Fast (2 prob) | Heavy (speed) | 1, 6, 8 | Speed to optimal |
| Indian Product | 3-4 | Medium | 1, 11, product | Practical + SQL |
| Service | Aptitude-first | Light | 1-6 Easy | Aptitude + fundamentals |
| NVIDIA | Mixed | Medium | matrices, bit-manip | Hardware awareness |
| Apple | 4-6 | Medium | 3, 6, 14 | Concurrency + design |
| Frontier AI | Small fast loop | Medium-Heavy | 8, 10 | Research-flavored thinking |
| AI Startup | Build-heavy | Light-Medium | 1, 8 + RAG | Shipping end-to-end |

---

## Focused Weekly Grind (14 days)
```
Week A — Product/Service targets (Flipkart, Swiggy, TCS, Infosys):
Day 1-2: Arrays/Sliding Window (Ch 1) + 10 problems
Day 3:   Hashing + 5 problems
Day 4-5: Linked Lists + Trees (Ch 3, 6) + 8 problems
Day 6:   BFS/DFS grids (Ch 8) + 5 problems
Day 7:   Full mock (45 min, 2 problems)

Week B — FAANG/AI targets (Google, Amazon, Meta, NVIDIA, frontier):
Day 1-2: DP warm-up + 8 medium/hard (Ch 10)
Day 3:   Graphs — Dijkstra, Union-Find, topo (Ch 8)
Day 4:   Backtracking — N-Queens, Subsets, Permutations (Ch 9)
Day 5:   Heaps + Greedy (Ch 7, 12)
Day 6:   Mixed mock — 2 rounds with a STAR behavioral clean-up
Day 7:   Timed full loop simulation (3 problems, 40 min each)
```

---

## Problem-Selection Map (target 300 total)
```
Arrays/Hash/Sliding Window: 60   (every company)
Linked Lists: 30               (Microsoft, Apple)
Trees: 35                      (all except pure service)
Heaps: 15                      (Amazon, Meta)
Graphs/BFS/DFS: 40             (Google, Meta, Amazon)
DP: 35                         (Google, frontier)
Backtracking: 20               (Google, Meta)
Greedy: 15                     (Meta, Amazon)
Bit manipulation: 15           (NVIDIA)
System design problems: 25     (Microsoft, product, startups)
Mixed/company-tagged mocks: 10 (final two weeks)
```

---

## Company-Tagged Starter Problem Lists

### Amazon-style
- Two Sum / 3Sum, Sliding Window Maximum, Rotting Oranges, Number of Islands, K Closest Points to Origin, Course Schedule.

### Google-style
- Burst Balloons, Edit Distance, Alien Dictionary, Word Ladder, N-Queens, Median of Two Sorted Arrays, Sudoku Solver.

### Microsoft-style
- Merge Two Sorted Lists, LRU Cache, Validate BST, Binary Tree Zigzag, Design Twitter, Implement a Queue using Stacks.

### Meta-style
- Longest Substring Without Repeating, Group Anagrams, Kth Largest Element, Validate BST, Clone Graph, Binary Tree Right Side View.

### India Product-style
- Rate Limiter design, Design a Parking Lot, Min Stack, Implement Cruise/Inventory system, Stock Buy-Sell.

### AI/Frontier-style
- Implement a simple RAG retriever, tokenize/bpe, top-k sampling, attention warm-start, graph traversal for agent dependency ordering.

---

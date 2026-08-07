## Part 0: The Interview Landscape (Read This First)

### 0.1 Two Very Different Interview Styles

**Product / Big Tech style (Amazon, Google, Microsoft, Flipkart, Adobe, Uber, etc.):**
- 2-4 rounds, 1-2 problems per round, 45 min each
- Medium difficulty most common, some Hard at senior product companies
- You're expected to: clarify requirements, state brute force, optimize, code cleanly, test with edge cases, discuss complexity — **all out loud**
- Amazon specifically pairs DSA rounds with **Leadership Principles (behavioral)** questions — expect at least one round entirely behavioral, and even DSA rounds may end with 1-2 LP questions.
- System design appears starting ~2+ YOE at most companies, occasionally asked in lightweight form even at 0-2 YOE for backend-heavy roles.

**Service-based / mass recruitment style (TCS, Infosys, Wipro, Cognizant, Accenture, Capgemini):**
- Aptitude test first (the real filter — see the Aptitude section of your existing prep)
- Coding round: usually 1-2 EASY-MEDIUM problems, sometimes on a proprietary platform, sometimes pseudocode-based
- Technical interview leans heavily on your resume/projects + basic CS fundamentals (OOP, DBMS, basic DSA concepts) rather than live hard coding
- **Implication for prep:** the "quick-fire" problems in this book (Easy/Medium tier) are what actually gets asked here — don't over-invest in Hard-tier grinding if this is your primary target.

**Startups / mid-size product companies:**
- Highly variable — some mimic FAANG-style closely, others are much more practical/take-home-assignment based, sometimes explicitly testing skills close to the actual job (e.g., a backend-heavy startup may ask more SQL/API design than pure algorithmic puzzles).
- Given your Laravel/FastAPI background, expect a real chance of "build a small feature" style rounds alongside or instead of pure DSA.

### 0.2 The Universal Approach — Use This On Every Single Problem

1. **Restate the problem** in your own words.
2. **Ask clarifying questions**: input size? duplicates? negative numbers? empty input? sorted or not?
3. **State a brute force approach out loud first**, with its complexity — never jump straight to optimal silently.
4. **Identify the pattern** — match it to one of the 16 chapters below.
5. **Propose the optimized approach + complexity, get interviewer buy-in**, THEN code.
6. **Code it, narrating your logic.**
7. **Test**: trace through a normal case, then an edge case (empty, single element, all duplicates).
8. **State final time/space complexity.**

### 0.3 Master Pattern-Recognition Table

| Signal in the problem statement | Pattern (chapter) |
|---|---|
| "sorted array" | Binary Search, or Two Pointers |
| "subarray/substring" + longest/shortest/max/min | Sliding Window |
| "range sum" / repeated range queries | Prefix Sum |
| all pairs / combinations / subsets / permutations | Backtracking |
| "top K" / "kth largest/smallest" | Heap |
| "count ways" / "min or max cost to reach X" | Dynamic Programming |
| connected components / shortest path / islands | Graph (BFS/DFS/Union-Find/Dijkstra) |
| "next greater/smaller element" | Monotonic Stack |
| prefix search / autocomplete / "starts with" | Trie |
| in-place + O(1) space on arrays | Two Pointers / Bit tricks |
| numbers appearing twice except one | XOR (Bit Manipulation) |
| stream of data / continuously arriving values | Heap, or a design structure |
| matrix/grid traversal | Graph BFS/DFS on grid |
| scheduling / intervals | Sort + Greedy, or Heap |
| linked structure manipulation | Linked List (often two-pointer variant: fast/slow) |
| design a cache/data structure with specific complexity | Design chapter (hashmap + supporting structure) |

---

## Chapter 15: Company-Specific Playbooks

### 15.1 Amazon

**Round structure (4-5 rounds):**
- 2 coding rounds (DSA): 2 problems per round, 35-45 minutes each
- 1 System Design round (for SDE II+)
- 1 Behavioral round (may be mixed into coding rounds)
- 1 "Bar Raiser" round: senior interviewer who can veto the hiring decision; combines coding + behavioral

**DSA focus:**
- Medium-tier heavy: arrays/strings, trees, graphs (especially BFS/grid problems reflecting their logistics domain), heaps (scheduling-flavored).
- Backtracking and heavy DP less common than at Google.
- Expect leadership principle questions embedded in coding rounds — "Tell me about a time you showed Customer Obsession" in the middle of a coding problem.

**Pattern priorities for Amazon:**
1. Arrays/Sliding Window (Ch. 1) — highest yield, every round
2. Trees/BFS (Ch. 6, 8) — grid BFS reflects logistics domain
3. Heaps (Ch. 7) — scheduling and priority problems
4. Graphs (Ch. 8) — connected components, topological sort
5. Design (Ch. 14) — LRU Cache, rate limiter, system design

**Difficulty distribution:** 70% Medium, 20% Easy, 10% Hard. Amazon values clean code and correct edge-case handling over algorithmic complexity.

**STAR stories to prepare:** Customer Obsession, Ownership, Bias for Action, Dive Deep, Deliver Results, Learn and Be Curious, Hire and Develop the Best.

---

### 15.2 Google

**Round structure (4-5 rounds):**
- 4-5 coding rounds, 45 minutes each
- No fixed behavioral round — "Googleyness" assessed throughout
- Each round: 1-2 problems, expected to think out loud

**DSA focus:**
- Heaviest emphasis on clean code, edge-case handling, and algorithmic depth.
- Hard-tier DP, advanced graph algorithms, and precise complexity analysis are expected more than at most companies.
- "Can you optimize further?" is the standard follow-up — always have a backup plan.

**Pattern priorities for Google:**
1. Dynamic Programming (Ch. 10) — the deepest problems, most differentiating
2. Graphs (Ch. 8) — Dijkstra, Union-Find, topological sort, cycle detection
3. Backtracking (Ch. 9) — N-Queens, Sudoku Solver, combination problems
4. Binary Search (Ch. 5) — search spaces, not just sorted arrays
5. Trees (Ch. 6) — BST, serialization, LCA

**Difficulty distribution:** 50% Medium, 30% Hard, 20% Easy. Google expects optimal solutions and will push you on complexity analysis until you're precise.

**What separates candidates at Google:** ability to state the recurrence relation out loud for DP problems, handle all edge cases without prompting, and prove correctness of greedy solutions.

---

### 15.3 Microsoft

**Round structure (4-5 rounds):**
- 4-5 rounds, generally more collaborative/conversational tone than Google/Amazon
- Design-thinking round common even at lower experience levels
- May include a debugging/code review round

**DSA focus:**
- Medium-tier overall, strong emphasis on Linked Lists, Trees, and clean OOP-style code.
- Reflects their broader platform/enterprise software emphasis.
- Questions often have a "design this data structure" flavor.

**Pattern priorities for Microsoft:**
1. Linked Lists (Ch. 3) — merge, reverse, cycle detection
2. Trees/BST (Ch. 6) — validation, serialization, traversal
3. Design (Ch. 14) — LRU Cache, Min Stack, Stack-based designs
4. Strings (Ch. 2) — pattern matching, manipulation
5. Stacks/Queues (Ch. 4) — monotonic stack, valid parentheses

**Difficulty distribution:** 60% Medium, 30% Easy, 10% Hard. Microsoft values clean, readable code and clear communication over algorithmic trickery.

**What separates candidates at Microsoft:** OOP thinking, clean class design, explaining trade-offs between data structures, and collaborative problem-solving.

---

### 15.4 Meta (Facebook)

**Round structure (3-4 rounds):**
- Famous fast-paced — expect to solve 2 problems in 35-45 minutes
- Optimal solution expected quickly
- 1 behavioral "Jedi round" assesses culture fit separately

**DSA focus:**
- Heavy on arrays/strings/hashmap speed-solving, plus graph and tree problems.
- Speed matters most — if you're slow on Easy/Medium, you won't finish.
- Standard library usage (Counter, defaultdict, deque) is expected, not just allowed.

**Pattern priorities for Meta:**
1. Arrays/Hashing (Ch. 1) — speed matters most here
2. Trees (Ch. 6) — right side view, level order, BST
3. Graphs (Ch. 8) — clone graph, number of islands, course schedule
4. Linked Lists (Ch. 3) — merge, add two numbers
5. Heaps (Ch. 7) — kth largest, merge k sorted

**Difficulty distribution:** 60% Medium, 25% Easy, 15% Hard. Meta expects you to solve 2 Medium problems in 45 minutes — practice under time pressure.

**What separates candidates at Meta:** speed to optimal solution, clean use of Python standard library, and handling the second problem without panicking.

---

### 15.5 NVIDIA / AI-Silicon Companies

**Round structure (4-5 rounds):**
- Combine DSA with deep ML/systems fundamentals
- Some rounds are pure ML theory (optimization, memory, kernels)
- Other rounds are classic coding with hardware-awareness questions

**DSA focus:**
- Medium — arrays, matrices, and bit-manipulation flavored by CUDA/hardware thinking.
- Expect questions about memory layout, parallelism, and numerical stability.
- Bit manipulation and matrix problems are over-represented compared to other companies.

**Pattern priorities for NVIDIA:**
1. Bit Manipulation (Ch. 13) — hardware-aware thinking
2. Matrix/Array problems — row-major vs column-major, cache-friendly access
3. Graphs (Ch. 8) — parallel BFS, dependency graphs
4. Dynamic Programming (Ch. 10) — optimization problems with resource constraints
5. Design (Ch. 14) — memory-efficient data structures

**Preparation tip:** pair each DSA solution with "how would this parallelize / how much memory" — showing hardware-awareness is the differentiator. "This BFS uses O(V) memory for the visited set; in a GPU kernel, I'd use a bitmask for coalesced memory access."

---

### 15.6 Apple

**Round structure (4-6 rounds):**
- Mix of algorithm rounds and architecture/behavioral
- Strong product-thinking emphasis
- May include a "design an API" or "design a feature" round

**DSA focus:**
- Medium — trees, linked lists, graphs (dependency/ordering), and clean object-oriented code.
- Concurrency questions are common given OS/framework work.
- Emphasis on code that could actually ship — no clever hacks.

**Pattern priorities for Apple:**
1. Linked Lists (Ch. 3) — merge, reorder, LRU patterns
2. Trees (Ch. 6) — BST, balanced trees, serialization
3. Design (Ch. 14) — OOP-heavy designs, clean interfaces
4. Graphs (Ch. 8) — dependency resolution, topological sort
5. Strings (Ch. 2) — text processing, encoding

**Difficulty distribution:** 55% Medium, 30% Easy, 15% Hard. Apple values clean, maintainable code and user-facing design thinking.

---

### 15.7 OpenAI / Anthropic / Frontier AI Startups

**Round structure (3-4 rounds):**
- Problem-solving + ML fundamentals + a systems/tooling round
- Generally smaller loop, extremely fast-paced
- Interviewers often look for "research-flavored thinking"

**DSA focus:**
- Medium-Heavy on graphs/DP and on reasoning about trade-offs.
- Expect questions that map DSA to attention/transformer internals or agent orchestration.
- Knowing LangGraph/retrieval internals is a strong signal.

**Pattern priorities for Frontier AI:**
1. Graphs (Ch. 8) — agent dependency ordering, retrieval graphs
2. Dynamic Programming (Ch. 10) — attention mechanism reasoning, sequence alignment
3. Trees (Ch. 6) — parse trees, decision trees
4. Greedy (Ch. 11) — scheduling, resource allocation
5. Bit Manipulation (Ch. 13) — token encoding, embedding operations

**Preparation tip:** be able to trace an algorithm, discuss complexity precisely, and connect it to how models/agents actually run. "This topological sort is how LangGraph orders agent steps" is a strong signal.

---

### 15.8 AI Product Startups (RAG, agents, SaaS applied AI)

**Round structure (2-3 rounds):**
- Practical build-flavored loop — a take-home or live-coding where you wire a small system
- FastAPI + vector store + explain design choices
- DSA is a filter, not the focus

**DSA focus:**
- Light-Medium — arrays, hashmaps, BFS/DFS sufficient.
- What matters most is shipping a working end-to-end slice (API + retrieval + eval).
- Expect system design questions about vector databases, chunking strategies, and evaluation.

**Pattern priorities for AI Startups:**
1. Arrays/Hashing (Ch. 1) — basic filtering and aggregation
2. Graphs (Ch. 8) — knowledge graphs, document relationships
3. Trees (Ch. 6) — hierarchical data, nested documents
4. Design (Ch. 14) — API design, data flow
5. Greedy (Ch. 11) — scheduling, resource allocation

**What to emphasize:** your FastAPI + RAG + agent project portfolio is exactly the evidence these teams want. Emphasize system design and production RAG specs in interviews.

---

### 15.9 Indian Product Companies (Flipkart, Swiggy, Zomato, PhonePe)

**Round structure (3-4 rounds):**
- Similar structure to FAANG but fewer rounds
- Sometimes combines DSA with a light system-design or SQL round
- Even at 0-2 YOE for backend roles, expect practical questions

**DSA focus:**
- Medium-tier — practical, product-flavored problems (rate limiters, scheduling, inventory-style array/DP problems) over pure theoretical Hard-tier puzzles.
- SQL knowledge is a significant bonus.
- System design at lower experience levels than FAANG.

**Pattern priorities for Indian Product:**
1. Arrays/Sliding Window (Ch. 1) — rate limiters, inventory
2. Trees (Ch. 6) — BST, hierarchical data
3. Graphs (Ch. 8) — delivery route optimization, social graphs
4. Heaps (Ch. 7) — priority scheduling, top-k
5. Design (Ch. 14) — LRU Cache, API design

---

### 15.10 Service-Based Companies (TCS, Infosys, Wipro, Cognizant, Accenture)

**Round structure:**
- Aptitude test first (biggest filter)
- 1-2 Easy-Medium coding problems
- Technical interview leaning on resume/fundamentals over live Hard coding

**DSA focus:**
- Light — Chapters 1-6 (Arrays through Trees) at Easy-Medium level covers the overwhelming majority of what's actually asked.
- Backtracking/advanced DP/advanced graphs (Ch. 9, 10-Hard-tier, 8-Hard-tier) are rarely tested here.
- Aptitude section matters more than deep DSA grinding.

**Pattern priorities for Service-Based:**
1. Arrays/Strings (Ch. 1, 2) — most common, Easy-Medium
2. Linked Lists (Ch. 3) — basic operations
3. Stacks/Queues (Ch. 4) — parentheses, basic patterns
4. Binary Search (Ch. 5) — simple search
5. Trees (Ch. 6) — traversal, basic BST operations

---

### Playbook Summary Grid

| Company | Rounds | DSA Weight | Top Chapters | X-Factor |
|---------|--------|-----------|--------------|----------|
| Amazon | 4-5 + Bar Raiser | Medium | 1, 7, 8 | Leadership Principles (STAR) |
| Google | 4-5 | Heavy | 10, 8, 9 | Edge cases + complexity |
| Microsoft | 4-5 | Medium | 3, 6, 14 | Clean OOP + collaboration |
| Meta | Fast (2 prob) | Heavy (speed) | 1, 6, 8 | Speed to optimal |
| NVIDIA | Mixed | Medium | bit-manip, matrices | Hardware awareness |
| Apple | 4-6 | Medium | 3, 6, 14 | Concurrency + design |
| Frontier AI | Small fast loop | Medium-Heavy | 8, 10 | Research-flavored thinking |
| AI Startup | Build-heavy | Light-Medium | 1, 8 + RAG | Shipping end-to-end |
| Indian Product | 3-4 | Medium | 1, 11, product | Practical + SQL |
| Service | Aptitude-first | Light | 1-6 Easy | Aptitude + fundamentals |

---

### Problem-Selection Map (target 300 total)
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

### Company-Tagged Starter Problem Lists

**Amazon-style:**
- Two Sum / 3Sum, Sliding Window Maximum, Rotting Oranges, Number of Islands, K Closest Points to Origin, Course Schedule, Min Stack, LRU Cache, Merge K Sorted Lists.

**Google-style:**
- Burst Balloons, Edit Distance, Alien Dictionary, Word Ladder, N-Queens, Median of Two Sorted Arrays, Sudoku Solver, Word Search II, Meeting Rooms II.

**Microsoft-style:**
- Merge Two Sorted Lists, LRU Cache, Validate BST, Binary Tree Zigzag, Design Twitter, Implement a Queue using Stacks, Min Stack, Clone Graph.

**Meta-style:**
- Longest Substring Without Repeating, Group Anagrams, Kth Largest Element, Validate BST, Clone Graph, Binary Tree Right Side View, Product of Array Except Self.

**AI/Frontier-style:**
- Implement a simple RAG retriever, tokenize/BPE, top-k sampling, attention warm-start, graph traversal for agent dependency ordering, edit distance for string alignment.

---

### 14-Day Grind Plan

```
Week A — Product/Service targets (Flipkart, Swiggy, TCS, Infosys):
Day 1-2: Arrays/Sliding Window (Ch 1) + 10 problems
Day 3:   Hashing + 5 problems
Day 4-5: Linked Lists + Trees (Ch 3, 6) + 8 problems
Day 6:   BFS/DFS grids (Ch 8) + 5 problems
Day 7:   Full mock (45 min, 2 problems)

Week B — FAANG/AI targets (Google, Amazon, Meta, NVIDIA, frontier):
Day 8:   DP warm-up + 4 medium/hard (Ch 10)
Day 9:   DP continued + 4 medium/hard (Ch 10)
Day 10:  Graphs — Dijkstra, Union-Find, topo (Ch 8) + 5 problems
Day 11:  Backtracking — N-Queens, Subsets, Permutations (Ch 9) + 4 problems
Day 12:  Heaps + Greedy (Ch 7, 11) + 5 problems
Day 13:  Mixed mock — 2 rounds with a STAR behavioral clean-up
Day 14:  Timed full loop simulation (3 problems, 40 min each) + review mistakes
```

**Daily routine during the 14-day grind:**
1. Morning (2 hours): Solve 3-4 problems from the day's focus area.
2. Afternoon (1 hour): Review solutions, note patterns, write down mistakes.
3. Evening (30 min): Quick-fire review of the pattern cheat sheet for the day's chapter.
4. Before bed: Write 1 STAR story related to Amazon/Microsoft behavioral questions.

---

### How Strategy Changes by Company Type

**Large-scale FAANG (Google, Amazon, Meta):**
- Deep DSA prep, Hard-tier problems, precise complexity analysis.
- Practice explaining your approach out loud before coding.
- Prepare behavioral stories (STAR format) for Amazon/Microsoft.

**AI/Frontier (OpenAI, Anthropic, AI startups):**
- Connect DSA to ML concepts (attention = dot product, tokenization = string processing).
- Be ready to discuss system architecture for AI systems.
- Show research thinking: "What would happen if we changed this assumption?"

**Indian Product (Flipkart, Swiggy, PhonePe):**
- Practical problems + SQL + system design.
- Emphasize real-world experience with FastAPI/Laravel/Django.
- Be ready for database schema design questions.

**Service-Based (TCS, Infosys, Accenture):**
- Focus on aptitude + Easy-Medium coding.
- Brush up resume projects thoroughly.
- Be ready for "explain your project" deep dives.

---

### Company Interview Comparison Table

| Company | Typical Coding Round Count | Typical DSA Problem Difficulty | Behavioral Weighting | Trick Up Sleeve |
|---|---|---|---|---|
| Amazon | 2 | Medium | High (STAR) | Bar Raiser veto |
| Google | 4-5 | Medium-Hard | Moderate | Precise complexity analysis |
| Microsoft | 3-4 | Medium | Moderate | Collaboration, design thinking |
| Meta | 2 | Medium (fast) | Low-Medium | Speed to optimal |
| NVIDIA | 2-3 | Medium | Low | Hardware awareness |
| Apple | 3-4 | Medium | Moderate | Concurrency + product thinking |
| OpenAI | 2-3 | Medium-Hard | Low | ML mapping of DSA |
| Anthropic | 2-3 | Medium-Hard | Low | Research thinking |
| AI Startup | 1-2 | Easy-Medium | High | Shipping end-to-end |

**A note on AI startups and frontier labs:**
- DSA is often a data point, not the decision. The final decision usually hinges on building/scaling systems.
- But you still need to clear the DSA bar — weak DSA signals poor algorithmic thinking even if the startup doesn't run heavy DSA rounds.
- At frontier AI labs, expect at least one problem that connects DSA to ML concepts (vectors, embeddings, attention, agents).

### Pre-Interview Checklist

- [ ] Solved 10+ problems from the target company's high-yield chapters
- [ ] Practiced 2+ timed mocks (45 min each, spoken out loud)
- [ ] Prepared 3+ STAR stories for behavioral questions
- [ ] Reviewed the pattern cheat sheet for top 3 chapters
- [ ] Know time/space complexity for all solutions in your target chapters
- [ ] Have a go-to strategy for "I'm stuck" moments (see Ch. 16)

### Company-Specific Difficulty Expectations

**What "Medium" means varies by company:**
- At Google, "Medium" often means a problem with a tricky optimization or non-obvious insight. Don't be surprised if a "Medium" takes 30+ minutes.
- At Meta, "Medium" means you should solve it in 15-20 minutes. If you're slower, you won't finish both problems.
- At Amazon, "Medium" means clean implementation with correct edge cases. The algorithm itself is usually straightforward.
- At Microsoft, "Medium" means OOP-friendly, readable code. The interviewer values your thought process over raw speed.
- At service companies, "Medium" often means Easy-to-Medium. Focus on correctness over optimization.

**How to adapt your approach by company:**

| Company | Prioritize | Can Skip |
|---|---|---|
| Google | Algorithmic depth, edge cases, complexity analysis | Speed |
| Amazon | Clean code, edge cases, behavioral stories | Advanced algorithms |
| Meta | Speed to optimal, standard library usage | Verbose explanations |
| Microsoft | OOP design, collaboration, clean code | Hard-tier problems |
| NVIDIA | Hardware awareness, bit manipulation | Pure algorithm puzzles |
| AI Startups | System design, end-to-end shipping | Advanced DSA |
| Service | Aptitude, fundamentals, resume knowledge | Hard DSA |

### Interview Day Logistics

**Before the interview:**
- Print or save the job description — reference it to tailor your examples.
- Bring a notebook for sketching during system design or behavioral rounds.
- Test your coding environment (if virtual) — IDE, microphone, screen sharing.
- Prepare 3 questions to ask the interviewer about the team/product.

**During behavioral rounds (STAR format):**
- **Situation:** Set the context in 2-3 sentences. What was the project? What was the challenge?
- **Task:** What was YOUR specific responsibility? Not the team's — yours.
- **Action:** What did YOU do? Be specific. "I refactored the cache layer to use Redis" beats "I improved performance."
- **Result:** Quantify if possible. "Reduced p99 latency by 40%" is stronger than "made it faster."

**During coding rounds:**
- Arrive 5 minutes early (or be ready 5 minutes early for virtual).
- Listen carefully to the problem — take notes on a whiteboard or scratch paper.
- Ask 2-3 clarifying questions before starting.
- State your approach in 2-3 sentences before writing code.
- Narrate as you code — every line should have a verbal explanation.
- Test your code with at least 1 normal case and 1 edge case.
- If you finish early, discuss optimizations or alternative approaches.

**After the interview:**
- Send a thank-you email within 24 hours.
- Write down what you remember about each problem (for post-interview reflection).
- Don't stress about results between rounds — focus on the next one.

# DSA Interview Q&A

## Q1: How do you quickly analyze time complexity in an interview?
**A**: Follow this mental checklist: single loop over n is O(n), nested independent loops are O(n^2), divide-in-half each step is O(log n), recursion with branching factor b and depth d is O(b^d), DP memoization is O(states x transitions), BFS/DFS on a graph is O(V + E), sorting is O(n log n). Drop constants and lower-order terms. Always say "worst-case" explicitly: "This is O(n^2) worst-case but O(n) average."

## Q2: Walk through your approach to solving a DP problem.
**A**: Use the 5-step framework: (1) Define state: what does dp[i] represent? (2) Find recurrence: how does dp[i] relate to smaller subproblems? (3) Base cases: what are the simplest inputs? (4) Order: top-down (memoization) or bottom-up (tabulation)? (5) Space optimization: can you reduce O(n) to O(1)? Red flags suggesting DP: "maximum/minimum" with choices, "number of ways to...", overlapping subproblems + optimal substructure. Start with recursion, add memoization, then convert to bottom-up.

## Q3: When should you use DFS vs BFS?
**A**: DFS uses a stack (or recursion) and explores deep first; BFS uses a queue and explores level by level. Use DFS for: path existence, cycle detection, topological sort, exploring all possibilities (backtracking). Use BFS for: shortest path in unweighted graphs, level-order traversal, finding closest node. DFS uses O(h) space (h = height); BFS uses O(w) (w = max width). For trees, DFS is usually simpler; for graphs with cycles, always track visited nodes.

## Q4: How do you decide which DSA pattern applies to a given problem?
**A**: Match keywords: contiguous subarray/substring with max/min and fixed/variable window -> Sliding Window. Sorted input, find pair/triplet, compare from ends -> Two Pointers. Shortest path, level-order, unweighted graph -> BFS. Permutations, subsets, constraints -> Backtracking. Optimal substructure + overlapping subproblems -> DP. "Top k", "kth largest" -> Heap. Prefix search, autocomplete -> Trie. Nearest greater/smaller -> Monotonic Stack. Scan for sorted input first, then contiguous subarray, then subsets, then max/min with choices.

## Q5: Compare arrays vs linked lists.
**A**: Arrays store elements contiguously in memory. Access by index is O(1). Insert/delete in the middle is O(n) due to shifting. Cache-friendly due to spatial locality. Linked lists store nodes scattered in memory with pointers. Access by index is O(n). Insert/delete at a known position is O(1) (just pointer rewiring). Not cache-friendly. Use arrays when you need random access and know the size; use linked lists when you do frequent insertions/deletions at arbitrary positions (e.g., LRU cache).

## Q6: What is the difference between a HashMap and a TreeMap?
**A**: HashMap (hash table) provides O(1) average-case lookup, insert, and delete by hashing keys. It does not maintain order. TreeMap (balanced BST, usually Red-Black) provides O(log n) operations but keeps keys sorted. Use HashMap for fast lookups with no ordering requirement. Use TreeMap when you need ordered iteration, range queries (floorKey, ceilingKey), or sorted traversal. In Python, dict is a HashMap; there is no built-in TreeMap (use sortedcontainers.SortedDict).

## Q7: Explain the sliding window technique with an example.
**A**: Sliding window maintains a window (subarray/substring) that expands or contracts as you iterate. Fixed window: window size is constant (e.g., max sum of k elements). Variable window: expand right until constraint is violated, then contract left. Example -- maximum sum subarray of size k: maintain sum of current window, slide right by subtracting left element and adding right element, track max. Time O(n). Space O(1).

## Q8: When should you use recursion vs iteration?
**A**: Recursion is natural for tree traversals, divide-and-conquer (mergesort), backtracking, and problems with recursive structure. Iteration is better when: the recursion depth could exceed stack limits (n > 10^4), you need O(1) space (iterative DP), or you want to avoid function call overhead. Convert tail recursion to iteration when the language does not optimize tail calls (Python). Always consider: is the problem naturally recursive? If yes, start with recursion, then optimize.

## Q9: Compare sorting algorithms and when to use each.
**A**: Quicksort: O(n log n) average, O(n^2) worst, in-place, not stable -- general purpose. Mergesort: O(n log n) guaranteed, O(n) space, stable -- when you need stability or guaranteed performance. Heapsort: O(n log n) guaranteed, in-place, not stable -- when memory is constrained. Timsort (Python's sorted): O(n log n), stable, optimized for real-world partially sorted data. Insertion sort: O(n^2) but O(n) on nearly sorted data -- small arrays (n < 50). Radix/counting sort: O(nk) -- when input is integers in a known range.

## Q10: What is a heap and when do you use it?
**A**: A heap (priority queue) is a complete binary tree where the parent is always >= (max-heap) or <= (min-heap) its children. Insert and extract-min/max are O(log n); peek is O(1). Use heaps for: top-K problems (maintain a heap of size K), median of a stream (two heaps), Dijkstra's shortest path (min-heap for frontier), task scheduling (priority-based). Python's heapq module provides a min-heap; negate values for max-heap behavior.

## Q11: What is a trie and when is it useful?
**A**: A trie (prefix tree) stores strings character by character in a tree structure. Each node represents a character, and paths from root to leaf form complete words. Lookup, insert, and delete are O(m) where m is the word length (independent of how many words are stored). Use tries for: autocomplete, spell checkers, prefix search, word games (Boggle), IP routing (longest prefix match). Space-optimized with compressed tries (radix trees).

## Q12: Explain dynamic programming vs greedy algorithms.
**A**: Greedy makes the locally optimal choice at each step and hopes for a global optimum. It works when the problem has greedy choice property + optimal substructure (e.g., activity selection, Huffman coding). DP explores all choices and picks the best combination, storing subproblem results. DP is correct for problems where greedy fails (e.g., 0/1 knapsack, coin change with arbitrary denominations). DP is slower but always correct. Greedy is O(n) or O(n log n); DP is often O(n^2) or O(n*w).

## Q13: What is backtracking and how does it differ from DFS?
**A**: Backtracking is DFS with undo: explore a path, and if it leads to a dead end, undo the last choice and try the next option. It systematically explores all candidate solutions and prunes branches that cannot lead to a valid solution. DFS is a traversal strategy; backtracking is a problem-solving paradigm built on DFS. Examples: N-Queens (place queen, check conflicts, backtrack if invalid), Sudoku solver, generating all permutations.

## Q14: How do you find the shortest path in a weighted graph?
**A**: Dijkstra's algorithm for non-negative weights: O(E log V) with a min-heap. It greedily relaxes edges from the closest unvisited node. Bellman-Ford for graphs with negative weights: O(VE). It relaxes all edges V-1 times and detects negative cycles. Floyd-Warshall for all-pairs shortest path: O(V^3). Use Dijkstra for single-source non-negative (most interviews), Bellman-Ford when negative edges exist, BFS for unweighted graphs (O(V+E)).

## Q15: What are common string problems and techniques?
**A**: Key techniques: two pointers (palindrome check, reverse words), sliding window (longest substring without repeats, minimum window substring), hash map (anagram grouping, frequency counting), trie (autocomplete, word search II), KMP/Rabin-Karp (pattern matching in O(n+m) instead of O(n*m)). Common problems: valid palindrome, longest palindromic substring (expand around center or DP), group anagrams (sorted key or character count), edit distance (DP), string-to-integer (careful edge cases).

## Q16: Explain the two pointers technique.
**A**: Two pointers use two indices moving through a data structure (usually sorted array) to find pairs or subarrays. Opposite ends: move left/right inward based on comparison (two sum sorted, container with most water). Same direction: slow/fast pointers (cycle detection in linked list, finding middle element). Time is usually O(n) because each pointer moves at most n steps. Works on sorted input or when you need to compare elements from both ends.

## Q17: What is a monotonic stack and when do you use it?
**A**: A monotonic stack maintains elements in increasing or decreasing order. Push elements; when the order is violated, pop and process. Used for: next greater element (O(n) instead of O(n^2)), daily temperatures, stock span problem, largest rectangle in histogram. The key insight: when you pop an element, the current element is its "next greater" (or smaller). Each element is pushed and popped at most once, giving O(n) total.

## Q18: How do you detect a cycle in a linked list?
**A**: Floyd's tortoise and hare algorithm: use two pointers, one moving one step and the other two steps. If they meet, a cycle exists. To find the cycle start: reset one pointer to head, then move both one step at a time -- they meet at the cycle start. Time O(n), space O(1). Alternative: use a hash set to store visited nodes, but that costs O(n) space.

## Q19: What is Union-Find and when do you use it?
**A**: Union-Find (Disjoint Set Union) tracks elements partitioned into non-overlapping sets. Supports two operations: find (which set does element x belong to?) and union (merge two sets). With path compression and union by rank, both operations are nearly O(1) amortized. Use for: cycle detection in undirected graphs, connected components, Kruskal's minimum spanning tree, percolation problems.

## Q20: Explain prefix sum and when it helps.
**A**: Prefix sum is a precomputed array where prefix[i] = sum of elements from 0 to i-1. Allows range sum queries in O(1) after O(n) preprocessing: sum(i..j) = prefix[j+1] - prefix[i]. Use for: subarray sum equals K (combine prefix sum with hash map), range update with difference array, 2D prefix sums for matrix queries. Example: to find subarrays with sum K, store prefix sums as hash map keys and count occurrences.

## Q21: What makes a hash table O(1) on average — and what are the tradeoffs?
A hash table stores entries in buckets determined by `hash(key) mod size`. Insert/lookup/delete are O(1) average assuming a good hash function and load factor below 0.75. Tradeoffs: (1) worst case degrades to O(n) if hash collisions cluster (insertion in one bucket), (2) order is not preserved, (3) hash functions cost time for large keys, (4) memory: table + rolling resizing, (5) hashable types only. Python dicts handle collisions via open addressing and rehash when the load factor crosses ~2/3. Interview answer: "O(1) average, O(n) worst case under adversarial keys or a pathological hash."

```python
# Python dict behavior — ordered, O(1) average
d = {}
for i in range(10):
    d[f"user_{i}"] = i
print(list(d))  # insertion order preserved
```

## Q22: Sorted arrays vs BST vs hash map for 3 common operations — the comparison table
| Operation | Sorted Array | Balanced BST | Hash Map |
|-----------|--------------|--------------|----------|
| Search | O(log n) | O(log n) | O(1) avg |
| Insert | O(n) (shift) | O(log n) | O(1) avg |
| Delete | O(n) (shift) | O(log n) | O(1) avg |
| Ordered iteration | O(n) | O(n) in-order | Not supported |
| Range query | O(k + log n) | O(k + log n) | Not supported |

Pick: hash map for pure lookups; BST for ordered data with insert/delete; sorted array for static data with binary search.

## Q23: How do you invert a binary tree, and what are the tree traversal variants?
Inverting a tree swaps left/right children at every node. Traversal variants: in-order (left, node, right — sorted for a BST), pre-order (node, left, right — used to serialize), post-order (left, right, node — used to delete), level-order (BFS, breadth-first). Interview tip: know the recursive and iterative versions; iterative in-order uses an explicit stack; level-order uses a queue.

```python
def invert_tree(root):
    if not root:
        return None
    root.left, root.right = root.right, root.left
    invert_tree(root.left)
    invert_tree(root.right)
    return root
```

## Q24: What are the common complexity traps in interview analysis?
1. Ignoring the recursion call stack — a recursive function over n calls the stack O(n) space even if the algorithm is O(1) auxiliary.
2. Counting string concatenation as O(1) — concatenating k strings of length n is O(k*n), not O(k).
3. Forgetting hash collisions worsen worst case — say "O(1) average, O(n) worst."
4. Treating `list.index()` / `in list` as O(1) — it is O(n).
5. Doubling an array via `+` in a loop is O(n^2) — `list.append` amortized O(1) is the fix.
6. Comparing with sorted input: sorting adds O(n log n) to everything after it.

```python
# Trap: string concatenation in a loop
def build(s, n):
    out = ""
    for _ in range(n):
        out += s          # O(n^2) — new string each iteration
    return out

# Fix: join (O(n))
def build_fast(s, n):
    return "".join(s for _ in range(n))
```

## Q25: BFS vs DFS space complexity — the trap most candidates miss
BFS uses O(w) space (w = max width of the tree/level of the frontier). For a balanced binary tree, w ≈ n/2 → BFS is O(n) space. DFS uses O(h) space (h = height). For a balanced tree, h = log n → O(log n) space. But for a skewed tree (like a linked list), h = n → DFS is O(n). The trap: saying "DFS is always O(log n)" is wrong — it is O(h), which depends on the tree shape. Also, in a graph, both need an O(V) visited set anyway.

## Q26: Binary search — the exact details that get you the job
Binary search works on a sorted array: compare the middle element, halve the search space each time. O(log n). Edge details interviewers punish: the loop condition must be `lo < hi` or `lo <= hi` consistently with how you move pointers; always move `lo = mid + 1` and `hi = mid - 1` (you already checked mid); compute `mid = lo + (hi - lo) // 2` to avoid overflow; check both `nums[l] == target` and `nums[h] == target` for insert-position variants. The three variants: exact match, lower bound (first >= target), upper bound (first > target).

```python
def lower_bound(nums, target):
    """First index where nums[i] >= target."""
    lo, hi = 0, len(nums)
    while lo < hi:
        mid = lo + (hi - lo) // 2
        if nums[mid] < target:
            lo = mid + 1
        else:
            hi = mid
    return lo

arr = [1, 3, 3, 5, 7, 9]
print(lower_bound(arr, 3))   # 1 — first 3
print(lower_bound(arr, 4))   # 3 — where 4 would be inserted
```

## Q27: Tree problems — the 3 reusable patterns
Every tree interview reduces to three patterns: (1) **traversal** (in-order/pre-order/post-order/level-order — know iterative versions), (2) **divide and conquer** (compute left answer, right answer, combine — height, diameter, max path sum), (3) **root-to-leaf path tracking** (backtrack with a path list, check at leaves — path sum, all paths, serialize).

```python
# Pattern 2: divide and conquer (diameter = longest path between any two nodes)
def diameter(root):
    best = 0
    def height(node):
        nonlocal best
        if not node:
            return 0
        l, r = height(node.left), height(node.right)
        best = max(best, l + r)   # combine
        return 1 + max(l, r)
    height(root)
    return best

# Pattern 3: path tracking
def has_path_sum(root, target):
    if not root:
        return False
    if not root.left and not root.right:   # at a leaf
        return target == root.val
    return (has_path_sum(root.left, target - root.val)
            or has_path_sum(root.right, target - root.val))
```

## Q28: Graph problems — adjacency list vs matrix, and the two search templates
Adjacency list: `{node: [neighbors]}` — O(V+E) space, iterate neighbors quickly; the default. Adjacency matrix: `VxV bool grid` — O(V^2) space, good for dense graphs and quick edge queries. BFS template: queue + visited + neighbor loop, processing level by level (record level for shortest path). DFS template: visited set + recursion (or explicit stack), exploring all paths (good for connectivity).

```python
from collections import deque

def bfs_shortest(graph, start, target):
    q = deque([(start, 0)])
    visited = {start}
    while q:
        node, dist = q.popleft()
        if node == target:
            return dist
        for neighbor in graph.get(node, []):
            if neighbor not in visited:
                visited.add(neighbor)
                q.append((neighbor, dist + 1))
    return -1
```

## Q29: How do you track top-K without sorting everything? The heap pattern
For "top K largest/smallest," maintain a heap of size K: min-heap of size K keeps the K largest (evict the smallest each insert, O(log K) per element). This is O(n log K) total vs O(n log n) for full sort, and uses O(K) memory — crucial for streams where you cannot store the whole dataset. Variants: two-heap for median of a stream (max-heap of the lower half, min-heap of the upper half, rebalance), and k-way merge (heap of the current head of each stream).

---

## Solve These: Practice Set (6 problems)

**Problem 1: Two Sum (Easy)**
Given an array of integers and a target, return indices of two numbers that add up to target. Each input has exactly one solution. Must be O(n) time.
**Approach:** Hash map — for each number, check if `target - num` exists in the map. O(n) time, O(n) space.
**Edge cases:** empty list (return []), duplicates, negative numbers, target sum near integer overflow.

**Problem 2: Maximum Subarray (Medium)**
Find the contiguous subarray with the largest sum.
**Approach:** Kadane's algorithm: maintain `current_sum = max(nums[i], current_sum + nums[i])`, track the global max. O(n) time, O(1) space.
**Edge cases:** all-negative array (the answer is the largest single element), single-element array.

**Problem 3: Validate BST (Medium)**
Check if a binary tree is a valid BST.
**Approach:** Pass (min, max) bounds down recursively; every node must lie within bounds. Alternative: in-order traversal must be strictly increasing. O(n) time, O(h) space.
**Edge cases:** duplicate values (BST usually forbids them), integer min/max bounds, empty tree (valid).

**Problem 4: Number of Islands (Medium)**
Given a 2D grid of '1's (land) and '0's (water), count connected components of land.
**Approach:** BFS/DFS from each unvisited '1', marking all reachable cells visited. O(m*n) time, O(m*n) space for visited (or mutate the grid).
**Edge cases:** single cell, all land, all water, non-contiguous islands diagonal but not adjacent.

**Problem 5: LRU Cache (Hard)**
Design a data structure supporting get and put in O(1) time with LRU eviction on capacity.
**Approach:** Hash map (key → node) + doubly linked list (recently used at head, evict at tail). Move accessed node to head on get/put; evict tail on oversize.
**Edge cases:** get of missing key (return -1), put of existing key (update + move to head), capacity 1.

**Problem 6: Merge Intervals (Medium)**
Given a list of intervals, merge all overlapping intervals and return non-overlapping intervals.
**Approach:** Sort by start time, then scan: if current.start <= previous.end, merge; else push previous. O(n log n) time (sort), O(n) space.
**Edge cases:** unsorted input, adjacent intervals (e.g., [1,3] and [3,5] merge), fully-contained intervals, single interval.

---

## Common Mistakes

**1. Not handling edge cases before coding**
```python
# WRONG: immediately coding without checking constraints
def two_sum(nums, target):
    for i in range(len(nums)):  # crashes on empty list
        for j in range(i+1, len(nums)):
            ...

# RIGHT: handle edge cases first
def two_sum(nums, target):
    if len(nums) < 2:
        return []
    seen = {}
    for i, num in enumerate(nums):
        if target - num in seen:
            return [seen[target - num], i]
        seen[num] = i
    return []
```

**2. Off-by-one in binary search**
```python
# WRONG: infinite loop when lo == hi
while lo <= hi:
    mid = (lo + hi) // 2
    if nums[mid] < target:
        lo = mid    # should be mid + 1

# RIGHT: always move past mid
while lo <= hi:
    mid = (lo + hi) // 2
    if nums[mid] < target:
        lo = mid + 1
```

**3. Missing visited set in graph DFS**
```python
# WRONG: infinite recursion on cyclic graph
def dfs(graph, node):
    for neighbor in graph[node]:
        dfs(graph, neighbor)  # revisits nodes forever

# RIGHT: track visited
def dfs(graph, node, visited=set()):
    if node in visited:
        return
    visited.add(node)
    for neighbor in graph[node]:
        dfs(graph, neighbor, visited)
```

**4. Assuming Python list pop(0) is O(1)**
```python
# WRONG: pop(0) is O(n) -- shifts all elements
queue = [1, 2, 3]
queue.pop(0)  # O(n)

# RIGHT: use collections.deque for O(1) popleft
from collections import deque
queue = deque([1, 2, 3])
queue.popleft()  # O(1)
```

**5. Modifying input when not allowed**
```python
# WRONG: sorts the original array (side effect)
def is_anagram(s, t):
    return sorted(s) == sorted(t)  # modifies reference

# RIGHT: work on copies or use frequency count
def is_anagram(s, t):
    if len(s) != len(t):
        return False
    from collections import Counter
    return Counter(s) == Counter(t)
```

**6. Using recursion without memoization for overlapping subproblems**
```python
# WRONG: O(2^n) Fibonacci
def fib(n):
    if n <= 1: return n
    return fib(n-1) + fib(n-2)

# RIGHT: memoized O(n)
from functools import lru_cache
@lru_cache(maxsize=None)
def fib(n):
    if n <= 1: return n
    return fib(n-1) + fib(n-2)
```

**7. Not considering space complexity**
```python
# WRONG: claims O(1) space but builds a hash map
def has_duplicates(nums):
    seen = set()  # O(n) space
    for num in nums:
        if num in seen:
            return True
        seen.add(num)
    return False

# RIGHT: sort first for true O(1) space (if allowed to modify)
def has_duplicates(nums):
    nums.sort()  # O(n log n) time, O(1) space
    for i in range(1, len(nums)):
        if nums[i] == nums[i-1]:
            return True
    return False
```

**8. Forgetting to return in recursive base case**
```python
# WRONG: missing return causes None propagation
def tree_height(node):
    if not node:
        tree_height(node.left)  # missing return
        tree_height(node.right)

# RIGHT: always return from recursive calls
def tree_height(node):
    if not node:
        return 0
    return 1 + max(tree_height(node.left), tree_height(node.right))
```

**9. Using BFS when DFS suffices (and vice versa)**
BFS on a tree uses O(w) space where w is max width; for a balanced tree, w ~ n/2. DFS uses O(h) where h ~ log n. Use BFS when you need shortest path in unweighted graphs. Use DFS when exploring all paths or when the tree is deep but narrow. Never use BFS on a graph with cycles without a visited set — infinite loop.

**10. Forgetting that sorting changes the approach entirely**
Many problems become trivial after sorting: two-sum on sorted array → two pointers O(n). Minimum difference → scan adjacent pairs after sorting O(n log n). Always ask: "what if the input were sorted?" If sorting helps, mention the time tradeoff explicitly.

**11. Not counting the space for the recursion stack**
Recursive solutions hide O(n) space: a recursive merge sort uses O(n log n) total stack if you count every frame, but the peak call stack is O(n) (one path down). When interviewers ask "space complexity," say "O(n) because of the call stack, even though the auxiliary data is O(1)." This distinction is exactly what separates average candidates from strong ones.

**12. Claiming O(1) for a hash operation without the caveat**
Always qualify: "O(1) average, O(n) worst case under adversarial hashing." Interviewers reward precision. Python dicts, Java HashMaps, and Go maps all degrade under crafted keys.

---

## Chapter Quiz (5 MCQ)

**Q1: What is the time complexity of inserting into a hash map in the average case?**
- A) O(log n)
- B) O(1)
- C) O(n)
- D) O(n log n)

**Answer: B**

**Q2: Which data structure is best for finding the kth largest element in a stream?**
- A) Sorted array
- B) Min-heap of size k
- C) Balanced BST
- D) Linked list

**Answer: B**

**Q3: Floyd's cycle detection algorithm uses:**
- A) A hash set to track visited nodes
- B) Two pointers moving at different speeds
- C) A depth-first search with backtracking
- D) A breadth-first search with level tracking

**Answer: B**

**Q4: Which sorting algorithm is stable and has O(n log n) worst-case guarantee?**
- A) Quicksort
- B) Heapsort
- C) Mergesort
- D) Selection sort

**Answer: C**

**Q5: A greedy algorithm is guaranteed to produce the optimal solution when:**
- A) The problem has overlapping subproblems
- B) The problem has greedy choice property and optimal substructure
- C) The input is always sorted
- D) The problem can be solved in polynomial time

**Answer: B**

---

## Q30: Grid problems — the matrix traversal template (Number of Islands family)
2D-grid problems (islands, flood fill, surrounded regions, rotten oranges) share one template: a visited/seen approach where each found cell triggers a DFS/BFS that marks the whole connected component. Number of Islands = count how many times you start a fresh DFS from an unseen '1'.

```python
def num_islands(grid):
    if not grid:
        return 0
    rows, cols = len(grid), len(grid[0])
    seen = set()

    def dfs(r, c):
        if (r < 0 or c < 0 or r >= rows or c >= cols
                or grid[r][c] == "0" or (r, c) in seen):
            return
        seen.add((r, c))
        for dr, dc in ((1, 0), (-1, 0), (0, 1), (0, -1)):
            dfs(r + dr, c + dc)

    count = 0
    for r in range(rows):
        for c in range(cols):
            if grid[r][c] == "1" and (r, c) not in seen:
                count += 1          # a new island
                dfs(r, c)
    return count
```

Note the variations: rotten-oranges uses BFS with a queue seeded by all initially-rotten cells (multi-source BFS, and answer = level reached); surrounded-regions flips the traversal to start from border cells only.

## Summary

DSA interviews test pattern recognition: sliding window for contiguous subarrays, two pointers for sorted input, BFS for shortest path, backtracking for subsets/permutations, DP for optimal substructure with overlapping subproblems, and heaps for top-K. The ability to identify the right pattern from problem keywords — and articulate time/space tradeoffs — is what interviewers evaluate. Advanced preparation means nailing the details: binary search variants, tree divide-and-conquer, graph search templates, and the exact space cost of BFS vs DFS (which depends on tree shape, not a fixed log n).

## Key Takeaways

- Start with edge cases and constraints before coding; state your time/space complexity explicitly.
- Binary search: use `mid = lo + (hi - lo) // 2`, always move past mid, and learn the lower-bound variant.
- Prefer adjacency lists for graphs (O(V+E)); matrices only for dense graphs.
- Tree problems reduce to three patterns: traversal, divide-and-conquer, root-to-leaf path tracking.
- Use `deque` for O(1) queue operations in BFS; Python `list.pop(0)` is O(n).
- Memoize recursive solutions with overlapping subproblems; without it, exponential time is common.
- Top-K on a stream: min-heap of size K gives O(n log K) without storing all data.
- Know the stable sort algorithms: mergesort and timsort; quicksort and heapsort are not stable.
- Prefix sum converts range-sum queries from O(n) to O(1) after O(n) preprocessing.
- The 6-problem practice set covers the core patterns: hash map, Kadane, BST validation, DFS/BFS, LRU cache, and interval merging.
- Grid problems reuse one template: for each unseen cell, DFS/BFS to mark the whole component — and multi-source BFS for distance-based variants like rotten oranges.

---

## Next

- Continue with [04-git-linux/interview/qa.md](../04-git-linux/interview/qa.md) for Git and Linux interview prep
- See [03-dsa/practice/](../03-dsa/practice/) for hands-on coding exercises
- Review the DSA interview book for deeper pattern explanations and problem walkthroughs

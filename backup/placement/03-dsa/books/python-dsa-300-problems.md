# Python DSA Mastery — 300 Problems to Crack Any Interview
### Patterns, Code Templates, and a Curated Problem Bank (Arrays → Graphs → DP → System-style)

This isn't a random 300-problem dump. It's organized by **pattern**, because interviews test whether you recognize *which technique* applies to a new problem — not whether you've memorized 300 answers. Learn ~15 patterns deeply, and 300 "different" problems collapse into variations of the same handful of templates.

**How to use this:**
1. Read the pattern + template for each section.
2. Solve the "core" problems in that section fully, from scratch, before checking solutions.
3. Speed-run the rest — just identify the pattern and outline the approach in 2-3 minutes each; you don't need to fully code every single one.
4. Redo anything you got stuck on after 3-4 days (spaced repetition).

---

## Table of Contents

1. Arrays & Strings (Two Pointers, Sliding Window, Prefix Sum)
2. Hashing
3. Linked Lists
4. Stacks & Queues
5. Binary Search
6. Trees (Binary Trees, BST)
7. Heaps / Priority Queues
8. Graphs (BFS, DFS, Union-Find, Topological Sort)
9. Backtracking
10. Dynamic Programming
11. Greedy
12. Trie
13. Bit Manipulation
14. Math & Number Theory
15. Design Problems (LRU Cache, etc.)
16. Interview Strategy & Complexity Cheat Sheet

---

## Chapter 1: Arrays & Strings

### Pattern 1.1 — Two Pointers

**When to use:** sorted array, or comparing elements from both ends, or partitioning in-place.

```python
def two_sum_sorted(arr, target):
    left, right = 0, len(arr) - 1
    while left < right:
        s = arr[left] + arr[right]
        if s == target:
            return [left, right]
        elif s < target:
            left += 1
        else:
            right -= 1
    return [-1, -1]
```

**Problems (solve #1-5 fully, speed-run rest):**
1. Two Sum II (sorted array) — Easy
2. Three Sum — Medium (sort + two pointers, skip duplicates)
3. Container With Most Water — Medium
4. Trapping Rain Water — Hard (two-pointer or prefix-max version)
5. Sort Colors (Dutch National Flag) — Medium
6. Remove Duplicates from Sorted Array — Easy
7. Move Zeroes — Easy
8. Valid Palindrome — Easy
9. Four Sum — Medium
10. Squares of a Sorted Array — Easy
11. Boats to Save People — Medium
12. Minimum Size Subarray with given constraint (two-pointer variant) — Medium
13. Partition Labels — Medium
14. Reverse String / Reverse Words in a String — Easy
15. Backspace String Compare — Easy

### Pattern 1.2 — Sliding Window

**When to use:** subarray/substring problems asking for max/min/count satisfying a condition ("longest," "shortest," "contains at most K").

```python
def longest_substring_k_distinct(s, k):
    from collections import defaultdict
    count = defaultdict(int)
    left = 0
    max_len = 0
    for right, ch in enumerate(s):
        count[ch] += 1
        while len(count) > k:
            count[s[left]] -= 1
            if count[s[left]] == 0:
                del count[s[left]]
            left += 1
        max_len = max(max_len, right - left + 1)
    return max_len
```

**Problems:**
16. Longest Substring Without Repeating Characters — Medium
17. Longest Substring with At Most K Distinct Characters — Medium
18. Minimum Window Substring — Hard
19. Longest Repeating Character Replacement — Medium
20. Permutation in String — Medium
21. Find All Anagrams in a String — Medium
22. Maximum Sum Subarray of Size K — Easy
23. Fruit Into Baskets — Medium
24. Sliding Window Maximum — Hard (use deque, see Chapter 3)
25. Subarrays with K Different Integers — Hard
26. Longest Subarray with Sum ≤ K (all positive) — Medium
27. Max Consecutive Ones III — Medium
28. Grumpy Bookstore Owner — Medium
29. Minimum Window containing all characters of pattern — Hard
30. Longest Nice Substring — Easy

### Pattern 1.3 — Prefix Sum / Difference Array

**When to use:** range sum queries, subarray sum equals K, or repeated range-update problems.

```python
def subarray_sum_equals_k(nums, k):
    from collections import defaultdict
    count = defaultdict(int)
    count[0] = 1
    total = 0
    result = 0
    for n in nums:
        total += n
        result += count[total - k]
        count[total] += 1
    return result
```

**Problems:**
31. Subarray Sum Equals K — Medium
32. Range Sum Query — Immutable — Easy
33. Range Sum Query 2D — Immutable — Medium
34. Continuous Subarray Sum (multiple of K) — Medium
35. Product of Array Except Self — Medium
36. Maximum Subarray (Kadane's) — Easy
37. Maximum Product Subarray — Medium
38. Corporate Flight Bookings (difference array) — Medium
39. Car Pooling — Medium
40. Find Pivot Index — Easy
41. Contiguous Array (equal 0s and 1s) — Medium
42. Minimum Value to Get Positive Step by Step Sum — Easy

### Pattern 1.4 — General Array/String Manipulation

**Problems:**
43. Rotate Array — Medium
44. Merge Intervals — Medium
45. Insert Interval — Medium
46. Non-overlapping Intervals — Medium
47. Meeting Rooms I & II — Medium
48. Next Permutation — Medium
49. Spiral Matrix — Medium
50. Rotate Image (matrix in-place) — Medium
51. Set Matrix Zeroes — Medium
52. Longest Common Prefix — Easy
53. Group Anagrams — Medium
54. Valid Anagram — Easy
55. String Compression — Medium
56. Zigzag Conversion — Medium
57. Multiply Strings — Medium
58. Longest Palindromic Substring — Medium (expand-around-center or DP)
59. Palindromic Substrings (count) — Medium
60. Valid Parentheses combinations — see Backtracking Ch. 9
61. Gas Station — Medium
62. Jump Game I & II — Medium
63. Best Time to Buy and Sell Stock I/II/III/IV — Easy→Hard (DP family)
64. Majority Element (Boyer-Moore) — Easy
65. First Missing Positive — Hard

---

*(Continued in Part 2 — Hashing, Linked Lists, Stacks/Queues)*
## Chapter 2: Hashing

**When to use:** need O(1) lookup, counting frequencies, detecting duplicates, or grouping by a derived key.

```python
from collections import defaultdict, Counter

def group_anagrams(strs):
    groups = defaultdict(list)
    for s in strs:
        key = "".join(sorted(s))
        groups[key].append(s)
    return list(groups.values())
```

**Problems:**
66. Two Sum (unsorted, hash map) — Easy
67. Contains Duplicate I & II — Easy
68. Top K Frequent Elements — Medium (Counter + heap)
69. Longest Consecutive Sequence — Medium (hash set trick, O(n))
70. Isomorphic Strings — Easy
71. Word Pattern — Easy
72. Ransom Note — Easy
73. Subarray Sum problems (see 1.3, hashing-based)
74. Design a HashMap from scratch — Medium
75. Copy List with Random Pointer (hashmap for node mapping) — Medium
76. LRU Cache (see Chapter 15)
77. Find All Duplicates in an Array — Medium
78. Longest Substring problems (see 1.2, hashing-based)
79. 4Sum II — Medium (hashmap of pair sums)
80. Brick Wall — Medium

---

## Chapter 3: Linked Lists

**Core skill:** manipulating pointers without losing references. Always draw it out on paper/whiteboard first.

```python
class ListNode:
    def __init__(self, val=0, next=None):
        self.val = val
        self.next = next

def reverse_linked_list(head):
    prev = None
    curr = head
    while curr:
        next_node = curr.next
        curr.next = prev
        prev = curr
        curr = next_node
    return prev

def has_cycle(head):  # Floyd's cycle detection
    slow = fast = head
    while fast and fast.next:
        slow = slow.next
        fast = fast.next.next
        if slow == fast:
            return True
    return False
```

**Problems:**
81. Reverse Linked List (iterative + recursive) — Easy
82. Reverse Linked List II (between positions) — Medium
83. Merge Two Sorted Lists — Easy
84. Merge K Sorted Lists — Hard (use heap, see Chapter 7)
85. Linked List Cycle I & II (find start of cycle) — Easy/Medium
86. Remove Nth Node From End of List — Medium
87. Reorder List — Medium
88. Add Two Numbers (as linked lists) — Medium
89. Copy List with Random Pointer — Medium
90. Palindrome Linked List — Easy
91. Intersection of Two Linked Lists — Easy
92. Rotate List — Medium
93. Swap Nodes in Pairs — Medium
94. Odd Even Linked List — Medium
95. Flatten a Multilevel Doubly Linked List — Medium
96. Sort a Linked List (merge sort on list) — Medium
97. LRU Cache using Doubly Linked List + HashMap — Medium (see Ch. 15)
98. Remove Duplicates from Sorted List I & II — Easy/Medium
99. Partition List (around value x) — Medium
100. Design a Skip List / Design Linked List — Medium

---

## Chapter 4: Stacks & Queues

**When to use:** matching/nesting problems (parentheses), "next greater/smaller element," monotonic sequences, undo/redo, BFS.

```python
def next_greater_element(nums):
    result = [-1] * len(nums)
    stack = []  # holds indices
    for i, n in enumerate(nums):
        while stack and nums[stack[-1]] < n:
            result[stack.pop()] = n
        stack.append(i)
    return result

from collections import deque
def sliding_window_max(nums, k):
    dq = deque()  # holds indices, decreasing values
    result = []
    for i, n in enumerate(nums):
        while dq and nums[dq[-1]] < n:
            dq.pop()
        dq.append(i)
        if dq[0] <= i - k:
            dq.popleft()
        if i >= k - 1:
            result.append(nums[dq[0]])
    return result
```

**Problems:**
101. Valid Parentheses — Easy
102. Min Stack — Medium
103. Evaluate Reverse Polish Notation — Medium
104. Daily Temperatures — Medium (monotonic stack)
105. Next Greater Element I & II — Easy/Medium
106. Largest Rectangle in Histogram — Hard (monotonic stack)
107. Maximal Rectangle — Hard (uses #106)
108. Trapping Rain Water (stack version) — Hard
109. Sliding Window Maximum — Hard (monotonic deque)
110. Implement Queue using Stacks — Easy
111. Implement Stack using Queues — Easy
112. Decode String (nested brackets) — Medium
113. Basic Calculator I, II, III — Hard
114. Remove All Adjacent Duplicates in String — Easy
115. Asteroid Collision — Medium
116. Simplify Path (Unix path) — Medium
117. Design Circular Queue / Circular Deque — Medium
118. Online Stock Span — Medium
119. Car Fleet — Medium
120. 132 Pattern (monotonic stack) — Medium

---

## Chapter 5: Binary Search

**When to use:** sorted array, OR a monotonic search space (even if the array isn't literally sorted — "search on answer" pattern).

```python
def binary_search(arr, target):
    lo, hi = 0, len(arr) - 1
    while lo <= hi:
        mid = (lo + hi) // 2
        if arr[mid] == target:
            return mid
        elif arr[mid] < target:
            lo = mid + 1
        else:
            hi = mid - 1
    return -1

# "Search on answer" template — used heavily in Medium/Hard problems
def min_capacity_to_ship(weights, days):
    def can_ship(capacity):
        d, curr = 1, 0
        for w in weights:
            if curr + w > capacity:
                d += 1
                curr = 0
            curr += w
        return d <= days

    lo, hi = max(weights), sum(weights)
    while lo < hi:
        mid = (lo + hi) // 2
        if can_ship(mid):
            hi = mid
        else:
            lo = mid + 1
    return lo
```

**Problems:**
121. Binary Search (classic) — Easy
122. Search in Rotated Sorted Array I & II — Medium
123. Find Minimum in Rotated Sorted Array — Medium
124. Search a 2D Matrix I & II — Medium
125. Find First and Last Position of Element in Sorted Array — Medium
126. Koko Eating Bananas — Medium ("search on answer")
127. Capacity to Ship Packages Within D Days — Medium
128. Split Array Largest Sum — Hard
129. Median of Two Sorted Arrays — Hard
130. Find Peak Element — Medium
131. Sqrt(x) — Easy
132. Search Insert Position — Easy
133. Kth Smallest Element in a Sorted Matrix — Medium
134. Aggressive Cows / Minimum Distance placement problems — Hard ("search on answer")
135. Find K Closest Elements — Medium
136. Time Based Key-Value Store — Medium (binary search + hashmap)
137. Random Pick with Weight — Medium
138. Painter's Partition Problem — Hard
139. Allocate Minimum Number of Pages — Hard
140. Single Element in a Sorted Array — Medium

---

*(Continued in Part 3 — Trees, Heaps, Graphs)*
## Chapter 6: Trees (Binary Trees & BST)

**Core skill:** recursion. Almost every tree problem is "do something with root, recurse left, recurse right, combine."

```python
class TreeNode:
    def __init__(self, val=0, left=None, right=None):
        self.val = val
        self.left = left
        self.right = right

def max_depth(root):
    if not root:
        return 0
    return 1 + max(max_depth(root.left), max_depth(root.right))

def inorder_traversal(root):  # iterative version — asked often
    result, stack = [], []
    curr = root
    while curr or stack:
        while curr:
            stack.append(curr)
            curr = curr.left
        curr = stack.pop()
        result.append(curr.val)
        curr = curr.right
    return result

def level_order(root):  # BFS
    from collections import deque
    if not root:
        return []
    result, queue = [], deque([root])
    while queue:
        level = []
        for _ in range(len(queue)):
            node = queue.popleft()
            level.append(node.val)
            if node.left: queue.append(node.left)
            if node.right: queue.append(node.right)
        result.append(level)
    return result
```

**Problems — Traversal & Basics:**
141. Inorder / Preorder / Postorder Traversal (recursive + iterative) — Easy/Medium
142. Level Order Traversal — Medium
143. Maximum Depth of Binary Tree — Easy
144. Minimum Depth of Binary Tree — Easy
145. Balanced Binary Tree (check) — Easy
146. Symmetric Tree — Easy
147. Same Tree — Easy
148. Invert Binary Tree — Easy
149. Diameter of Binary Tree — Easy
150. Path Sum I, II, III — Easy/Medium

**Problems — Construction & Serialization:**
151. Construct Binary Tree from Preorder and Inorder Traversal — Medium
152. Construct Binary Tree from Postorder and Inorder — Medium
153. Serialize and Deserialize Binary Tree — Hard
154. Convert Sorted Array to BST — Easy
155. Populating Next Right Pointers in Each Node — Medium

**Problems — Ancestors & Paths:**
156. Lowest Common Ancestor of Binary Tree — Medium
157. Lowest Common Ancestor of BST — Easy
158. Binary Tree Maximum Path Sum — Hard
159. Binary Tree Right Side View — Medium
160. Boundary Traversal of Binary Tree — Medium
161. Vertical Order Traversal — Hard
162. All Nodes Distance K in Binary Tree — Medium
163. Count Complete Tree Nodes — Medium

**Problems — BST Specific:**
164. Validate Binary Search Tree — Medium
165. Kth Smallest Element in a BST — Medium
166. Insert into a BST — Medium
167. Delete Node in a BST — Medium
168. Search in a BST — Easy
169. Two Sum IV — Input is a BST — Easy
170. Convert BST to Sorted Doubly Linked List — Medium
171. Recover Binary Search Tree (two nodes swapped) — Hard
172. Trim a Binary Search Tree — Medium
173. Range Sum of BST — Easy
174. Balance a BST — Medium

**Problems — Advanced Tree:**
175. Binary Tree Zigzag Level Order Traversal — Medium
176. Flatten Binary Tree to Linked List — Medium
177. Sum Root to Leaf Numbers — Medium
178. House Robber III (tree DP) — Medium
179. Binary Tree Cameras — Hard
180. Distribute Coins in Binary Tree — Medium

---

## Chapter 7: Heaps / Priority Queues

**When to use:** "top K," "kth largest/smallest," merging sorted things, scheduling by priority.

```python
import heapq

def kth_largest(nums, k):
    heap = nums[:k]
    heapq.heapify(heap)
    for n in nums[k:]:
        if n > heap[0]:
            heapq.heapreplace(heap, n)
    return heap[0]

def merge_k_sorted_lists(lists):
    heap = []
    for i, node in enumerate(lists):
        if node:
            heapq.heappush(heap, (node.val, i, node))
    dummy = ListNode()
    curr = dummy
    while heap:
        val, i, node = heapq.heappop(heap)
        curr.next = node
        curr = curr.next
        if node.next:
            heapq.heappush(heap, (node.next.val, i, node.next))
    return dummy.next
```

**Problems:**
181. Kth Largest Element in an Array — Medium
182. Top K Frequent Elements — Medium
183. Merge K Sorted Lists — Hard
184. Find Median from Data Stream — Hard (two heaps)
185. Task Scheduler — Medium
186. K Closest Points to Origin — Medium
187. Reorganize String — Medium
188. Ugly Number II — Medium (heap or DP)
189. Smallest Range Covering Elements from K Lists — Hard
190. Meeting Rooms II (heap version) — Medium
191. Kth Smallest Element in a Sorted Matrix — Medium (heap version)
192. IPO / Maximize Capital — Hard
193. Single-Threaded CPU — Medium
194. Design Twitter (heap-based feed) — Medium
195. Sliding Window Median — Hard

---

## Chapter 8: Graphs

**Core skill:** knowing when to use BFS vs DFS vs Union-Find vs Topological Sort — this is the single highest-leverage graph skill for interviews.

```python
from collections import defaultdict, deque

def build_graph(edges, n):
    graph = defaultdict(list)
    for u, v in edges:
        graph[u].append(v)
        graph[v].append(u)  # remove this line for directed graphs
    return graph

def bfs(graph, start):
    visited = {start}
    queue = deque([start])
    order = []
    while queue:
        node = queue.popleft()
        order.append(node)
        for neighbor in graph[node]:
            if neighbor not in visited:
                visited.add(neighbor)
                queue.append(neighbor)
    return order

def dfs(graph, start, visited=None):
    if visited is None:
        visited = set()
    visited.add(start)
    for neighbor in graph[start]:
        if neighbor not in visited:
            dfs(graph, neighbor, visited)
    return visited

class UnionFind:
    def __init__(self, n):
        self.parent = list(range(n))
        self.rank = [0] * n

    def find(self, x):
        if self.parent[x] != x:
            self.parent[x] = self.find(self.parent[x])  # path compression
        return self.parent[x]

    def union(self, x, y):
        rx, ry = self.find(x), self.find(y)
        if rx == ry:
            return False
        if self.rank[rx] < self.rank[ry]:
            rx, ry = ry, rx
        self.parent[ry] = rx
        if self.rank[rx] == self.rank[ry]:
            self.rank[rx] += 1
        return True

def topological_sort(graph, n):  # Kahn's algorithm, BFS-based
    in_degree = [0] * n
    for u in graph:
        for v in graph[u]:
            in_degree[v] += 1
    queue = deque([i for i in range(n) if in_degree[i] == 0])
    order = []
    while queue:
        node = queue.popleft()
        order.append(node)
        for neighbor in graph[node]:
            in_degree[neighbor] -= 1
            if in_degree[neighbor] == 0:
                queue.append(neighbor)
    return order if len(order) == n else []  # empty = cycle detected
```

**Problems — Traversal Basics:**
196. Number of Islands — Medium (DFS/BFS on grid)
197. Max Area of Island — Medium
198. Flood Fill — Easy
199. Clone Graph — Medium
200. Islands and Treasure / Walls and Gates — Medium (multi-source BFS)
201. Rotting Oranges — Medium (multi-source BFS)
202. Surrounded Regions — Medium
203. Pacific Atlantic Water Flow — Medium
204. Word Ladder — Hard (BFS shortest path)
205. Word Ladder II — Hard

**Problems — Union-Find:**
206. Number of Connected Components in an Undirected Graph — Medium
207. Graph Valid Tree — Medium
208. Redundant Connection — Medium
209. Accounts Merge — Medium
210. Number of Islands II (online queries) — Hard
211. Most Stones Removed with Same Row or Column — Medium
212. Satisfiability of Equality Equations — Medium
213. Smallest String With Swaps — Medium
214. Evaluate Division (weighted union-find or graph) — Medium

**Problems — Topological Sort:**
215. Course Schedule I & II — Medium
216. Alien Dictionary — Hard
217. Minimum Height Trees — Medium
218. Sequence Reconstruction — Medium
219. Parallel Courses — Medium
220. Sort Items by Groups Respecting Dependencies — Hard

**Problems — Shortest Path:**
221. Network Delay Time — Medium (Dijkstra)
222. Cheapest Flights Within K Stops — Medium (Bellman-Ford variant)
223. Path with Minimum Effort — Medium (Dijkstra variant)
224. Swim in Rising Water — Hard (Dijkstra/binary search)
225. Shortest Path in Binary Matrix — Medium
226. Shortest Path Visiting All Nodes — Hard (BFS + bitmask)

**Problems — Advanced Graph:**
227. Reconstruct Itinerary (Eulerian path) — Hard
228. Critical Connections in a Network (bridges, Tarjan's) — Hard
229. Is Graph Bipartite — Medium
230. Possible Bipartition — Medium
231. Minimum Spanning Tree — Kruskal's / Prim's — Medium/Hard
232. Number of Provinces — Medium
233. Find the City With the Smallest Number of Neighbors — Medium (Floyd-Warshall)
234. Regions Cut By Slashes — Medium (union-find on grid cells)
235. Bus Routes — Hard

---

*(Continued in Part 4 — Backtracking, DP, Greedy, Trie, Bit Manipulation)*
## Chapter 9: Backtracking

**Core skill:** the "choose → explore → un-choose" template. Almost every backtracking problem is this exact shape.

```python
def backtrack_template(candidates, target):
    result = []

    def backtrack(start, path, remaining):
        if remaining == 0:
            result.append(path[:])
            return
        if remaining < 0:
            return
        for i in range(start, len(candidates)):
            path.append(candidates[i])            # choose
            backtrack(i, path, remaining - candidates[i])  # explore
            path.pop()                              # un-choose

    backtrack(0, [], target)
    return result
```

**Problems:**
236. Subsets I & II — Medium
237. Permutations I & II — Medium
238. Combinations — Medium
239. Combination Sum I, II, III — Medium
240. Word Search — Medium (grid backtracking)
241. Word Search II — Hard (backtracking + Trie)
242. N-Queens — Hard
243. N-Queens II (count only) — Hard
244. Sudoku Solver — Hard
245. Generate Parentheses — Medium
246. Palindrome Partitioning — Medium
247. Restore IP Addresses — Medium
248. Letter Combinations of a Phone Number — Medium
249. Beautiful Arrangement — Medium
250. Matchsticks to Square — Medium
251. Partition to K Equal Sum Subsets — Medium
252. Split a String Into the Max Number of Unique Substrings — Medium
253. The Knight's Tour — Hard
254. Rat in a Maze — Medium
255. Expression Add Operators — Hard

---

## Chapter 10: Dynamic Programming

**Core skill (the actual interview skill):** identify overlapping subproblems + optimal substructure, write the **recursive brute force first**, then add memoization, then (if needed) convert to bottom-up tabulation. Don't jump straight to a DP table — that's how people freeze in interviews. Always start: "what's the recursive relation?"

```python
# 1D DP template — House Robber style
def rob(nums):
    if not nums:
        return 0
    dp = [0] * (len(nums) + 1)
    dp[1] = nums[0]
    for i in range(2, len(nums) + 1):
        dp[i] = max(dp[i-1], dp[i-2] + nums[i-1])
    return dp[-1]

# 2D DP template — grid/string problems
def longest_common_subsequence(text1, text2):
    m, n = len(text1), len(text2)
    dp = [[0] * (n + 1) for _ in range(m + 1)]
    for i in range(1, m + 1):
        for j in range(1, n + 1):
            if text1[i-1] == text2[j-1]:
                dp[i][j] = dp[i-1][j-1] + 1
            else:
                dp[i][j] = max(dp[i-1][j], dp[i][j-1])
    return dp[m][n]

# Top-down memoization template — often faster to write correctly under pressure
from functools import lru_cache
def coin_change(coins, amount):
    @lru_cache(maxsize=None)
    def dp(remaining):
        if remaining == 0:
            return 0
        if remaining < 0:
            return float('inf')
        return 1 + min(dp(remaining - c) for c in coins)

    result = dp(amount)
    return result if result != float('inf') else -1
```

**Problems — 1D DP:**
256. Climbing Stairs — Easy
257. House Robber I & II — Medium
258. Coin Change — Medium
259. Coin Change II (count combinations) — Medium
260. Longest Increasing Subsequence — Medium (also know the O(n log n) binary search version)
261. Word Break — Medium
262. Decode Ways — Medium
263. Maximum Product Subarray — Medium
264. Perfect Squares — Medium
265. Jump Game (DP version, though greedy is optimal) — Medium
266. Integer Break — Medium
267. Minimum Cost For Tickets — Medium
268. Domino and Tromino Tiling — Medium

**Problems — 2D DP (Grid):**
269. Unique Paths I & II — Medium
270. Minimum Path Sum — Medium
271. Dungeon Game — Hard
272. Cherry Pickup — Hard
273. Maximal Square — Medium
274. Triangle (min path sum) — Medium
275. Out of Boundary Paths — Medium

**Problems — 2D DP (Strings):**
276. Longest Common Subsequence — Medium
277. Edit Distance — Hard
278. Longest Palindromic Subsequence — Medium
279. Distinct Subsequences — Hard
280. Interleaving String — Medium
281. Wildcard Matching — Hard
282. Regular Expression Matching — Hard
283. Minimum ASCII Delete Sum for Two Strings — Medium

**Problems — Knapsack Family:**
284. 0/1 Knapsack (classic, implement from scratch) — Medium
285. Partition Equal Subset Sum — Medium
286. Target Sum — Medium
287. Ones and Zeroes — Medium
288. Last Stone Weight II — Medium
289. Profitable Schemes — Hard

**Problems — DP on Trees/Graphs/Intervals:**
290. House Robber III (tree DP) — Medium
291. Burst Balloons (interval DP) — Hard
292. Matrix Chain Multiplication — Hard
293. Palindrome Partitioning II (min cuts) — Hard
294. Stone Game — Medium
295. Best Time to Buy/Sell Stock with Cooldown — Medium
296. Best Time to Buy/Sell Stock with Transaction Fee — Medium
297. Longest Increasing Path in a Matrix (DP + DFS memo) — Hard
298. Number of Longest Increasing Subsequences — Medium
299. Russian Doll Envelopes — Hard
300. Maximum Profit in Job Scheduling (DP + binary search) — Hard

---

## Chapter 11: Greedy

**When to use:** when making the locally optimal choice at each step provably leads to the globally optimal solution (you usually need to sort first, or prove an exchange argument).

**Problems:**
301. Jump Game (greedy, O(n)) — Medium
302. Jump Game II — Medium
303. Gas Station — Medium
304. Candy — Hard
305. Task Scheduler (greedy version) — Medium
306. Non-overlapping Intervals — Medium
307. Minimum Number of Arrows to Burst Balloons — Medium
308. Partition Labels — Medium
309. Queue Reconstruction by Height — Medium
310. Greedy Florist / Assign Cookies — Easy
311. Boats to Save People — Medium
312. Two City Scheduling — Medium
313. Minimum Platforms (train scheduling) — Medium
314. Fractional Knapsack — Medium
315. Huffman Coding — Medium (greedy + heap)

---

*(Continued in Part 5 — Trie, Bit Manipulation, Math, Design, Interview Strategy)*
## Chapter 12: Trie (Prefix Tree)

**When to use:** prefix search, autocomplete, word dictionaries, "starts with" queries.

```python
class TrieNode:
    def __init__(self):
        self.children = {}
        self.is_end = False

class Trie:
    def __init__(self):
        self.root = TrieNode()

    def insert(self, word):
        node = self.root
        for ch in word:
            if ch not in node.children:
                node.children[ch] = TrieNode()
            node = node.children[ch]
        node.is_end = True

    def search(self, word):
        node = self._find(word)
        return node is not None and node.is_end

    def starts_with(self, prefix):
        return self._find(prefix) is not None

    def _find(self, word):
        node = self.root
        for ch in word:
            if ch not in node.children:
                return None
            node = node.children[ch]
        return node
```

**Problems:**
316. Implement Trie (Prefix Tree) — Medium
317. Design Add and Search Words Data Structure (wildcard support) — Medium
318. Word Search II (Trie + backtracking) — Hard
319. Replace Words — Medium
320. Maximum XOR of Two Numbers in an Array (binary trie) — Medium
321. Longest Word in Dictionary — Medium
322. Design Search Autocomplete System — Hard
323. Palindrome Pairs — Hard
324. Stream of Characters — Hard
325. Concatenated Words — Hard

---

## Chapter 13: Bit Manipulation

**Core operators you must be fluent in:** `&` (AND), `|` (OR), `^` (XOR), `~` (NOT), `<<` `>>` (shifts), and the trick `n & (n-1)` (removes lowest set bit).

```python
def count_set_bits(n):
    count = 0
    while n:
        n &= (n - 1)  # removes the lowest set bit
        count += 1
    return count

def single_number(nums):  # every number appears twice except one
    result = 0
    for n in nums:
        result ^= n
    return result

def is_power_of_two(n):
    return n > 0 and (n & (n - 1)) == 0
```

**Problems:**
326. Single Number I, II, III — Easy/Medium (XOR tricks)
327. Number of 1 Bits — Easy
328. Counting Bits — Easy (DP + bit trick)
329. Reverse Bits — Easy
330. Missing Number — Easy (XOR trick)
331. Sum of Two Integers (no + or -) — Medium
332. Power of Two / Power of Four — Easy
333. Bitwise AND of Numbers Range — Medium
334. Subsets (using bitmask instead of backtracking) — Medium
335. Maximum XOR of Two Numbers — Medium
336. UTF-8 Validation — Medium
337. Gray Code — Medium
338. Total Hamming Distance — Medium
339. Find the Duplicate Number (Floyd's / bit trick) — Medium
340. XOR Queries of a Subarray — Medium

---

## Chapter 14: Math & Number Theory

**Problems:**
341. Reverse Integer — Medium
342. Palindrome Number — Easy
343. GCD / LCM (Euclidean algorithm, implement from scratch) — Easy
344. Sieve of Eratosthenes (prime generation) — Medium
345. Count Primes — Medium
346. Power(x, n) — fast exponentiation — Medium
347. Roman to Integer / Integer to Roman — Easy/Medium
348. Excel Sheet Column Number/Title — Easy
349. Factorial Trailing Zeroes — Medium
350. Happy Number — Easy
351. Pow(x, n) with negative exponents — Medium
352. Fraction to Recurring Decimal — Medium
353. Basic Calculator (see Ch. 4 also) — Hard
354. Random Pick Index / Reservoir Sampling — Medium
355. Perfect Number / Ugly Number — Easy
356. Water and Jug Problem (GCD-based) — Medium
357. Max Points on a Line — Hard
358. K-th Symbol in Grammar — Medium
359. Josephus Problem — Medium
360. Modular Exponentiation (for large power % mod) — Medium

---

## Chapter 15: Design Problems

**These test whether you can combine data structures to hit specific complexity targets — very common in FAANG-style rounds.**

```python
class LRUCache:
    def __init__(self, capacity):
        from collections import OrderedDict
        self.cache = OrderedDict()
        self.capacity = capacity

    def get(self, key):
        if key not in self.cache:
            return -1
        self.cache.move_to_end(key)
        return self.cache[key]

    def put(self, key, value):
        if key in self.cache:
            self.cache.move_to_end(key)
        self.cache[key] = value
        if len(self.cache) > self.capacity:
            self.cache.popitem(last=False)
```
*(Know how to implement this WITHOUT `OrderedDict` too — using a hashmap + hand-rolled doubly linked list — interviewers often ask for that explicitly.)*

**Problems:**
361. LRU Cache — Medium (know both implementations)
362. LFU Cache — Hard
363. Design Twitter — Medium
364. Design Hit Counter — Medium
365. Insert Delete GetRandom O(1) — Medium
366. Insert Delete GetRandom O(1) - Duplicates allowed — Hard
367. Design Snake Game — Medium
368. Design Tic-Tac-Toe — Medium
369. Design File System — Medium
370. Design Underground System — Medium
371. Design a Leaderboard — Medium
372. All O`one Data Structure — Hard
373. Design Browser History — Medium
374. Design Parking System — Easy
375. Time Based Key-Value Store — Medium
376. Design Log Storage System — Medium
377. Min Stack / Max Stack — Medium
378. Design Circular Buffer — Medium
379. Design a Rate Limiter — Medium (very common in backend-focused interviews — directly relevant to your API work)
380. Design In-Memory File System — Hard

---

## Chapter 16: Interview Strategy & Complexity Cheat Sheet

### 16.1 The Universal Approach (Use Every Single Time)

1. **Restate the problem in your own words** — confirms you understood it, buys thinking time.
2. **Ask clarifying questions** — input size? duplicates allowed? negative numbers? empty input? This alone signals seniority.
3. **State a brute force first, out loud, with its complexity** — even if obviously suboptimal. Never skip straight to the optimal solution silently.
4. **Identify the pattern** — which chapter of this book does it match? (sliding window? two pointers? DP? graph traversal?)
5. **Propose the optimized approach and its complexity BEFORE coding.** Get interviewer buy-in.
6. **Code it, narrating as you go.**
7. **Test with a normal case, then an edge case** (empty input, single element, all duplicates) — trace through your own code out loud.
8. **State final time/space complexity.**

### 16.2 Pattern Recognition Cheat Sheet

| Signal in the problem | Likely pattern |
|---|---|
| "sorted array" | Binary search or two pointers |
| "subarray/substring" + "longest/shortest/max/min" | Sliding window |
| "all pairs/combinations/subsets" | Backtracking |
| "top K" / "kth largest" | Heap |
| "count ways" / "min/max cost to reach" | Dynamic programming |
| "connected components" / "shortest path" | Graph BFS/DFS/Union-Find/Dijkstra |
| "next greater/smaller" | Monotonic stack |
| "prefix" / "autocomplete" | Trie |
| "in-place, O(1) space" for arrays | Two pointers / bit manipulation tricks |
| "stream of data" | Heap, or design problem (sliding structures) |
| "matrix/grid traversal" | DFS/BFS on grid |
| "scheduling / intervals" | Sort + greedy, or heap |
| numbers appearing "twice except one" | XOR (bit manipulation) |

### 16.3 Complexity Cheat Sheet

| Structure/Operation | Time |
|---|---|
| Array access / hash map get/set (avg) | O(1) |
| Binary search | O(log n) |
| Sorting | O(n log n) |
| BFS/DFS on graph | O(V + E) |
| Heap push/pop | O(log n) |
| Building a heap from array | O(n) |
| Union-Find (with path compression + rank) | ~O(α(n)) ≈ O(1) amortized |
| Trie insert/search | O(L) — L = word length |
| DP with 2 nested loops over n, m | O(n·m) |

### 16.4 Python-Specific Interview Tips

- Know `collections.deque` (O(1) append/pop both ends — use for BFS and monotonic deque, NOT `list`).
- Know `heapq` — Python's heap is min-heap only; for max-heap, negate values.
- Know `functools.lru_cache` for quick top-down memoization under time pressure.
- Know `collections.defaultdict` and `Counter` — saves real time vs manual dict handling.
- Know list slicing costs O(k) — don't casually slice inside a loop, it silently changes your complexity.
- Mention Python-specific gotchas when relevant (e.g., mutable default arguments, `is` vs `==`) — shows depth.

### 16.5 A Realistic 8-Week Plan Through This Book

| Week | Chapters | Focus |
|---|---|---|
| 1 | 1-2 | Arrays, Strings, Hashing — build pattern intuition |
| 2 | 3-4 | Linked Lists, Stacks/Queues |
| 3 | 5-6 | Binary Search, Trees |
| 4 | 7-8 | Heaps, Graphs (the big one — budget extra time) |
| 5 | 9 | Backtracking |
| 6 | 10 | Dynamic Programming (the other big one) |
| 7 | 11-13 | Greedy, Trie, Bit Manipulation |
| 8 | 14-16 | Math, Design problems, mock interviews using the strategy checklist |

Do 2-3 **timed** mock problems per day in weeks 6-8 (45 min each, out loud, as if in a real interview) — this is what actually builds interview performance, not just solving ability. Solving alone in silence and solving under time pressure while narrating are genuinely different skills, and the second one is what gets tested.

---

## Closing Note

300 problems sounds like a wall, but you now have it as **~16 patterns**, each with a template you can reproduce from memory. When a new problem shows up in an interview that you've never seen before — and this will happen — the win condition isn't "have I solved this exact problem," it's "can I match it to one of these 16 templates and adapt it." That's the actual skill this book built. Good luck — and this maps well onto your existing backend strength: complexity reasoning and clean state management are things you already do daily in Laravel/FastAPI work, just applied to a narrower, interview-shaped set of problems now.

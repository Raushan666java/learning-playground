# Day 18 — Week 3 Review + Mock

---

## Learning Objectives
- Review all Week 3 topics
- Solve 5 mixed problems
- Practice under interview pressure

---

## Part 1: Week 3 Review (1 hour)

### Topics Covered
```
Day 13: Trees Basics
Day 14: BST + Advanced Traversal
Day 15: Graphs Basics
Day 16: Graph Algorithms
Day 17: Graph Advanced
```

### Day-by-Day Recap

| Day | Topic | Core Concept | Key Technique | Problems Solved |
|-----|-------|-------------|---------------|-----------------|
| 13 | Trees Basics | Binary tree node, height, balanced check | Recursive decomposition, base case at null | 5 |
| 14 | BST + Advanced Traversal | BST ordering invariant, inorder/preorder/postorder | Range validation for BST, Morris traversal | 5 |
| 15 | Graphs Basics | Adjacency list vs matrix, directed vs undirected | BFS with queue, DFS with stack/recursion | 5 |
| 16 | Graph Algorithms | Topological sort, shortest path, MST | Kahn's BFS topo sort, Dijkstra with heap | 5 |
| 17 | Graph Advanced | Union-Find, strongly connected components, bipartite | Path compression + union by rank, two-coloring | 5 |
| 18 | Review + Mock | Mixed tree and graph problems under pressure | Pattern selection from combined toolkit | 5 |

### Key Patterns
```
1. Tree Traversal
   - Inorder: Left -> Root -> Right
   - Preorder: Root -> Left -> Right
   - Postorder: Left -> Right -> Root
   - Level Order: BFS with queue

2. Graph Traversal
   - BFS: Queue, level order
   - DFS: Stack/Recursion, depth first

3. Graph Algorithms
   - Topological Sort: Task scheduling
   - Dijkstra: Shortest path
   - Union Find: Connected components
   - Kruskal/Prim: MST
```

### Time Complexity Summary
```
Algorithm           Time
─────────────────────────
Tree Traversal      O(n)
BFS/DFS             O(V + E)
Topological Sort    O(V + E)
Dijkstra            O((V + E) log V)
Union Find          O(alpha(n)) amortized
Kruskal             O(E log E)
Prim                O(E log V)
```

---

## Part 2: Pattern Cheat-Sheets

### Tree Traversal Cheat-Sheet

| Traversal | Order | Data Structure | Classic Use | Returns Sorted for BST |
|-----------|-------|---------------|-------------|----------------------|
| Inorder | Left, Root, Right | Stack or recursion | BST sorted output, validate BST | Yes |
| Preorder | Root, Left, Right | Stack or recursion | Serialize tree, copy/clone tree | No |
| Postorder | Left, Right, Root | Two stacks or one stack + reverse | Delete tree, compute disk usage | No |
| Level Order | Root, then level by level | Queue (BFS) | Level-wise processing, zigzag | No |
| Reverse Level | Bottom level up | Queue + stack reverse | Connect next pointers | No |
| Morris Inorder | Threading-based, O(1) space | No extra space | Interview O(1) space requirement | Yes |

### Tree Pattern Cookbook

| Problem Family | Technique | Key Insight | Time |
|---------------|-----------|-------------|------|
| Max Depth | Recursion: 1 + max(left, right) | Height is 0 at null, 1 at leaf | O(n) |
| Min Depth | BFS stops at first leaf | Shortest path to a leaf | O(n) |
| Diameter | Track max depth at each node | Diameter = left_depth + right_depth at node | O(n) |
| Path Sum | Recursion subtracting target | Match target at leaf nodes only | O(n) |
| LCA | Return node when p and q found in subtrees | First node where subtrees contain both | O(n) |
| Validate BST | Inorder traversal or range check | Every node must be within (min, max) | O(n) |
| Serialize/Deserialize | Preorder with marker for null | Non-null values then recurse left, right | O(n) |
| Construct from Traversals | Preorder root + inorder split | Root is first in preorder, split inorder by root | O(n) |
| Flatten to Linked List | Preorder without right pointers | Modify right pointers in preorder sequence | O(n) |
| Symmetric Tree | Mirror check: left.val == right.val | Recursively compare mirrored subtrees | O(n) |

### Graph Representation Comparison

| Property | Adjacency List | Adjacency Matrix |
|----------|---------------|-------------------|
| Space | O(V + E) | O(V^2) |
| Add edge | O(1) | O(1) |
| Remove edge | O(degree) | O(1) |
| Check edge | O(degree) | O(1) |
| Iterate neighbors | O(degree) | O(V) |
| Best for | Sparse graphs | Dense graphs |
| Memory waste | None | Yes if sparse |

### Graph Algorithm Cheat-Sheet

| Algorithm | Problem | Technique | Time | Space |
|-----------|---------|-----------|------|-------|
| BFS | Shortest path (unweighted) | Queue level-by-level | O(V + E) | O(V) |
| DFS | Cycle detection, connected components | Recursion or stack | O(V + E) | O(V) |
| Topo Sort (Kahn) | Task ordering, cycle detection | BFS with in-degree tracking | O(V + E) | O(V) |
| Topo Sort (DFS) | Task ordering | DFS with postorder reversal | O(V + E) | O(V) |
| Dijkstra | Shortest path (weighted, non-negative) | Priority queue relaxation | O((V+E) log V) | O(V) |
| Bellman-Ford | Shortest path (negative weights) | V-1 relaxation passes | O(V * E) | O(V) |
| Floyd-Warshall | All-pairs shortest path | DP over intermediate nodes | O(V^3) | O(V^2) |
| Kruskal | MST | Sort edges + union-find | O(E log E) | O(V) |
| Prim | MST | Priority queue growing tree | O(E log V) | O(V) |
| Union-Find | Connected components, cycle detection | Path compression + union by rank | O(alpha(n)) | O(V) |
| Two-Coloring | Bipartite check | BFS/DFS alternating colors | O(V + E) | O(V) |
| Tarjan | Strongly connected components | DFS with low-link values | O(V + E) | O(V) |

### DFS vs BFS Decision Guide

```
Need shortest path in unweighted graph?  -> BFS
Need to process level by level?           -> BFS
Need to explore all paths?                -> DFS
Need topological ordering?                -> DFS (postorder) or BFS (Kahn)
Need to detect cycle?                     -> DFS (visited states) or BFS (Kahn in-degree)
Graph is very deep, wide branching?       -> BFS (avoids stack overflow)
Need to find connected components?        -> DFS or BFS, either works
Memory is constrained?                    -> DFS (recursion stack vs full queue)
```

---

## Part 3: Mock Problems (3 hours)

### Problem 1: Maximum Depth of Binary Tree (Easy)
```
Find maximum depth of binary tree.

Input: [3, 9, 20, null, null, 15, 7]
Output: 3
```

**Solution O(n)**
```python
def max_depth(root):
    if not root:
        return 0
    
    return 1 + max(max_depth(root.left), max_depth(root.right))
```

### Problem 2: Validate Binary Search Tree (Medium)
```
Check if binary tree is valid BST.

Input: [2, 1, 3]
Output: true
```

**Solution O(n)**
```python
def is_valid_bst(root):
    def validate(node, low=float('-inf'), high=float('inf')):
        if not node:
            return True
        
        if node.data <= low or node.data >= high:
            return False
        
        return validate(node.left, low, node.data) and validate(node.right, node.data, high)
    
    return validate(root)
```

### Problem 3: Number of Islands (Medium)
```
Count number of islands in grid.

Input: grid = [
  ["1","1","1","1","0"],
  ["1","1","0","1","0"],
  ["1","1","0","0","0"],
  ["0","0","0","0","0"]
]
Output: 1
```

**Solution O(m * n)**
```python
def num_islands(grid):
    if not grid:
        return 0
    
    count = 0
    
    for i in range(len(grid)):
        for j in range(len(grid[0])):
            if grid[i][j] == '1':
                dfs(grid, i, j)
                count += 1
    
    return count

def dfs(grid, i, j):
    if i < 0 or i >= len(grid) or j < 0 or j >= len(grid[0]) or grid[i][j] != '1':
        return
    
    grid[i][j] = '0'
    
    dfs(grid, i + 1, j)
    dfs(grid, i - 1, j)
    dfs(grid, i, j + 1)
    dfs(grid, i, j - 1)
```

### Problem 4: Course Schedule (Medium)
```
Determine if you can finish all courses.

Input: numCourses = 2, prerequisites = [[1,0]]
Output: true
```

**Solution O(V + E)**
```python
from collections import deque

def can_finish(numCourses, prerequisites):
    graph = [[] for _ in range(numCourses)]
    in_degree = [0] * numCourses
    
    for course, prereq in prerequisites:
        graph[prereq].append(course)
        in_degree[course] += 1
    
    queue = deque([i for i in range(numCourses) if in_degree[i] == 0])
    count = 0
    
    while queue:
        node = queue.popleft()
        count += 1
        
        for neighbor in graph[node]:
            in_degree[neighbor] -= 1
            if in_degree[neighbor] == 0:
                queue.append(neighbor)
    
    return count == numCourses
```

### Problem 5: Lowest Common Ancestor of Binary Tree (Medium)
```
Find lowest common ancestor of two nodes.

Input: root = [3,5,1,6,2,0,8,null,null,7,4], p = 5, q = 1
Output: 3
```

**Solution O(n)**
```python
def lowest_common_ancestor(root, p, q):
    if not root or root == p or root == q:
        return root
    
    left = lowest_common_ancestor(root.left, p, q)
    right = lowest_common_ancestor(root.right, p, q)
    
    if left and right:
        return root
    
    return left or right
```

---

## Part 4: Must-Know Problems (12 Total)

### Problem 1: Maximum Depth of Binary Tree (LC 104)
**Approach:** Recursive DFS returning 1 + max of left and right subtree depths. Base case is None returning 0.
**Complexity:** O(n) time, O(h) space where h is height.
**Sketch:** `if not root: return 0; return 1 + max(maxDepth(root.left), maxDepth(root.right)).`

### Problem 2: Diameter of Binary Tree (LC 543)
**Approach:** At each node compute left_depth + right_depth and update global max. Return 1 + max(left, right) for parent use.
**Complexity:** O(n) time, O(h) space.
**Sketch:** `global diameter; at each node: diameter = max(diameter, left + right); return 1 + max(left, right).`

### Problem 3: Invert Binary Tree (LC 226)
**Approach:** Swap left and right children recursively. Base case at null.
**Complexity:** O(n) time, O(h) space.
**Sketch:** `if not root: return None; root.left, root.right = invert(root.right), invert(root.left); return root.`

### Problem 4: Subtree of Another Tree (LC 572)
**Approach:** For each node, check if the subtree rooted there is identical to the target tree using a helper is_same function.
**Complexity:** O(n * m) time, O(h) space.
**Sketch:** `for each node: if is_same(node, subRoot) return True; recurse left and right.`

### Problem 5: Binary Tree Level Order Traversal (LC 102)
**Approach:** BFS with queue. Process all nodes at current level, append children for next level.
**Complexity:** O(n) time, O(w) space where w is max width.
**Sketch:** `queue = [root]; while queue: level = []; for _ in range(len(queue)): pop, append children; result.append(level).`

### Problem 6: Validate BST (LC 98)
**Approach:** Recursive range check. Each node must be strictly between (low, high) bounds propagated from ancestors.
**Complexity:** O(n) time, O(h) space.
**Sketch:** `validate(node, low, high): if not node: True; if node.val <= low or >= high: False; recurse left with (low, node.val), right with (node.val, high).`

### Problem 7: Lowest Common Ancestor of BST (LC 235)
**Approach:** Walk from root: if both p and q are smaller, go left; if both larger, go right; otherwise root is LCA.
**Complexity:** O(h) time, O(1) space.
**Sketch:** `while root: if p.val < root.val and q.val < root.val: root = root.left; elif p.val > root.val and q.val > root.val: root = root.right; else: return root.`

### Problem 8: Number of Provinces (LC 547)
**Approach:** Union-Find merging cities connected by roads, then count distinct roots. Or DFS/BFS counting connected components.
**Complexity:** O(n^2 * alpha(n)) with Union-Find, O(n^2) with DFS.
**Sketch:** `for each unvisited node, run DFS/BFS and increment province count.`

### Problem 9: Number of Islands (LC 200)
**Approach:** Iterate grid; on finding '1', run DFS/BFS marking entire island as visited, increment count.
**Complexity:** O(m * n) time, O(m * n) worst-case space.
**Sketch:** `for each cell: if '1': dfs_mark_visited(cell); count += 1.`

### Problem 10: Course Schedule II (LC 210)
**Approach:** Topological sort via Kahn's algorithm. Track in-degrees, process zero in-degree nodes, append to result order.
**Complexity:** O(V + E) time, O(V + E) space.
**Sketch:** `build graph and in-degree array; BFS from zero-degree nodes; if result length < numCourses, cycle exists return [].`

### Problem 11: Clone Graph (LC 133)
**Approach:** BFS/DFS with hash map mapping original nodes to clones. For each neighbor, clone if not already cloned and recurse.
**Complexity:** O(V + E) time, O(V) space.
**Sketch:** `hashmap = {node: clone(node)}; BFS: for neighbor, if not in hashmap create and enqueue; connect clone neighbors.`

### Problem 12: Word Ladder (LC 127)
**Approach:** BFS from beginWord. At each step try all 26 letters for each position; if result is in wordList, enqueue. First reach is shortest.
**Complexity:** O(M^2 * N) where M is word length and N is word list size.
**Sketch:** `queue = [(beginWord, 1)]; visited = {beginWord}; BFS: for each position try a-z, if in wordList and not visited, enqueue and mark visited.`

---

## Part 5: Common Mistakes

1. **Confusing BST validation with simple left < root < right.** A valid BST requires the entire left subtree to be less and entire right subtree to be greater. Checking only immediate children fails on nested violations.

2. **Using adjacency matrix for sparse graphs.** A graph with 10,000 vertices and 20,000 edges wastes memory as a 10000x10000 matrix. Use adjacency list for sparse graphs.

3. **Forgetting to mark visited nodes in DFS.** Without a visited set or marker, DFS on graphs with cycles enters an infinite loop. Always track visited state.

4. **Mixing up directed and undirected edges.** In an undirected graph, adding an edge from u to v means adding both u->v and v->u. Forgetting one direction breaks degree counts and traversal.

5. **Returning early in recursive tree problems.** In problems like diameter or path-sum, returning immediately after finding one match skips other branches. Ensure the recursive function propagates useful information upward.

6. **Not handling disconnected graphs.** BFS or DFS from a single node only visits its component. For problems asking about the entire graph, loop through all nodes and start traversal from each unvisited one.

7. **Stack overflow from deep recursion on skewed trees.** A tree with 100,000 nodes in a line causes 100,000 recursive calls. Convert to iterative DFS or BFS for safety.

8. **Incorrect topological sort when cycle exists.** If Kahn's algorithm processes fewer than V nodes, a cycle is present. Returning an incomplete order instead of detecting the cycle is a common bug.

9. **Confusing LCA on BST with LCA on general binary tree.** BST LCA can use the ordering property for O(h) time. General tree LCA requires the full recursive search at O(n).

10. **Miscounting edges for in-degree in Kahn's algorithm.** Adding `in_degree[v] += 1` for each prerequisite edge is correct, but forgetting to account for all edges (especially in multi-prerequisite problems) leads to wrong ordering.

11. **Using BFS for path problems that need all paths.** BFS finds shortest path but does not enumerate all paths. For problems like "all paths from root to leaf", use DFS.

12. **Not resetting DFS state between independent traversals.** If you reuse a visited array across multiple BFS/DFS calls for counting components, make sure the visited state correctly reflects prior calls or use fresh state per call.

---

## Part 6: Mock Interview (1 hour)

### Mock Question 1
```
Given a binary tree, return the zigzag level order traversal.

Input: [3, 9, 20, null, null, 15, 7]
Output: [[3], [20, 9], [15, 7]]
```

**Solution O(n)**
```python
from collections import deque

def zigzag_level_order(root):
    if not root:
        return []
    
    result = []
    queue = deque([root])
    left_to_right = True
    
    while queue:
        level = []
        
        for _ in range(len(queue)):
            node = queue.popleft()
            
            if left_to_right:
                level.append(node.data)
            else:
                level.insert(0, node.data)
            
            if node.left:
                queue.append(node.left)
            if node.right:
                queue.append(node.right)
        
        result.append(level)
        left_to_right = not left_to_right
    
    return result
```

### Mock Question 2
```
Find the shortest path in a weighted graph.

Input: graph, start, end
Output: [path, distance]
```

**Solution O((V + E) log V)**
```python
import heapq

def shortest_path(graph, start, end):
    distances = {node: float('inf') for node in graph}
    distances[start] = 0
    previous = {node: None for node in graph}
    pq = [(0, start)]
    
    while pq:
        current_dist, current_node = heapq.heappop(pq)
        
        if current_dist > distances[current_node]:
            continue
        
        if current_node == end:
            path = []
            while current_node:
                path.append(current_node)
                current_node = previous[current_node]
            return path[::-1], current_dist
        
        for neighbor, weight in graph[current_node].items():
            distance = current_dist + weight
            
            if distance < distances[neighbor]:
                distances[neighbor] = distance
                previous[neighbor] = current_node
                heapq.heappush(pq, (distance, neighbor))
    
    return None, float('inf')
```

---

## Part 7: Weekly Quiz (5 MCQs)

**Q1.** What is the time complexity of inorder traversal of a binary tree with n nodes?
(a) O(n log n)
(b) O(n)
(c) O(log n)
(d) O(n^2)

**Answer: B**

**Q2.** In Kahn's topological sort algorithm, which data structure is used to process nodes with zero in-degree?
(a) Stack
(b) Priority Queue
(c) Queue
(d) Deque (both ends)

**Answer: C**

**Q3.** Why does Dijkstra's algorithm not work correctly with negative edge weights?
(a) It runs too slowly with negative weights.
(b) A node marked as visited may still have a shorter path through a negative edge discovered later.
(c) Negative edges cause infinite loops.
(d) The priority queue cannot handle negative values.

**Answer: B**

**Q4.** In a Union-Find data structure, what does path compression achieve?
(a) It reduces the number of union operations.
(b) It flattens the tree structure so that find operations become nearly O(1).
(c) It removes cycles from the graph.
(d) It sorts the elements by rank.

**Answer: B**

**Q5.** Which traversal of a BST produces values in sorted ascending order?
(a) Preorder
(b) Postorder
(c) Inorder
(d) Level order

**Answer: C**

---

## Part 8: Week 3 Summary

### Problems Solved
```
Day 13: 5 problems (Trees Basics)
Day 14: 5 problems (BST + Advanced Traversal)
Day 15: 5 problems (Graphs Basics)
Day 16: 5 problems (Graph Algorithms)
Day 17: 5 problems (Graph Advanced)
Day 18: 5 problems (Review + Mock)

Total: 30 problems
```

### Key Takeaways
```
1. Use recursion for tree problems
2. Use BFS for level order, shortest path
3. Use DFS for connected components
4. Use topological sort for scheduling
5. Use Union Find for connected components
```

### What to Review Next
- Revisit BST validation; make sure the range-based recursive approach is second nature.
- Practice Union-Find from scratch including path compression and union by rank implementations.
- Redo Dijkstra on paper with a 6-node weighted graph to verify the relaxation steps.
- Time yourself on 3 random tree problems; aim for under 15 minutes each.
- Study cycle detection in directed graphs using both DFS (three states) and Kahn's in-degree method.
- Move to Week 4: Dynamic Programming, which heavily uses subproblem decomposition learned here.

---

## Next Step

**Start Week 4: Dynamic Programming**

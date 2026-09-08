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

### Key Patterns
```
1. Tree Traversal
   - Inorder: Left → Root → Right
   - Preorder: Root → Left → Right
   - Postorder: Left → Right → Root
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
Union Find          O(α(n)) amortized
Kruskal             O(E log E)
Prim                O(E log V)
```

---

## Part 2: Mock Problems (3 hours)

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

**Solution O(m × n)**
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

## Part 3: Mock Interview (1 hour)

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

## Part 4: Week 3 Summary (30 minutes)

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

### Next Week Preview
```
Week 4: Dynamic Programming
- Memoization vs Tabulation
- 1D DP problems
- 2D DP problems
- Knapsack variations
```

---

## Next Step

**Start Week 4: Dynamic Programming**

Want me to create the detailed daily lessons?

# Day 15 — Graphs Basics

---

## Learning Objectives
- Understand Graph structure
- Master graph representation (Adjacency List)
- Learn BFS and DFS on graphs
- Practice with 5 problems

---

## Part 1: Graph Concept (1 hour)

### What is a Graph?
```
Graph: Collection of vertices (nodes) and edges

Vertices: A, B, C, D
Edges: (A,B), (A,C), (B,D), (C,D)

Undirected: A ↔ B
Directed: A → B
Weighted: A --5--> B
```

### Graph Terminology
```
Vertex: Node
Edge: Connection between vertices
Degree: Number of edges connected to vertex
Path: Sequence of vertices connected by edges
Cycle: Path that starts and ends at same vertex
Connected: Path exists between all pairs of vertices
```

---

## Part 2: Graph Representation (1 hour)

### Adjacency List
```python
# Using dictionary
graph = {
    'A': ['B', 'C'],
    'B': ['A', 'D'],
    'C': ['A', 'D'],
    'D': ['B', 'C']
}

# Or using list of lists
graph = [
    [1, 2],    # Node 0: connected to 1, 2
    [0, 3],    # Node 1: connected to 0, 3
    [0, 3],    # Node 2: connected to 0, 3
    [1, 2]     # Node 3: connected to 1, 2
]
```

### Adjacency Matrix
```python
# 2D array
#      0  1  2  3
matrix = [
    [0, 1, 1, 0],  # Node 0
    [1, 0, 0, 1],  # Node 1
    [1, 0, 0, 1],  # Node 2
    [0, 1, 1, 0]   # Node 3
]
```

---

## Part 3: BFS and DFS (1 hour)

### BFS on Graph
```python
from collections import deque

def bfs(graph, start):
    visited = set()
    queue = deque([start])
    visited.add(start)
    result = []
    
    while queue:
        node = queue.popleft()
        result.append(node)
        
        for neighbor in graph[node]:
            if neighbor not in visited:
                visited.add(neighbor)
                queue.append(neighbor)
    
    return result

# Test
graph = {
    'A': ['B', 'C'],
    'B': ['A', 'D'],
    'C': ['A', 'D'],
    'D': ['B', 'C']
}
print(bfs(graph, 'A'))  # ['A', 'B', 'C', 'D']
```

### DFS on Graph
```python
def dfs(graph, start, visited=None):
    if visited is None:
        visited = set()
    
    visited.add(start)
    result = [start]
    
    for neighbor in graph[start]:
        if neighbor not in visited:
            result.extend(dfs(graph, neighbor, visited))
    
    return result

# Test
graph = {
    'A': ['B', 'C'],
    'B': ['A', 'D'],
    'C': ['A', 'D'],
    'D': ['B', 'C']
}
print(dfs(graph, 'A'))  # ['A', 'B', 'D', 'C']
```

---

## Part 4: Problem Solving (2 hours)

### Problem 1: Number of Islands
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

### Problem 2: Flood Fill
```
Flood fill algorithm.

Input: image = [[1,1,1],[1,1,0],[1,0,1]], sr = 1, sc = 1, newColor = 2
Output: [[2,2,2],[2,2,0],[2,0,1]]
```

**Solution O(m × n)**
```python
def flood_fill(image, sr, sc, newColor):
    old_color = image[sr][sc]
    
    if old_color == newColor:
        return image
    
    def dfs(i, j):
        if i < 0 or i >= len(image) or j < 0 or j >= len(image[0]) or image[i][j] != old_color:
            return
        
        image[i][j] = newColor
        
        dfs(i + 1, j)
        dfs(i - 1, j)
        dfs(i, j + 1)
        dfs(i, j - 1)
    
    dfs(sr, sc)
    return image
```

### Problem 3: Clone Graph
```
Clone an undirected graph.

Input: adjList = [[2,4],[1,3],[2,4],[1,3]]
Output: [[2,4],[1,3],[2,4],[1,3]]
```

**Solution O(V + E)**
```python
def clone_graph(node):
    if not node:
        return None
    
    clones = {}
    
    def dfs(node):
        if node in clones:
            return clones[node]
        
        clone = Node(node.val)
        clones[node] = clone
        
        for neighbor in node.neighbors:
            clone.neighbors.append(dfs(neighbor))
        
        return clone
    
    return dfs(node)
```

### Problem 4: Course Schedule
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

### Problem 5: Number of Provinces
```
Find number of connected components.

Input: isConnected = [[1,1,0],[1,1,0],[0,0,1]]
Output: 2
```

**Solution O(n²)**
```python
def find_province(isConnected):
    n = len(isConnected)
    visited = set()
    count = 0
    
    def dfs(city):
        for neighbor in range(n):
            if isConnected[city][neighbor] == 1 and neighbor not in visited:
                visited.add(neighbor)
                dfs(neighbor)
    
    for city in range(n):
        if city not in visited:
            visited.add(city)
            dfs(city)
            count += 1
    
    return count
```

### Problem 6: Detect Cycle in Undirected Graph
```
Check if undirected graph contains a cycle.

Input: edges = [[0,1],[0,2],[1,2]]  → True
Input: edges = [[0,1],[0,2]]        → False
```

**Solution O(V + E) — DFS with parent**
```python
def has_cycle(graph):
    visited = set()
    def dfs(node, parent):
        visited.add(node)
        for neighbor in graph[node]:
            if neighbor not in visited:
                if dfs(neighbor, node):
                    return True
            elif neighbor != parent:   # back edge to non-parent
                return True
        return False
    for node in range(len(graph)):
        if node not in visited:
            if dfs(node, -1):
                return True
    return False
```

### Problem 7: Island Perimeter
```
Compute perimeter of the single island in grid.

Input: grid = [[0,1,0,0],[1,1,1,0],[0,1,0,0],[1,1,0,0]]
Output: 16
```

**Solution O(m×n)**
```python
def island_perimeter(grid):
    rows, cols = len(grid), len(grid[0])
    perimeter = 0
    for r in range(rows):
        for c in range(cols):
            if grid[r][c] == 1:
                perimeter += 4
                if r > 0 and grid[r-1][c] == 1:
                    perimeter -= 2
                if c > 0 and grid[r][c-1] == 1:
                    perimeter -= 2
    return perimeter
```

### Problem 8: Max Area of Island
```
Find largest connected region of 1s.

Input: grid = [[0,0,1,0,0],[1,1,0,0,0],[0,1,0,0,0]]
Output: 3
```

**Solution O(m×n)**
```python
def max_area_of_island(grid):
    def dfs(r, c):
        if r < 0 or r >= len(grid) or c < 0 or c >= len(grid[0]) or grid[r][c] == 0:
            return 0
        grid[r][c] = 0
        return 1 + dfs(r+1,c) + dfs(r-1,c) + dfs(r,c+1) + dfs(r,c-1)
    max_area = 0
    for r in range(len(grid)):
        for c in range(len(grid[0])):
            if grid[r][c] == 1:
                max_area = max(max_area, dfs(r, c))
    return max_area
```

---

## Part 5: Common Mistakes to Avoid

```python
# ❌ Mistake 1: Forgetting visited set in DFS/BFS → infinite loop on cycles
# Always mark visited before/at enqueue

# ❌ Mistake 2: Graph may be disconnected — iterate ALL nodes
# BFS/DFS from one start only covers one component

# ❌ Mistake 3: Undirected cycle detection — passing parent
# neighbor != parent else false positive on the edge you came from

# ❌ Mistake 4: Mutating grid (setting to '0') breaks flood fill retry
# For islands it's fine in-place, but track original if needed

# ❌ Mistake 5: Course schedule — order of prereq/course args
# graph[prereq].append(course) — build edges in correct direction
```

---

## Part 6: Interview Questions (30 minutes)

### Q1: What is a graph?
**Answer:** Collection of vertices (nodes) connected by edges. May be directed/undirected, weighted/unweighted.

### Q2: Adjacency list vs matrix?
**Answer:** List (dict of neighbor lists): space O(V+E), sparse-friendly. Matrix: O(1) edge check, space O(V²), better for dense graphs.

### Q3: BFS vs DFS?
**Answer:** BFS: level order, shortest path (queue). DFS: depth-first, recursion/stack, good for connectivity and cycles.

### Q4: How to detect cycle?
**Answer:** Directed: DFS with 3-state (0 unvisited, 1 visiting, 2 done); back edge to visiting → cycle. Undirected: DFS with parent; back edge to non-parent → cycle. Also Kahn's topo (BFS) count check.

### Q5: What is topological sort?
**Answer:** Linear ordering where all edges go earlier→later. Only for DAGs. Via Kahn's algorithm (BFS on in-degrees) or DFS postorder.

### Q6: Space/time complexity of BFS/DFS?
**Answer:** Both O(V+E) time. BFS space O(V) queue worst; DFS recursion O(V) stack worst.

### Q7: Which graph representation would you use on a flight network (sparse, 100k cities)?
**Answer:** Adjacency list — sparse-friendly, low memory. Matrix would be 10^10 cells.

### Q8: What's an adjacency list trade-off when checking if edge exists?
**Answer:** O(degree) lookup unless using sorted lists or sets per node.

### Q9: How to find connected components?
**Answer:** Loop over all nodes, BFS/DFS each unvisited node counts one component. Or Union-Find.

### Q10: When is BFS preferred over DFS?
**Answer:** Shortest path in unweighted graphs, level-order, when shallow solutions exist (uses less memory than DFS on wide/deep graphs).

---

## Part 7: 20+ Practice Problems

```
Easy/Medium:
1. Number of islands (LC 200)
2. Flood fill (LC 733)
3. Max area of island (LC 695)
4. Number of provinces (LC 547)
5. Island perimeter (LC 463)
6. Clone graph (LC 133)
7. Course schedule (LC 207)
8. Course schedule II (LC 210)

Medium:
9. Rotting oranges (LC 994)
10. Walls and gates (LC 286)
11. Surrounded regions (LC 130)
12. Pacific Atlantic water flow (LC 417)
13. Graph valid tree (LC 261)
14. Number of connected components (LC 323)
15. Oranges/min steps (LC 994)

Hard:
16. Alien dictionary (LC 269)
17. Critical connections (LC 1192)
18. Longest increasing path (LC 329)
19. Word ladder (LC 127)
20. Minimum height trees (LC 310)
```

---

## Summary

```
Today's Topics:
- Graph basics and representation
- BFS and DFS on graphs
- Cycle detection, connected components
- 8 problems solved

Key Takeaways:
- Use adjacency list for sparse graphs
- Use BFS for shortest path
- Use DFS for connected components and cycles
- Loop all nodes for disconnected graphs
- Detect cycle: parent tracking (undirected), 3-state (directed)
```

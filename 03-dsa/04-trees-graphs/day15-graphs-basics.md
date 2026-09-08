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

---

## Part 5: Interview Questions (30 minutes)

### Q1: What is a graph?
**Answer:** Collection of vertices connected by edges.

### Q2: Adjacency list vs matrix?
**Answer:** List: space efficient for sparse. Matrix: O(1) edge check.

### Q3: BFS vs DFS?
**Answer:** BFS: level order, shortest path. DFS: depth first, uses stack/recursion.

### Q4: How to detect cycle?
**Answer:** DFS with visited state (0=unvisited, 1=visiting, 2=visited).

### Q5: What is topological sort?
**Answer:** Linear ordering of vertices such that all edges go from earlier to later.

---

## Summary

```
Today's Topics:
- Graph basics
- BFS and DFS on graphs
- 5 problems solved

Key Takeaways:
- Use adjacency list for sparse graphs
- Use BFS for shortest path
- Use DFS for connected components
```

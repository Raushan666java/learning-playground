## Chapter 8: Graphs

### 8.1 Theory
The single highest-leverage graph skill is knowing WHICH traversal to reach for:
- **BFS** — shortest path in an unweighted graph, "minimum steps," multi-source spread problems (rotting oranges).
- **DFS** — connectivity, exhaustive exploration, cycle detection in simple cases, island-counting.
- **Union-Find** — dynamic connectivity, "will these become connected," redundant-edge detection.
- **Topological Sort (Kahn's/BFS)** — dependency ordering, cycle detection in directed graphs (course prerequisites).
- **Dijkstra** — shortest path with weighted edges (non-negative weights).

**Company signal:** Graphs are the single most feared chapter for most candidates and the single biggest differentiator at product companies — Google, Meta, and Amazon lean heavily on graph problems for Medium-Hard rounds. Grid-based BFS/DFS (Number of Islands variants) is the most common entry point.

### 8.2 Templates
```python
from collections import defaultdict, deque

def bfs_template(graph, start):
    visited = {start}
    queue = deque([start])
    while queue:
        node = queue.popleft()
        for neighbor in graph[node]:
            if neighbor not in visited:
                visited.add(neighbor)
                queue.append(neighbor)

def dfs_template(graph, node, visited):
    visited.add(node)
    for neighbor in graph[node]:
        if neighbor not in visited:
            dfs_template(graph, neighbor, visited)

class UnionFind:
    def __init__(self, n):
        self.parent = list(range(n))
        self.rank = [0] * n
    def find(self, x):
        if self.parent[x] != x:
            self.parent[x] = self.find(self.parent[x])
        return self.parent[x]
    def union(self, x, y):
        rx, ry = self.find(x), self.find(y)
        if rx == ry: return False
        if self.rank[rx] < self.rank[ry]: rx, ry = ry, rx
        self.parent[ry] = rx
        if self.rank[rx] == self.rank[ry]: self.rank[rx] += 1
        return True
```

### 8.3 Full Solutions

**Problem 113: Number of Islands**
```python
def num_islands(grid):
    if not grid: return 0
    rows, cols = len(grid), len(grid[0])
    count = 0
    def dfs(r, c):
        if r < 0 or r >= rows or c < 0 or c >= cols or grid[r][c] != '1':
            return
        grid[r][c] = '0'
        dfs(r+1,c); dfs(r-1,c); dfs(r,c+1); dfs(r,c-1)
    for r in range(rows):
        for c in range(cols):
            if grid[r][c] == '1':
                count += 1
                dfs(r, c)
    return count
```
Time O(rows·cols), Space O(rows·cols) worst case.

---

**Problem 114: Course Schedule (cycle detection via topological sort)**
```python
from collections import defaultdict, deque

def can_finish(num_courses, prerequisites):
    graph = defaultdict(list)
    in_degree = [0] * num_courses
    for course, prereq in prerequisites:
        graph[prereq].append(course)
        in_degree[course] += 1
    queue = deque([c for c in range(num_courses) if in_degree[c] == 0])
    completed = 0
    while queue:
        course = queue.popleft()
        completed += 1
        for nxt in graph[course]:
            in_degree[nxt] -= 1
            if in_degree[nxt] == 0:
                queue.append(nxt)
    return completed == num_courses
```
Time O(V+E), Space O(V+E). **Pattern:** Kahn's algorithm — if we can't process all nodes, a cycle exists.

---

**Problem 115: Clone Graph**
```python
class Node:
    def __init__(self, val=0, neighbors=None):
        self.val = val
        self.neighbors = neighbors or []

def clone_graph(node):
    if not node: return None
    visited = {}
    def dfs(n):
        if n in visited: return visited[n]
        copy = Node(n.val)
        visited[n] = copy
        for nb in n.neighbors:
            copy.neighbors.append(dfs(nb))
        return copy
    return dfs(node)
```
Time O(V+E), Space O(V).

---

**Problem 116: Word Ladder (BFS shortest transformation)**
```python
from collections import deque

def ladder_length(begin_word, end_word, word_list):
    words = set(word_list)
    if end_word not in words: return 0
    queue = deque([(begin_word, 1)])
    while queue:
        word, steps = queue.popleft()
        if word == end_word:
            return steps
        for i in range(len(word)):
            for c in 'abcdefghijklmnopqrstuvwxyz':
                next_word = word[:i] + c + word[i+1:]
                if next_word in words:
                    words.remove(next_word)
                    queue.append((next_word, steps + 1))
    return 0
```
Time O(M²·N) where M=word length, N=word list size. Space O(M·N). **Pattern:** BFS over an implicit graph where edges = "differs by one letter."

---

**Problem 117: Network Delay Time (Dijkstra's Algorithm)**
```python
import heapq
from collections import defaultdict

def network_delay_time(times, n, k):
    graph = defaultdict(list)
    for u, v, w in times:
        graph[u].append((v, w))

    dist = {}
    heap = [(0, k)]
    while heap:
        d, node = heapq.heappop(heap)
        if node in dist:
            continue
        dist[node] = d
        for neighbor, weight in graph[node]:
            if neighbor not in dist:
                heapq.heappush(heap, (d + weight, neighbor))

    return max(dist.values()) if len(dist) == n else -1
```
Time O(E log V), Space O(V+E). **Pattern:** Dijkstra — always expand the currently-closest unvisited node using a min-heap.

---

**Problem 118: Redundant Connection (Union-Find)**
```python
def find_redundant_connection(edges):
    n = len(edges)
    parent = list(range(n + 1))
    def find(x):
        while parent[x] != x:
            parent[x] = parent[parent[x]]
            x = parent[x]
        return x
    for u, v in edges:
        ru, rv = find(u), find(v)
        if ru == rv:
            return [u, v]
        parent[ru] = rv
    return []
```
Time O(E · α(n)) ≈ O(E), Space O(n). **Pattern:** the edge that connects two already-connected nodes is the redundant one.

### 8.4 Quick-Fire List
119. Max Area of Island — same DFS as #113, track size instead of count
120. Rotting Oranges — multi-source BFS starting from all rotten cells simultaneously
121. Pacific Atlantic Water Flow — reverse-thinking DFS from both ocean borders inward, intersect results
122. Surrounded Regions — DFS from border 'O's first to mark safe cells, then flip the rest
123. Graph Valid Tree — Union-Find, valid tree iff exactly n-1 edges AND fully connected
124. Number of Connected Components — Union-Find, count distinct roots
125. Accounts Merge — Union-Find on emails, then group by root
126. Course Schedule II (return the actual order) — same as #114, but collect the order
127. Alien Dictionary — build graph from adjacent word comparisons, topological sort
128. Cheapest Flights Within K Stops — Bellman-Ford style relaxation limited to K iterations
129. Is Graph Bipartite — BFS/DFS 2-coloring, fail if adjacent same color
130. Critical Connections (bridges) — Tarjan's algorithm with discovery/low-link times
131. Minimum Spanning Tree (Kruskal's) — sort edges by weight, Union-Find to avoid cycles
132. Reconstruct Itinerary — Hierholzer's algorithm for Eulerian path
133. Shortest Path in Binary Matrix — BFS on grid with 8-directional movement
134. Walls and Gates — multi-source BFS from all gates simultaneously

---

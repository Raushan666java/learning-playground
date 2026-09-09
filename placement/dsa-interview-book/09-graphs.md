## Chapter 8: Graphs

### 8.1 Theory

Graphs are the single most versatile data structure in algorithmic interviews. A graph G = (V, E) consists of vertices (nodes) and edges (connections). Every social network, road map, dependency graph, and state machine is a graph underneath. Mastering graphs means mastering the single most feared and most differentiating chapter for product-company interviews.

**When to use which traversal:**
- **BFS** — shortest path in an unweighted graph, "minimum steps," multi-source spread problems (rotting oranges), level-order processing.
- **DFS** — connectivity, exhaustive exploration, cycle detection, island-counting, path existence, topological sort (recursive variant).
- **Union-Find** — dynamic connectivity, "will these become connected," redundant-edge detection, connected-components counting.
- **Topological Sort (Kahn's / BFS)** — dependency ordering, cycle detection in directed graphs, course prerequisites.
- **Dijkstra** — shortest path with weighted edges (non-negative weights only).

**Graph representations:**

| Representation | Space | Add Edge | Check Edge | Iterate Neighbors | Best For |
|---|---|---|---|---|---|
| Adjacency List (dict) | O(V + E) | O(1) | O(degree) | O(degree) | Sparse graphs, most interviews |
| Adjacency Matrix | O(V^2) | O(1) | O(1) | O(V) | Dense graphs, quick edge lookup |
| Edge List | O(E) | O(1) | O(E) | O(E) | Kruskal's MST, Union-Find input |

```python
# Adjacency list from edge list
from collections import defaultdict

def build_adj_list(n, edges):
    graph = defaultdict(list)
    for u, v in edges:
        graph[u].append(v)
        graph[v].append(u)  # remove this line for directed graphs
    return graph

# Adjacency matrix from edge list
def build_adj_matrix(n, edges):
    matrix = [[0] * n for _ in range(n)]
    for u, v in edges:
        matrix[u][v] = 1
        matrix[v][u] = 1  # remove for directed
    return matrix
```

**Directed vs Undirected:**
- Directed: edges have direction (prerequisites, followers). In-degree matters for topological sort.
- Undirected: edges are bidirectional (roads, friendships). Union-Find is natural here.

**Cyclic vs Acyclic:**
- Directed Acyclic Graph (DAG): admits topological ordering. Cycle detection = can we topo-sort all nodes?
- Undirected cycle: detected during DFS when you revisit an already-visited node that is NOT the parent.

**Company signal:** Graphs are the single biggest differentiator at product companies — Google, Meta, and Amazon lean heavily on graph problems for Medium-Hard rounds. Grid-based BFS/DFS (Number of Islands variants) is the most common entry point. Union-Find and Topological Sort are the most common follow-up patterns.

### 8.2 Templates

```python
from collections import defaultdict, deque

# ============ BFS (iterative — the standard) ============
def bfs_template(graph, start):
    visited = {start}
    queue = deque([start])
    while queue:
        node = queue.popleft()
        for neighbor in graph[node]:
            if neighbor not in visited:
                visited.add(neighbor)
                queue.append(neighbor)

# ============ BFS with distance tracking ============
def bfs_distance(graph, start):
    dist = {start: 0}
    queue = deque([start])
    while queue:
        node = queue.popleft()
        for neighbor in graph[node]:
            if neighbor not in dist:
                dist[neighbor] = dist[node] + 1
                queue.append(neighbor)
    return dist

# ============ DFS (recursive) ============
def dfs_template(graph, node, visited):
    visited.add(node)
    for neighbor in graph[node]:
        if neighbor not in visited:
            dfs_template(graph, neighbor, visited)

# ============ DFS (iterative with explicit stack) ============
def dfs_iterative(graph, start):
    visited = set()
    stack = [start]
    while stack:
        node = stack.pop()
        if node in visited:
            continue
        visited.add(node)
        for neighbor in reversed(graph[node]):
            if neighbor not in visited:
                stack.append(neighbor)

# ============ Cycle detection in undirected graph ============
def has_cycle_undirected(graph, n):
    visited = set()
    def dfs(node, parent):
        visited.add(node)
        for neighbor in graph[node]:
            if neighbor not in visited:
                if dfs(neighbor, node):
                    return True
            elif neighbor != parent:
                return True
        return False
    for i in range(n):
        if i not in visited:
            if dfs(i, -1):
                return True
    return False

# ============ Topological Sort — Kahn's Algorithm (BFS) ============
def topological_sort_kahn(n, edges):
    graph = defaultdict(list)
    in_degree = [0] * n
    for u, v in edges:
        graph[u].append(v)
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
    return order if len(order) == n else []  # empty = cycle exists

# ============ Topological Sort — DFS variant ============
def topological_sort_dfs(n, edges):
    graph = defaultdict(list)
    for u, v in edges:
        graph[u].append(v)
    visited = [0] * n  # 0=unvisited, 1=visiting, 2=done
    order = []
    def dfs(node):
        visited[node] = 1
        for neighbor in graph[node]:
            if visited[neighbor] == 0:
                if not dfs(neighbor):
                    return False
            elif visited[neighbor] == 1:
                return False  # cycle
        visited[node] = 2
        order.append(node)
        return True
    for i in range(n):
        if visited[i] == 0:
            if not dfs(i):
                return []
    return order[::-1]

# ============ Union-Find with path compression + rank ============
class UnionFind:
    def __init__(self, n):
        self.parent = list(range(n))
        self.rank = [0] * n
        self.components = n
    def find(self, x):
        if self.parent[x] != x:
            self.parent[x] = self.find(self.parent[x])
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
        self.components -= 1
        return True
    def connected(self, x, y):
        return self.find(x) == self.find(y)
```

### 8.3 Full Solutions

**Problem 113: Number of Islands**
```python
def num_islands(grid):
    if not grid:
        return 0
    rows, cols = len(grid), len(grid[0])
    count = 0

    def dfs(r, c):
        if r < 0 or r >= rows or c < 0 or c >= cols or grid[r][c] != '1':
            return
        grid[r][c] = '0'
        dfs(r + 1, c)
        dfs(r - 1, c)
        dfs(r, c + 1)
        dfs(r, c - 1)

    for r in range(rows):
        for c in range(cols):
            if grid[r][c] == '1':
                count += 1
                dfs(r, c)
    return count
```
Time O(rows * cols), Space O(rows * cols) worst case for recursion stack. **Pattern:** when you see a grid with "count the groups of connected cells" phrasing, it is always DFS/BFS flood-fill from every unvisited cell. Mark visited by either mutating the grid (set to '0') or using a separate visited set.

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
Time O(V+E), Space O(V+E). **Pattern:** Kahn's algorithm — if we can't process all nodes, a cycle exists. Every dependency (edge) consumes one in-degree; nodes with zero in-degree have no unmet prerequisites.

---

**Problem 115: Clone Graph**
```python
class Node:
    def __init__(self, val=0, neighbors=None):
        self.val = val
        self.neighbors = neighbors or []

def clone_graph(node):
    if not node:
        return None
    visited = {}

    def dfs(n):
        if n in visited:
            return visited[n]
        copy = Node(n.val)
        visited[n] = copy
        for nb in n.neighbors:
            copy.neighbors.append(dfs(nb))
        return copy

    return dfs(node)
```
Time O(V+E), Space O(V). **Pattern:** DFS with a visited map — the map stores original-to-clone mapping so we never clone the same node twice. This is the standard "deep copy a graph" technique.

---

**Problem 116: Word Ladder (BFS shortest transformation)**
```python
from collections import deque

def ladder_length(begin_word, end_word, word_list):
    words = set(word_list)
    if end_word not in words:
        return 0
    queue = deque([(begin_word, 1)])
    while queue:
        word, steps = queue.popleft()
        if word == end_word:
            return steps
        for i in range(len(word)):
            for c in 'abcdefghijklmnopqrstuvwxyz':
                next_word = word[:i] + c + word[i + 1:]
                if next_word in words:
                    words.remove(next_word)
                    queue.append((next_word, steps + 1))
    return 0
```
Time O(M^2 * N) where M = word length, N = word list size. Space O(M * N). **Pattern:** BFS over an implicit graph where edges = "differs by one letter." BFS guarantees the first time we reach end_word is the shortest path. Removing visited words from the set prevents revisiting.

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
Time O(E log V), Space O(V+E). **Pattern:** Dijkstra — always expand the currently-closest unvisited node using a min-heap. Skip stale heap entries (already visited nodes). Return max distance if all nodes reached, else -1.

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
Time O(E * alpha(n)) ~ O(E), Space O(n). **Pattern:** the edge that connects two already-connected nodes is the redundant one. Union-Find detects this in near-constant time per edge via path compression.

---

**Problem 119: Rotting Oranges (Multi-Source BFS)**
```python
from collections import deque

def oranges_rotting(grid):
    rows, cols = len(grid), len(grid[0])
    queue = deque()
    fresh = 0
    for r in range(rows):
        for c in range(cols):
            if grid[r][c] == 2:
                queue.append((r, c, 0))
            elif grid[r][c] == 1:
                fresh += 1
    if fresh == 0:
        return 0
    minutes = 0
    while queue:
        r, c, t = queue.popleft()
        for dr, dc in [(1, 0), (-1, 0), (0, 1), (0, -1)]:
            nr, nc = r + dr, c + dc
            if 0 <= nr < rows and 0 <= nc < cols and grid[nr][nc] == 1:
                grid[nr][nc] = 2
                fresh -= 1
                queue.append((nr, nc, t + 1))
                minutes = t + 1
    return minutes if fresh == 0 else -1
```
Time O(rows * cols), Space O(rows * cols). **Pattern:** multi-source BFS — push ALL rotten oranges into the queue simultaneously, then BFS outward. The last level reached = minimum minutes. If fresh oranges remain unrotted, return -1.

---

**Problem 120: Pacific Atlantic Water Flow**
```python
def pacific_atlantic(heights):
    rows, cols = len(heights), len(heights[0])
    pacific = set()
    atlantic = set()

    def dfs(r, c, visited, prev_height):
        if (r, c) in visited or heights[r][c] < prev_height:
            return
        visited.add((r, c))
        for dr, dc in [(1, 0), (-1, 0), (0, 1), (0, -1)]:
            nr, nc = r + dr, c + dc
            if 0 <= nr < rows and 0 <= nc < cols:
                dfs(nr, nc, visited, heights[r][c])

    for r in range(rows):
        dfs(r, 0, pacific, heights[r][0])
        dfs(r, cols - 1, atlantic, heights[r][cols - 1])
    for c in range(cols):
        dfs(0, c, pacific, heights[0][c])
        dfs(rows - 1, c, atlantic, heights[rows - 1][c])

    return [[r, c] for r, c in pacific & atlantic]
```
Time O(rows * cols), Space O(rows * cols). **Pattern:** reverse-thinking — instead of "can water flow from cell to ocean," compute "which cells can reach each ocean" by DFS from the ocean borders inward (water flows downhill, so we traverse from low to high).

---

**Problem 121: Number of Connected Components (Union-Find)**
```python
def count_components(n, edges):
    uf = UnionFind(n)
    for u, v in edges:
        uf.union(u, v)
    return uf.components
```
Time O(E * alpha(n)), Space O(n). **Pattern:** each successful union reduces the component count by one. Start with n components (each node isolated), process all edges, return the remaining count.

---

**Problem 122: Course Schedule II (return the actual topological order)**
```python
from collections import defaultdict, deque

def find_order(num_courses, prerequisites):
    graph = defaultdict(list)
    in_degree = [0] * num_courses
    for course, prereq in prerequisites:
        graph[prereq].append(course)
        in_degree[course] += 1
    queue = deque([c for c in range(num_courses) if in_degree[c] == 0])
    order = []
    while queue:
        course = queue.popleft()
        order.append(course)
        for nxt in graph[course]:
            in_degree[nxt] -= 1
            if in_degree[nxt] == 0:
                queue.append(nxt)
    return order if len(order) == num_courses else []
```
Time O(V+E), Space O(V+E). **Pattern:** same as Course Schedule I but collect the order of popped nodes. Empty result = cycle exists (some courses can never be completed).

---

**Problem 123: Shortest Path in Unweighted Graph (BFS)**
```python
from collections import defaultdict, deque

def shortest_path(n, edges, start, end):
    graph = defaultdict(list)
    for u, v in edges:
        graph[u].append(v)
        graph[v].append(u)
    dist = {start: 0}
    prev = {start: None}
    queue = deque([start])
    while queue:
        node = queue.popleft()
        if node == end:
            break
        for neighbor in graph[node]:
            if neighbor not in dist:
                dist[neighbor] = dist[node] + 1
                prev[neighbor] = node
                queue.append(neighbor)
    if end not in dist:
        return -1, []
    path = []
    node = end
    while node is not None:
        path.append(node)
        node = prev[node]
    return dist[end], path[::-1]
```
Time O(V+E), Space O(V+E). **Pattern:** BFS on an unweighted graph gives shortest path by definition — the first time we reach a node, that is the shortest distance. Track predecessors to reconstruct the actual path.

### 8.4 Quick-Fire List
124. Max Area of Island — same DFS as #113, track size instead of count
125. Surrounded Regions — DFS from border 'O's first to mark safe cells, then flip the rest
126. Graph Valid Tree — Union-Find, valid tree iff exactly n-1 edges AND fully connected
127. Accounts Merge — Union-Find on emails, then group by root
128. Alien Dictionary — build graph from adjacent word comparisons, topological sort
129. Cheapest Flights Within K Stops — Bellman-Ford style relaxation limited to K iterations
130. Is Graph Bipartite — BFS/DFS 2-coloring, fail if adjacent same color
131. Critical Connections (bridges) — Tarjan's algorithm with discovery/low-link times
132. Minimum Spanning Tree (Kruskal's) — sort edges by weight, Union-Find to avoid cycles
133. Reconstruct Itinerary — Hierholzer's algorithm for Eulerian path
134. Walls and Gates — multi-source BFS from all gates simultaneously
135. Number of Provinces — Union-Find or DFS on adjacency matrix
136. Evaluate Division — build weighted graph, DFS/BFS to find path product

---

### 8.5 Edge Cases

- **Empty graph (V=0 or E=0):** BFS/DFS should return immediately or return 0 components. Always check `if not graph` or `if n == 0` at the start.
- **Disconnected graph:** not every node is reachable from every other node. BFS/DFS from a single source may miss nodes — always iterate over all nodes to handle disconnected components.
- **Single node, no edges:** valid graph with 1 component. Edge case for Union-Find (no unions needed).
- **Self-loops:** an edge from a node to itself. In cycle detection, a self-loop is a cycle. In topological sort, it prevents any valid ordering.
- **Parallel edges:** multiple edges between the same two nodes. Union-Find handles this naturally (second union returns False). Adjacency list will have duplicate entries.
- **Directed vs undirected confusion:** forgetting to add reverse edges for undirected graphs is the most common bug. Double-check the problem statement.
- **Grid boundaries:** in grid DFS/BFS, always check `0 <= r < rows` and `0 <= c < cols` before accessing neighbors.

### 8.6 Common Mistakes

1. **Forgetting to mark visited before enqueueing (BFS) or before recursive calls (DFS).** In BFS, if you mark only after dequeueing, the same node can be added to the queue multiple times by different neighbors. Mark on enqueue.
2. **Mutating the input graph for visited tracking.** Using `grid[r][c] = '0'` works for Number of Islands but destroys the original data. If the caller needs the grid unchanged, use a separate visited set.
3. **Confusing directed and undirected in adjacency list construction.** For undirected graphs, add both `u->v` and `v->u`. For directed, only `u->v`.
4. **Off-by-one in grid DFS boundary checks.** Use `<` and `>=` correctly: `r < 0 or r >= rows or c < 0 or c >= cols`.
5. **Not handling disconnected graphs in topological sort.** Kahn's algorithm must initialize the queue with ALL zero-in-degree nodes, not just one.
6. **Returning visited.size() instead of checking if all nodes were processed** in topological sort cycle detection. If `len(order) < n`, a cycle exists.
7. **Stack overflow from deep recursion on large grids.** Python's default recursion limit is 1000. For grids larger than ~30x30, use iterative DFS or increase the limit with `sys.setrecursionlimit(10000)`.
8. **Using a set for Union-Find without path compression.** Without path compression, find() degrades to O(n) per call. Always use path compression (and ideally rank/size union).

### 8.7 Mock Interview Tips

- **State the approach before coding.** "I'll use BFS from all fresh cells simultaneously — this is a multi-source BFS problem where the answer is the last level we process."
- **Clarify directed vs undirected.** This changes the entire adjacency list construction and cycle detection approach.
- **State time/space complexity before writing code.** "BFS on a graph with V vertices and E edges is O(V+E) time and O(V) space for the visited set."
- **Trace a small example on the whiteboard.** Before coding, walk through a 3x3 grid or 4-node graph to confirm your approach handles the key cases.
- **Mention the trade-off between DFS and BFS.** DFS uses less explicit space (call stack vs queue) but BFS is correct for shortest path in unweighted graphs. This shows depth of understanding.
- **For follow-up questions,** be ready to adapt: "What if edges had weights?" shifts you to Dijkstra. "What if we need to find bridges?" shifts you to Tarjan's.

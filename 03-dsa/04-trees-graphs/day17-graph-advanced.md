# Day 17 — Graph Advanced

---

## Learning Objectives
- Master advanced graph algorithms
- Learn Union Find with path compression and union by rank
- Learn shortest-path algorithms (Dijkstra, Bellman-Ford, Floyd-Warshall)
- Learn Minimum Spanning Tree (Prim and Kruskal)
- Learn Topological Sort (Kahn's algorithm)
- Practice with 5 problems

---

## Part 1: Union Find (1 hour)

### What is Union Find?
```
Union Find: Disjoint Set data structure

Operations:
- Find: Determine which set an element belongs to
- Union: Merge two sets into one

Used for:
- Connected components
- Cycle detection
- Kruskal's MST
```

### Union Find Implementation
```python
class UnionFind:
    def __init__(self, n):
        self.parent = list(range(n))
        self.rank = [0] * n
    
    def find(self, x):
        if self.parent[x] != x:
            self.parent[x] = self.find(self.parent[x])
        return self.parent[x]
    
    def union(self, x, y):
        px, py = self.find(x), self.find(y)
        
        if px == py:
            return False
        
        if self.rank[px] < self.rank[py]:
            px, py = py, px
        
        self.parent[py] = px
        
        if self.rank[px] == self.rank[py]:
            self.rank[px] += 1
        
        return True
```

### Path Compression Explained

Without path compression, a chain of unions creates a degenerate tree of height O(n). Each `find()` then walks the entire chain: O(n) per operation.

Path compression flattens the tree during each `find()` by making every node on the path point directly to the root. After calling `find(x)`, all ancestors of `x` become direct children of the root. This means subsequent `find()` calls are O(1).

```python
# Without path compression — worst case chain
# 0 -> 1 -> 2 -> 3 -> 4   (find(4) walks 4 links)

# After find(4) with path compression:
# 0 -> root
# 1 -> root
# 2 -> root
# 3 -> root
# 4 -> root
```

### Union by Rank Explained

Union by rank always attaches the shorter tree under the taller one, keeping the overall tree height O(log n). Without it, arbitrary attachment can create height O(n).

Combined with path compression, the amortized cost per operation is O(alpha(n)) where alpha is the inverse Ackermann function — effectively constant for all practical n (alpha(10^80) <= 4).

### Complexity Proof Intuition

Without optimizations: n unions + n finds = O(n^2).
With path compression alone: O(n log n).
With both path compression + union by rank: O(n * alpha(n)) = O(n) practically.

The inverse Ackermann function grows so slowly that for any conceivable input size, alpha(n) <= 4. This is why Union Find is considered "near constant time" amortized.

### Quick Sanity Check
```python
uf = UnionFind(5)
# Union: (0,1), (2,3), (1,3) -> merges {0,1,2,3}
uf.union(0, 1)   # True
uf.union(2, 3)   # True
uf.union(1, 3)   # True — merges the two sets
uf.union(0, 2)   # False — already in the same set (cycle!)
```

---

## Part 2: Shortest-Path Algorithms (1.5 hours)

### Dijkstra's Algorithm — Single-Source, Non-Negative Weights

```python
import heapq

def dijkstra(graph, source):
    dist = {node: float('inf') for node in graph}
    dist[source] = 0
    prev = {node: None for node in graph}
    heap = [(0, source)]
    
    while heap:
        d, u = heapq.heappop(heap)
        if d > dist[u]:
            continue
        for v, weight in graph[u]:
            if dist[u] + weight < dist[v]:
                dist[v] = dist[u] + weight
                prev[v] = u
                heapq.heappush(heap, (dist[v], v))
    
    return dist, prev
```

**When to use:** Non-negative edge weights, single-source shortest path.
**Complexity:** O((V + E) log V) with binary heap.
**Key insight:** Greedy — always processes the closest unvisited node. Once a node is popped from the heap, its distance is finalized (only true with non-negative weights).

### Bellman-Ford — Handles Negative Weights

```python
def bellman_ford(vertices, edges, source):
    dist = [float('inf')] * vertices
    dist[source] = 0
    prev = [-1] * vertices
    
    # Relax all edges V-1 times
    for _ in range(vertices - 1):
        for u, v, w in edges:
            if dist[u] != float('inf') and dist[u] + w < dist[v]:
                dist[v] = dist[u] + w
                prev[v] = u
    
    # Check for negative cycle
    for u, v, w in edges:
        if dist[u] != float('inf') and dist[u] + w < dist[v]:
            return None, None  # negative cycle detected
    
    return dist, prev
```

**When to use:** Graphs with negative edge weights (but no negative cycles).
**Complexity:** O(V * E).
**Key insight:** Repeatedly relaxes all edges. After V-1 passes, shortest paths are guaranteed to exist (longest possible simple path has V-1 edges). The V-th pass detects negative cycles.

### Floyd-Warshall — All-Pairs Shortest Path

```python
def floyd_warshall(n, edges):
    # Initialize distance matrix
    dist = [[float('inf')] * n for _ in range(n)]
    for i in range(n):
        dist[i][i] = 0
    for u, v, w in edges:
        dist[u][v] = w
    
    # DP: try every node as an intermediate
    for k in range(n):
        for i in range(n):
            for j in range(n):
                if dist[i][k] + dist[k][j] < dist[i][j]:
                    dist[i][j] = dist[i][k] + dist[k][j]
    
    return dist
```

**When to use:** All-pairs shortest paths, small dense graphs (V <= 500).
**Complexity:** O(V^3).
**Key insight:** Three nested loops — for each intermediate node k, check if going through k gives a shorter path from i to j. Beautifully simple DP.

### Comparison Table

| Algorithm | Source | Weights | Negative cycles | Complexity | Best for |
|---|---|---|---|---|---|
| Dijkstra | single | non-negative | N/A | O((V+E) log V) | Sparse, non-negative |
| Bellman-Ford | single | any | detects them | O(V * E) | Negative weights |
| Floyd-Warshall | all-pairs | any | detects them | O(V^3) | Dense, all-pairs |
| BFS | single | unweighted | N/A | O(V+E) | Unweighted graphs |

---

## Part 3: Topological Sort — Kahn's Algorithm (30 minutes)

### Kahn's Algorithm (BFS-based Topological Sort)

```python
from collections import deque

def topological_sort_kahn(n, edges):
    graph = [[] for _ in range(n)]
    indegree = [0] * n
    
    for u, v in edges:
        graph[u].append(v)
        indegree[v] += 1
    
    queue = deque([i for i in range(n) if indegree[i] == 0])
    order = []
    
    while queue:
        node = queue.popleft()
        order.append(node)
        
        for neighbor in graph[node]:
            indegree[neighbor] -= 1
            if indegree[neighbor] == 0:
                queue.append(neighbor)
    
    if len(order) != n:
        return []  # cycle exists
    
    return order
```

**Key points:**
- Start with all nodes of indegree 0 (no prerequisites).
- Remove them from the graph, decrement indegrees of neighbors.
- Repeat. If the result has fewer than n nodes, a cycle exists.
- Complexity: O(V + E).

### DFS-based Topological Sort (for comparison)

```python
def topological_sort_dfs(n, edges):
    graph = [[] for _ in range(n)]
    for u, v in edges:
        graph[u].append(v)
    
    visited = [False] * n
    stack = []
    has_cycle = False
    
    def dfs(node):
        nonlocal has_cycle
        if has_cycle:
            return
        visited[node] = True
        for neighbor in graph[node]:
            if not visited[neighbor]:
                dfs(neighbor)
            elif visited[neighbor] == True:  # still in recursion stack
                has_cycle = True
                return
        visited[node] = True  # mark as completely done
        stack.append(node)
    
    for i in range(n):
        if not visited[i]:
            dfs(i)
    
    return [] if has_cycle else stack[::-1]
```

---

## Part 4: Minimum Spanning Tree (1 hour)

### Kruskal's Algorithm
```python
def kruskal(num_edges, edges):
    # Sort edges by weight
    edges.sort(key=lambda x: x[2])
    
    uf = UnionFind(num_edges)
    mst = []
    total_weight = 0
    
    for u, v, weight in edges:
        if uf.union(u, v):
            mst.append((u, v, weight))
            total_weight += weight
            
            if len(mst) == num_edges - 1:
                break
    
    return mst, total_weight
```

**Complexity:** O(E log E) for sorting + O(E * alpha(V)) for unions = O(E log E).
**Best for:** Sparse graphs where sorting edges is cheap.

### Prim's Algorithm
```python
import heapq

def prim(graph, start):
    visited = set([start])
    edges = [(weight, start, to) for to, weight in graph[start]]
    heapq.heapify(edges)
    
    mst = []
    total_weight = 0
    
    while edges and len(visited) < len(graph):
        weight, u, v = heapq.heappop(edges)
        
        if v not in visited:
            visited.add(v)
            mst.append((u, v, weight))
            total_weight += weight
            
            for to, w in graph[v]:
                if to not in visited:
                    heapq.heappush(edges, (w, v, to))
    
    return mst, total_weight
```

**Complexity:** O(E log V) with binary heap.
**Best for:** Dense graphs where you want to grow the MST from a starting vertex.

### Kruskal vs Prim — When to Pick Which

| Factor | Kruskal | Prim |
|---|---|---|
| Graph type | sparse (few edges) | dense (many edges) |
| Implementation | Union Find + sort edges | Priority queue + adjacency list |
| Edge-centric | yes — processes edges globally | no — grows from a vertex |
| Better when E is small | yes — sort is cheap | no — needs adjacency list |
| Better when E is large | no — sort is expensive | yes — no global sort needed |

---

## Part 5: Problem Solving (2 hours)

### Problem 1: Number of Connected Components
```
Count connected components in undirected graph.

Input: n = 5, edges = [[0,1],[1,2],[3,4]]
Output: 2
```

**Solution O(V + E)**
```python
def count_components(n, edges):
    uf = UnionFind(n)
    
    for u, v in edges:
        uf.union(u, v)
    
    return len(set(uf.find(i) for i in range(n)))
```

### Problem 2: Redundant Connection
```
Find edge that can be removed to make graph a tree.

Input: edges = [[1,2],[1,3],[2,3]]
Output: [2,3]
```

**Solution O(V)**
```python
def find_redundant_connection(edges):
    uf = UnionFind(len(edges) + 1)
    
    for u, v in edges:
        if not uf.union(u, v):
            return [u, v]
```

### Problem 3: Accounts Merge
```
Merge accounts that share common emails.

Input: accounts = [["John","john@a.com"],["John","john@b.com"],["John","john@a.com","john@b.com"]]
Output: [["John","john@a.com","john@b.com"]]
```

**Solution O(n * k * alpha(n))**
```python
def accounts_merge(accounts):
    email_to_id = {}
    email_to_name = {}
    id_counter = 0
    
    for account in accounts:
        name = account[0]
        
        for email in account[1:]:
            email_to_name[email] = name
            
            if email not in email_to_id:
                email_to_id[email] = id_counter
                id_counter += 1
    
    uf = UnionFind(id_counter)
    
    for account in accounts:
        first_email = account[1]
        
        for email in account[2:]:
            uf.union(email_to_id[first_email], email_to_id[email])
    
    groups = {}
    
    for email, eid in email_to_id.items():
        root = uf.find(eid)
        
        if root not in groups:
            groups[root] = []
        
        groups[root].append(email)
    
    result = []
    
    for emails in groups.values():
        name = email_to_name[emails[0]]
        result.append([name] + sorted(emails))
    
    return result
```

### Problem 4: Is Graph Bipartite?
```
Check if graph is bipartite.

Input: graph = [[1,2,3],[0,2],[0,1,3],[0,2]]
Output: false
```

**Solution O(V + E)**
```python
def is_bipartite(graph):
    n = len(graph)
    color = [-1] * n
    
    for i in range(n):
        if color[i] == -1:
            color[i] = 0
            
            queue = [i]
            
            while queue:
                node = queue.pop()
                
                for neighbor in graph[node]:
                    if color[neighbor] == -1:
                        color[neighbor] = 1 - color[node]
                        queue.append(neighbor)
                    elif color[neighbor] == color[node]:
                        return False
    
    return True
```

### Problem 5: Word Ladder II
```
Find all shortest transformation sequences.

Input: beginWord = "hit", endWord = "cog", wordList = ["hot","dot","dog","lot","log","cog"]
Output: [["hit","hot","dot","dog","cog"],["hit","hot","lot","log","cog"]]
```

**Solution O(V * E)**
```python
from collections import deque

def find_ladders(beginWord, endWord, wordList):
    wordList = set(wordList)
    
    if endWord not in wordList:
        return []
    
    layer = {}
    layer[beginWord] = [[beginWord]]
    
    while layer:
        new_layer = {}
        
        for word in layer:
            for i in range(len(word)):
                for c in 'abcdefghijklmnopqrstuvwxyz':
                    new_word = word[:i] + c + word[i + 1:]
                    
                    if new_word in wordList:
                        for path in layer[word]:
                            new_layer[new_word] = new_layer.get(new_word, []) + [path + [new_word]]
        
        wordList -= set(new_layer.keys())
        
        if endWord in new_layer:
            return new_layer[endWord]
        
        layer = new_layer
    
    return []
```

---

## Part 6: Common Mistakes to Avoid

```python
# Mistake 1: UnionFind rank/union by size mix-ups
# Union by rank keeps trees shallow; attach shorter under taller

# Mistake 2: find() without path compression -> O(n) chains
# Always compress: self.parent[x] = self.find(self.parent[x])

# Mistake 3: Kruskal needs edges SORTED by weight first
# Forgetting sort gives wrong MST

# Mistake 4: Bipartite check must handle disconnected graphs
# Loop ALL nodes, not just start node

# Mistake 5: Redundant connection — return FIRST edge that creates a cycle
# (The edge whose union returns False)

# Mistake 6: Accounts merge — sorting emails is required for output order

# Mistake 7: Dijkstra with negative weights gives wrong results
# Use Bellman-Ford when negative edges exist

# Mistake 8: Floyd-Warshall uses dist[i][j] = min(dist[i][j], dist[i][k] + dist[k][j])
# Not dist[i][k] * dist[k][j] — that's a common typo

# Mistake 9: Kahn's algorithm — check if len(order) != n for cycle detection
# Forgetting this step misses cycles silently

# Mistake 10: Prim's — only push edges to unvisited nodes
# Pushing visited node edges wastes heap space and time
```

---

## Part 7: Interview Questions (30 minutes)

### Q1: What is Union Find?
**Answer:** Disjoint-set data structure supporting find (which set) and union (merge sets), near O(alpha(n)) with path compression + union by rank.

### Q2: When to use Union Find?
**Answer:** Connected components, cycle detection in undirected graphs, Kruskal's MST, redundant connections, accounts merge.

### Q3: What is MST?
**Answer:** Minimum-weight spanning tree connecting all vertices with n-1 edges and no cycles.

### Q4: Kruskal vs Prim?
**Answer:** Kruskal: sort all edges, add via Union Find. Prim: grow from a vertex using a priority queue. Kruskal good for sparse, Prim good for dense.

### Q5: What is bipartite graph?
**Answer:** Vertices can be split into two sets with no edge within the same set (2-colorable, no odd-length cycles). Check via BFS/DFS coloring.

### Q6: What is the time complexity of Union Find with path compression?
**Answer:** Nearly O(1) amortized — O(alpha(n)) inverse Ackermann, effectively constant for practical n.

### Q7: Why does a bipartite check fail on odd cycles?
**Answer:** An odd cycle forces two adjacent nodes to have the same color, violating the 2-coloring.

### Q8: When is Union Find better than BFS/DFS for connected components?
**Answer:** Union Find is dynamic — handles incremental edge additions (online) gracefully; BFS/DFS require re-traversal.

### Q9: How would you detect a cycle in an undirected graph with Union Find?
**Answer:** For each edge (u,v), if find(u) == find(v), a cycle exists; otherwise union(u,v).

### Q10: Explain an MST real-world use.
**Answer:** Designing a minimum-cost network (roads, cables, servers) connecting all nodes while minimizing total edge cost.

### Q11: Dijkstra vs Bellman-Ford — when to use which?
**Answer:** Dijkstra when all edges are non-negative (faster, O((V+E) log V)). Bellman-Ford when negative edges exist (slower, O(V*E), but detects negative cycles).

### Q12: Can Dijkstra handle negative weights?
**Answer:** No. Negative edges can cause Dijkstra to finalize a node's distance as too high, since greedy assumptions break. Bellman-Ford is the correct choice.

### Q13: What is the time complexity of Floyd-Warshall and when would you use it?
**Answer:** O(V^3). Use when you need all-pairs shortest paths and V is small (<= 500). Also detects negative cycles.

### Q14: How does Kahn's algorithm detect cycles?
**Answer:** After processing all zero-indegree nodes, if the topological order has fewer nodes than the graph, a cycle exists (some nodes never reach indegree 0).

### Q15: Explain the difference between DFS and BFS topological sort.
**Answer:** DFS uses post-order traversal and reverses; Kahn's uses BFS with indegree tracking. Both are O(V+E). Kahn's is often preferred because it naturally detects cycles and can be parallelized.

---

## Part 8: 20+ Practice Problems

```
Union Find:
1. Number of connected components (LC 323)
2. Redundant connection (LC 684)
3. Redundant connection II (LC 685)
4. Number of provinces (LC 547)
5. Accounts merge (LC 721)
6. Graph valid tree (LC 261)
7. Most stones removed (LC 947)

Spanning Trees:
8. Min cost to connect all points (LC 1584)
9. Network/connecting cities (LC 1135)
10. Critical connections (LC 1192)

Shortest Path:
11. Network delay time (LC 743) — Dijkstra
12. Cheapest flights within K stops (LC 787) — Bellman-Ford variant
13. Shortest path in binary matrix (LC 1091) — BFS
14. Path with minimum effort (LC 1631) — Dijkstra

Bipartite/Two-color:
15. Is graph bipartite (LC 785)
16. Possible bipartition (LC 886)

DFS/BFS Advanced:
17. Word ladder II (LC 126)
18. Clone graph (LC 133)
19. Course schedule (LC 207)
20. Number of islands (LC 200)
21. Alien dictionary (LC 269)

Topological / Scheduling:
22. Course schedule II (LC 210)
23. Minimum height trees (LC 310)
24. Reconstruct itinerary (LC 332)
```

---

## Summary

```
Today's Topics:
- Union Find with path compression + union by rank -> O(alpha(n))
- Shortest paths: Dijkstra (non-neg), Bellman-Ford (neg), Floyd-Warshall (all-pairs)
- Topological sort: Kahn's (BFS) and DFS-based
- Kruskal's MST (sort + Union Find) and Prim's MST (greedy + PQ)
- 5 problems solved
- Common mistakes + templates

Key Takeaways:
- Union Find for dynamic connected components
- Kruskal's for MST (sort edges + Union Find)
- Prim's for MST (grow from vertex + priority queue)
- BFS/DFS coloring for bipartite check
- Kahn's for topological sort (also detects cycles)
- Dijkstra when non-negative, Bellman-Ford when negative edges
- Floyd-Warshall for all-pairs on small graphs
- Always handle disconnected graphs
- Path compression + union by rank -> O(alpha(n)) per operation
```

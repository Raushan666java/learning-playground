# Day 17 — Graph Advanced

---

## Learning Objectives
- Master advanced graph algorithms
- Learn Union Find
- Learn Minimum Spanning Tree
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

---

## Part 2: Minimum Spanning Tree (1 hour)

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

---

## Part 3: Problem Solving (2 hours)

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

**Solution O(n × k × α(n))**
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

**Solution O(V × E)**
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

## Part 3: Common Mistakes to Avoid

```python
# ❌ Mistake 1: UnionFind rank/union by size mix-ups
# Union by rank keeps trees shallow; attach shorter under taller

# ❌ Mistake 2: find() without path compression → O(n) chains
# Always compress: self.parent[x] = self.find(self.parent[x])

# ❌ Mistake 3: Kruskal needs edges SORTED by weight first
# Forgetting sort gives wrong MST

# ❌ Mistake 4: Bipartite check must handle disconnected graphs
# Loop ALL nodes, not just start node

# ❌ Mistake 5: Redundant connection — return FIRST edge that creates a cycle
# (The edge whose union returns False)

# ❌ Mistake 6: Accounts merge — sorting emails is required for output order
```

---

## Part 4: Interview Questions (30 minutes)

### Q1: What is Union Find?
**Answer:** Disjoint-set data structure supporting find (which set) and union (merge sets), near O(α(n)) with path compression + union by rank.

### Q2: When to use Union Find?
**Answer:** Connected components, cycle detection in undirected graphs, Kruskal's MST, redundant connections, accounts merge.

### Q3: What is MST?
**Answer:** Minimum-weight spanning tree connecting all vertices with n-1 edges and no cycles.

### Q4: Kruskal vs Prim?
**Answer:** Kruskal: sort all edges, add via Union Find. Prim: grow from a vertex using a priority queue. Kruskal good for sparse, Prim good for dense.

### Q5: What is bipartite graph?
**Answer:** Vertices can be split into two sets with no edge within the same set (2-colorable, no odd-length cycles). Check via BFS/DFS coloring.

### Q6: What is the time complexity of Union Find with path compression?
**Answer:** Nearly O(1) amortized — O(α(n)) inverse Ackermann, effectively constant for practical n.

### Q7: Why does a bipartite check fail on odd cycles?
**Answer:** An odd cycle forces two adjacent nodes to have the same color, violating the 2-coloring.

### Q8: When is Union Find better than BFS/DFS for connected components?
**Answer:** Union Find is dynamic — handles incremental edge additions (online) gracefully; BFS/DFS require re-traversal.

### Q9: How would you detect a cycle in an undirected graph with Union Find?
**Answer:** For each edge (u,v), if find(u) == find(v), a cycle exists; otherwise union(u,v).

### Q10: Explain an MST real-world use.
**Answer:** Designing a minimum-cost network (roads, cables, servers) connecting all nodes while minimizing total edge cost.

---

## Part 5: 20+ Practice Problems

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

Bipartite/Two-color:
11. Is graph bipartite (LC 785)
12. Possible bipartition (LC 886)

DFS/BFS Advanced:
13. Word ladder II (LC 126)
14. Clone graph (LC 133)
15. Course schedule (LC 207)
16. Number of islands (LC 200)
17. Alien dictionary (LC 269)

Topological / Scheduling:
18. Course schedule II (LC 210)
19. Minimum height trees (LC 310)
20. Reconstruct itinerary (LC 332)
```

---

## Summary

```
Today's Topics:
- Union Find
- Kruskal's MST + Prim's
- Bipartite check
- 5 problems solved
- Common mistakes + templates

Key Takeaways:
- Union Find for connected components
- Kruskal's for MST (sort edges + Union Find)
- BFS/DFS coloring for bipartite check
- Always handle disconnected graphs
- Path compression + union by rank → O(α(n))
```

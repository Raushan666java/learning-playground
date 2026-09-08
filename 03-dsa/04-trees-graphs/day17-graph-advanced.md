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

## Part 4: Interview Questions (30 minutes)

### Q1: What is Union Find?
**Answer:** Data structure for tracking disjoint sets with find and union operations.

### Q2: When to use Union Find?
**Answer:** Connected components, cycle detection, Kruskal's MST.

### Q3: What is MST?
**Answer:** Minimum weight spanning tree that connects all vertices.

### Q4: Kruskal vs Prim?
**Answer:** Kruskal: sort edges, Union Find. Prim: grow from vertex using priority queue.

### Q5: What is bipartite graph?
**Answer:** Graph whose vertices can be divided into two disjoint sets with no edges within sets.

---

## Part 5: Daily Practice (30 minutes)

### Today's Problems
```
1. Number of Connected Components (Medium) ✅
2. Redundant Connection (Medium) ✅
3. Accounts Merge (Medium) ✅
4. Is Graph Bipartite? (Medium) ✅
5. Word Ladder II (Hard) ✅
```

### Tomorrow's Preview
```
Day 18: Week 3 Review + Mock
- Review all problems
- Solve 5 mixed problems
- Mock interview
```

---

## Summary

```
Today's Topics:
- Union Find
- Kruskal's MST
- Bipartite check
- 5 problems solved

Key Takeaways:
- Union Find for connected components
- Kruskal's for MST (sort edges)
- BFS/DFS for bipartite check
```

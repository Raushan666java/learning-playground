# Day 16 — Graph Algorithms

---

## Learning Objectives
- Master graph algorithms
- Learn Topological Sort
- Learn Shortest Path algorithms
- Practice with 5 problems

---

## Part 1: Topological Sort (1 hour)

### What is Topological Sort?
```
Linear ordering of vertices in DAG
where all edges go from earlier to later

A → B → C → D
Topological Order: A, B, C, D

Used for:
- Task scheduling
- Course prerequisites
- Build systems
```

### Kahn's Algorithm (BFS)
```python
from collections import deque

def topological_sort(numCourses, prerequisites):
    graph = [[] for _ in range(numCourses)]
    in_degree = [0] * numCourses
    
    for course, prereq in prerequisites:
        graph[prereq].append(course)
        in_degree[course] += 1
    
    queue = deque([i for i in range(numCourses) if in_degree[i] == 0])
    result = []
    
    while queue:
        node = queue.popleft()
        result.append(node)
        
        for neighbor in graph[node]:
            in_degree[neighbor] -= 1
            if in_degree[neighbor] == 0:
                queue.append(neighbor)
    
    return result if len(result) == numCourses else []
```

---

## Part 2: Shortest Path (1 hour)

### Dijkstra's Algorithm
```python
import heapq

def dijkstra(graph, start):
    distances = {node: float('inf') for node in graph}
    distances[start] = 0
    pq = [(0, start)]
    previous = {node: None for node in graph}
    
    while pq:
        current_dist, current_node = heapq.heappop(pq)
        
        if current_dist > distances[current_node]:
            continue
        
        for neighbor, weight in graph[current_node].items():
            distance = current_dist + weight
            
            if distance < distances[neighbor]:
                distances[neighbor] = distance
                previous[neighbor] = current_node
                heapq.heappush(pq, (distance, neighbor))
    
    return distances, previous
```

### Bellman-Ford Algorithm
```python
def bellman_ford(edges, num_vertices, start):
    distances = [float('inf')] * num_vertices
    distances[start] = 0
    
    for _ in range(num_vertices - 1):
        for u, v, weight in edges:
            if distances[u] + weight < distances[v]:
                distances[v] = distances[u] + weight
    
    # Check for negative cycle
    for u, v, weight in edges:
        if distances[u] + weight < distances[v]:
            return None  # Negative cycle exists
    
    return distances
```

---

## Part 3: Problem Solving (2 hours)

### Problem 1: Course Schedule II
```
Return ordering of courses to finish all courses.

Input: numCourses = 4, prerequisites = [[1,0],[2,0],[3,1],[3,2]]
Output: [0,1,2,3] or [0,2,1,3]
```

**Solution O(V + E)**
```python
from collections import deque

def find_order(numCourses, prerequisites):
    graph = [[] for _ in range(numCourses)]
    in_degree = [0] * numCourses
    
    for course, prereq in prerequisites:
        graph[prereq].append(course)
        in_degree[course] += 1
    
    queue = deque([i for i in range(numCourses) if in_degree[i] == 0])
    result = []
    
    while queue:
        node = queue.popleft()
        result.append(node)
        
        for neighbor in graph[node]:
            in_degree[neighbor] -= 1
            if in_degree[neighbor] == 0:
                queue.append(neighbor)
    
    return result if len(result) == numCourses else []
```

### Problem 2: Network Delay Time
```
Time for all nodes to receive signal.

Input: times = [[2,1,1],[2,3,1],[3,4,1]], n = 4, k = 2
Output: 2
```

**Solution O(V²)**
```python
import heapq

def network_delay_time(times, n, k):
    graph = [[] for _ in range(n + 1)]
    
    for u, v, w in times:
        graph[u].append((v, w))
    
    distances = {i: float('inf') for i in range(1, n + 1)}
    distances[k] = 0
    pq = [(0, k)]
    
    while pq:
        current_dist, current_node = heapq.heappop(pq)
        
        if current_dist > distances[current_node]:
            continue
        
        for neighbor, weight in graph[current_node]:
            distance = current_dist + weight
            
            if distance < distances[neighbor]:
                distances[neighbor] = distance
                heapq.heappush(pq, (distance, neighbor))
    
    max_dist = max(distances.values())
    return max_dist if max_dist < float('inf') else -1
```

### Problem 3: Cheapest Flights Within K Stops
```
Find cheapest price from source to destination with at most k stops.

Input: n = 3, flights = [[0,1,100],[1,2,100],[0,2,500]], src = 0, dst = 2, k = 1
Output: 200
```

**Solution O(V × E)**
```python
from collections import deque

def find_cheapest_price(n, flights, src, dst, k):
    graph = [[] for _ in range(n)]
    
    for u, v, price in flights:
        graph[u].append((v, price))
    
    # [cost, node, stops]
    pq = [(0, src, k + 1)]
    
    while pq:
        cost, node, stops = heapq.heappop(pq)
        
        if node == dst:
            return cost
        
        if stops > 0:
            for neighbor, price in graph[node]:
                heapq.heappush(pq, (cost + price, neighbor, stops - 1))
    
    return -1
```

### Problem 4: Alien Dictionary
```
Find order of characters in alien language.

Input: words = ["wrt","wrf","er","ett","rftt"]
Output: "wertf"
```

**Solution O(V + E)**
```python
from collections import deque

def alien_order(words):
    graph = {}
    
    for word in words:
        for char in word:
            graph[char] = set()
    
    for i in range(len(words) - 1):
        word1 = words[i]
        word2 = words[i + 1]
        
        min_len = min(len(word1), len(word2))
        
        for j in range(min_len):
            if word1[j] != word2[j]:
                graph[word1[j]].add(word2[j])
                break
    
    # Topological sort
    in_degree = {char: 0 for char in graph}
    
    for char in graph:
        for neighbor in graph[char]:
            in_degree[neighbor] += 1
    
    queue = deque([char for char in in_degree if in_degree[char] == 0])
    result = []
    
    while queue:
        char = queue.popleft()
        result.append(char)
        
        for neighbor in graph[char]:
            in_degree[neighbor] -= 1
            if in_degree[neighbor] == 0:
                queue.append(neighbor)
    
    return ''.join(result) if len(result) == len(graph) else ""
```

### Problem 5: Word Ladder
```
Find shortest transformation sequence.

Input: beginWord = "hit", endWord = "cog", wordList = ["hot","dot","dog","lot","log","cog"]
Output: 5
```

**Solution O(V × E)**
```python
from collections import deque

def ladder_length(beginWord, endWord, wordList):
    wordList = set(wordList)
    
    if endWord not in wordList:
        return 0
    
    queue = deque([(beginWord, 1)])
    visited = set([beginWord])
    
    while queue:
        word, length = queue.popleft()
        
        for i in range(len(word)):
            for c in 'abcdefghijklmnopqrstuvwxyz':
                new_word = word[:i] + c + word[i + 1:]
                
                if new_word == endWord:
                    return length + 1
                
                if new_word in wordList and new_word not in visited:
                    visited.add(new_word)
                    queue.append((new_word, length + 1))
    
    return 0
```

---

## Part 4: Common Mistakes to Avoid

```python
# ❌ Mistake 1: Dijkstra doesn't work with negative weights
# Negative edge → use Bellman-Ford or SPFA

# ❌ Mistake 2: Forgetting adjacency is weighted — graph stores (node, weight) tuples
# Unpack: for neighbor, weight in graph[current_node]

# ❌ Mistake 3: Topological sort must detect cycle
# Return [] if len(result) != numCourses (cycle exists)

# ❌ Mistake 4: Bellman-Ford — relax n-1 times, then check negative cycles
# Relaxing n times is wrong; order of 1-based vs 0-based nodes trips people

# ❌ Mistake 5: Word ladder building all 26 letters × positions is fine
# BUT use a set for wordList for O(1) lookups

# ❌ Mistake 6: Alien dictionary — handle words where one is prefix (invalid)
# e.g. ["ab","a"] is impossible — must detect and return ""
```

---

## Part 5: Interview Questions (30 minutes)

### Q1: What is topological sort?
**Answer:** Linear ordering of vertices in a DAG where all edges point from earlier to later. Only exists for DAGs.

### Q2: When to use Dijkstra?
**Answer:** Shortest path in weighted graph with **non-negative** weights. O((V+E) log V) with heap.

### Q3: When to use Bellman-Ford?
**Answer:** Shortest path with **negative** weights and to detect negative cycles. O(V×E).

### Q4: How to find cheapest flight with k stops?
**Answer:** Modified Dijkstra (Bellman-Ford style) that tracks remaining stops; prune states exceeding k stops.

### Q5: What is word ladder?
**Answer:** Shortest transformation sequence (unweighted) — BFS where nodes are words, edges connect words differing by one letter.

### Q6: Difference between Dijkstra and BFS shortest path?
**Answer:** BFS works on unweighted graphs (all edges weight 1). Dijkstra generalizes to weighted graphs using a priority queue.

### Q7: How do you detect a negative cycle with Bellman-Ford?
**Answer:** After V-1 relaxations, if any edge can still be relaxed, a negative cycle exists.

### Q8: When should you prefer Kahn's (BFS) topo sort vs DFS topo sort?
**Answer:** Both O(V+E). Kahn's is iterative (no stack overflow, gives cycle detection via count). DFS uses recursion plus a "visiting state."

### Q9: Complexities of the algorithms you've learned?
**Answer:** Topo: O(V+E). Dijkstra: O((V+E) log V). Bellman-Ford: O(V×E). Word ladder: O(V × word_length × 26).

### Q10: Explain how you'd model a real dependency graph (e.g., build system or package manager).
**Answer:** Each package/task is a node, edges are dependencies, direction from dependency to dependent. Topological sort gives a valid build order; a cycle indicates circular dependency.

---

## Part 6: 20+ Practice Problems

```
Topological Sort:
1. Course schedule (LC 207)
2. Course schedule II (LC 210)
3. Alien dictionary (LC 269)
4. Minimum height trees (LC 310)
5. Sequence reconstruction (LC 444)

Shortest Path:
6. Network delay time (LC 743)
7. Cheapest flights within k stops (LC 787)
8. Path with maximum probability (LC 1514)
9. Number of ways to arrive at destination (LC 1976)
10. Network/word ladder (LC 127)

Union-Find / Spanning:
11. Number of connected components (LC 323)
12. Redundant connection (LC 684)
13. Graph valid tree (LC 261)
14. Accounts merge (LC 721)
15. Number of provinces (LC 547)

Graph Advanced:
16. Longest increasing path in matrix (LC 329)
17. Critical connections (LC 1192)
18. Swim in rising water (LC 778)
19. Mincost to connect all points (LC 1584)
20. Reconstruct itinerary (LC 332)
```

---

## Summary

```
Today's Topics:
- Topological Sort (Kahn's + DFS)
- Dijkstra's Algorithm
- Bellman-Ford Algorithm
- Word ladder BFS
- 5 problems solved

Key Takeaways:
- Use topological sort for scheduling
- Use Dijkstra for non-negative shortest path
- Use Bellman-Ford for negative weights
- Detect cycles: topo count mismatch, negative-cycle check
- BFS for unweighted shortest path
```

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

## Part 4: Interview Questions (30 minutes)

### Q1: What is topological sort?
**Answer:** Linear ordering of vertices in DAG where edges go from earlier to later.

### Q2: When to use Dijkstra?
**Answer:** Shortest path in weighted graph with non-negative weights.

### Q3: When to use Bellman-Ford?
**Answer:** Shortest path with negative weights, detect negative cycles.

### Q4: How to find cheapest flight with k stops?
**Answer:** Modified Dijkstra with stops constraint.

### Q5: What is word ladder?
**Answer:** Shortest path problem where words differ by one letter.

---

## Part 5: Daily Practice (30 minutes)

### Today's Problems
```
1. Course Schedule II (Medium) ✅
2. Network Delay Time (Medium) ✅
3. Cheapest Flights Within K Stops (Medium) ✅
4. Alien Dictionary (Hard) ✅
5. Word Ladder (Hard) ✅
```

### Tomorrow's Preview
```
Day 17: Graph Advanced
- Minimum spanning tree
- Union Find
- Bipartite graph
- Clone graph
```

---

## Summary

```
Today's Topics:
- Topological Sort
- Dijkstra's Algorithm
- Bellman-Ford Algorithm
- 5 problems solved

Key Takeaways:
- Use topological sort for scheduling
- Use Dijkstra for shortest path
- Use Bellman-Ford for negative weights
```

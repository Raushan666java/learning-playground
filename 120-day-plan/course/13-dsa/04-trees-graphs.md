# Trees & Graphs — DSA Fundamentals

---

## Learning Objectives
- Understand Tree structure (Binary Tree, BST)
- Learn Tree traversals (Inorder, Preorder, Postorder)
- Understand Graph structure
- Learn Graph traversals (BFS, DFS)
- Practice with real interview problems

---

## 1. Binary Tree

```
Binary Tree: Each node has at most 2 children

        1
       / \
      2   3
     / \   \
    4   5   6
```

### Node Structure
```python
class TreeNode:
    def __init__(self, val=0, left=None, right=None):
        self.val = val
        self.left = left
        self.right = right
```

---

## 2. Tree Traversals

### Inorder (Left → Root → Right)
```python
def inorder(root):
    if root:
        inorder(root.left)
        print(root.val, end=" ")
        inorder(root.right)

# Output: 4 2 5 1 3 6
```

### Preorder (Root → Left → Right)
```python
def preorder(root):
    if root:
        print(root.val, end=" ")
        preorder(root.left)
        preorder(root.right)

# Output: 1 2 4 5 3 6
```

### Postorder (Left → Right → Root)
```python
def postorder(root):
    if root:
        postorder(root.left)
        postorder(root.right)
        print(root.val, end=" ")

# Output: 4 5 2 6 3 1
```

### Level Order (BFS)
```python
from collections import deque

def level_order(root):
    if not root:
        return []
    
    result = []
    queue = deque([root])
    
    while queue:
        level = []
        for _ in range(len(queue)):
            node = queue.popleft()
            level.append(node.val)
            
            if node.left:
                queue.append(node.left)
            if node.right:
                queue.append(node.right)
        
        result.append(level)
    
    return result

# Output: [[1], [2, 3], [4, 5, 6]]
```

---

## 3. Binary Search Tree (BST)

```
BST: Left < Root < Right

        8
       / \
      3   10
     / \    \
    1   6    14
       / \   /
      4   7 13
```

### Operations
```python
class BST:
    def __init__(self):
        self.root = None
    
    def insert(self, val):
        self.root = self._insert(self.root, val)
    
    def _insert(self, node, val):
        if not node:
            return TreeNode(val)
        
        if val < node.val:
            node.left = self._insert(node.left, val)
        elif val > node.val:
            node.right = self._insert(node.right, val)
        
        return node
    
    def search(self, val):
        return self._search(self.root, val)
    
    def _search(self, node, val):
        if not node or node.val == val:
            return node
        
        if val < node.val:
            return self._search(node.left, val)
        
        return self._search(node.right, val)
```

---

## 4. Graph

```
Graph: Nodes connected by edges

A --- B
|   / |
|  /  |
C --- D

Directed vs Undirected
Weighted vs Unweighted
```

### Adjacency List
```python
graph = {
    'A': ['B', 'C'],
    'B': ['A', 'D'],
    'C': ['A', 'D'],
    'D': ['B', 'C']
}
```

### Adjacency Matrix
```python
# A B C D
# A 0 1 1 0
# B 1 0 0 1
# C 1 0 0 1
# D 0 1 1 0

matrix = [
    [0, 1, 1, 0],
    [1, 0, 0, 1],
    [1, 0, 0, 1],
    [0, 1, 1, 0]
]
```

---

## 5. Graph Traversals

### BFS (Breadth-First Search)
```python
from collections import deque

def bfs(graph, start):
    visited = set()
    queue = deque([start])
    visited.add(start)
    
    while queue:
        vertex = queue.popleft()
        print(vertex, end=" ")
        
        for neighbor in graph[vertex]:
            if neighbor not in visited:
                visited.add(neighbor)
                queue.append(neighbor)

# Output: A B C D
```

### DFS (Depth-First Search)
```python
def dfs(graph, start, visited=None):
    if visited is None:
        visited = set()
    
    visited.add(start)
    print(start, end=" ")
    
    for neighbor in graph[start]:
        if neighbor not in visited:
            dfs(graph, neighbor, visited)

# Output: A B D C
```

---

## 6. Common Tree Problems

### Maximum Depth
```python
def max_depth(root):
    if not root:
        return 0
    
    left = max_depth(root.left)
    right = max_depth(root.right)
    
    return max(left, right) + 1
```

### Check Balanced
```python
def is_balanced(root):
    def check(node):
        if not node:
            return 0
        
        left = check(node.left)
        right = check(node.right)
        
        if left == -1 or right == -1:
            return -1
        
        if abs(left - right) > 1:
            return -1
        
        return max(left, right) + 1
    
    return check(root) != -1
```

### Lowest Common Ancestor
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

## 7. Common Graph Problems

### Detect Cycle
```python
def has_cycle(graph):
    visited = set()
    rec_stack = set()
    
    def dfs(node):
        visited.add(node)
        rec_stack.add(node)
        
        for neighbor in graph[node]:
            if neighbor not in visited:
                if dfs(neighbor):
                    return True
            elif neighbor in rec_stack:
                return True
        
        rec_stack.remove(node)
        return False
    
    for node in graph:
        if node not in visited:
            if dfs(node):
                return True
    
    return False
```

### Topological Sort
```python
from collections import deque

def topological_sort(graph):
    in_degree = {node: 0 for node in graph}
    
    for node in graph:
        for neighbor in graph[node]:
            in_degree[neighbor] += 1
    
    queue = deque([node for node in in_degree if in_degree[node] == 0])
    result = []
    
    while queue:
        node = queue.popleft()
        result.append(node)
        
        for neighbor in graph[node]:
            in_degree[neighbor] -= 1
            if in_degree[neighbor] == 0:
                queue.append(neighbor)
    
    return result
```

---

## 8. Interview Problems

### Problem 1: Maximum Path Sum
```python
def max_path_sum(root):
    def max_gain(node):
        if not node:
            return 0
        
        left_gain = max(max_gain(node.left), 0)
        right_gain = max(max_gain(node.right), 0)
        
        nonlocal max_sum
        max_sum = max(max_sum, node.val + left_gain + right_gain)
        
        return node.val + max(left_gain, right_gain)
    
    max_sum = float('-inf')
    max_gain(root)
    return max_sum
```

### Problem 2: Number of Islands
```python
def num_islands(grid):
    if not grid:
        return 0
    
    count = 0
    
    def dfs(i, j):
        if i < 0 or i >= len(grid) or j < 0 or j >= len(grid[0]):
            return
        if grid[i][j] == '0':
            return
        
        grid[i][j] = '0'
        dfs(i+1, j)
        dfs(i-1, j)
        dfs(i, j+1)
        dfs(i, j-1)
    
    for i in range(len(grid)):
        for j in range(len(grid[0])):
            if grid[i][j] == '1':
                dfs(i, j)
                count += 1
    
    return count
```

### Problem 3: Clone Graph
```python
def clone_graph(node):
    if not node:
        return None
    
    visited = {}
    
    def clone(node):
        if node in visited:
            return visited[node]
        
        new_node = Node(node.val)
        visited[node] = new_node
        
        for neighbor in node.neighbors:
            new_node.neighbors.append(clone(neighbor))
        
        return new_node
    
    return clone(node)
```

---

## 9. Time Complexity

| Operation | BST | Graph (Adj List) |
|-----------|-----|------------------|
| Search | O(h) | O(V+E) |
| Insert | O(h) | O(1) |
| Delete | O(h) | O(E) |
| BFS/DFS | O(n) | O(V+E) |

---

## 10. Interview Questions

### Q1: What is the difference between BFS and DFS?
**Answer:**
- BFS: Level by level, uses queue
- DFS: Goes deep first, uses stack/recursion

### Q2: What is BST property?
**Answer:** Left < Root < Right

### Q3: How to check if a tree is balanced?
**Answer:** Check height difference of left and right subtrees.

### Q4: What is topological sort?
**Answer:** Linear ordering of vertices in DAG.

### Q5: How to detect cycle in graph?
**Answer:** DFS with recursion stack or Union-Find.

---

## 11. Summary

| Data Structure | Use Case |
|----------------|----------|
| Binary Tree | Hierarchical data |
| BST | Search, insert, delete |
| Graph | Relationships, networks |
| BFS | Shortest path, level order |
| DFS | Path finding, cycle detection |

---

## Next: Sorting & Searching
We'll cover sorting algorithms and binary search.

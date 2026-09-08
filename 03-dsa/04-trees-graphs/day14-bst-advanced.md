# Day 14 — BST + Advanced Traversal

---

## Learning Objectives
- Master Binary Search Tree operations
- Learn BST insert/search/delete
- Master advanced tree traversals
- Practice with 5 problems

---

## Part 1: BST Concept (1 hour)

### What is a Binary Search Tree?
```
BST: Binary tree with ordering property

        10
       /  \
      5    15
     / \   / \
    3   7 12  20

- Left subtree: All nodes < root
- Right subtree: All nodes > root
- Inorder traversal: Sorted order
```

### BST Operations
```python
class BST:
    def __init__(self):
        self.root = None
    
    def insert(self, data):
        if not self.root:
            self.root = TreeNode(data)
        else:
            self._insert(self.root, data)
    
    def _insert(self, node, data):
        if data < node.data:
            if node.left is None:
                node.left = TreeNode(data)
            else:
                self._insert(node.left, data)
        else:
            if node.right is None:
                node.right = TreeNode(data)
            else:
                self._insert(node.right, data)
    
    def search(self, data):
        return self._search(self.root, data)
    
    def _search(self, node, data):
        if node is None or node.data == data:
            return node
        
        if data < node.data:
            return self._search(node.left, data)
        
        return self._search(node.right, data)
```

---

## Part 2: Problem Solving (3 hours)

### Problem 1: Validate Binary Search Tree
```
Check if binary tree is valid BST.

Input: [2, 1, 3]
Output: true
```

**Solution O(n)**
```python
def is_valid_bst(root):
    def validate(node, low=float('-inf'), high=float('inf')):
        if not node:
            return True
        
        if node.data <= low or node.data >= high:
            return False
        
        return validate(node.left, low, node.data) and validate(node.right, node.data, high)
    
    return validate(root)
```

### Problem 2: Lowest Common Ancestor of BST
```
Find lowest common ancestor of two nodes.

Input: root = [6, 2, 8, 0, 4, 7, 9, null, null, 3, 5], p = 2, q = 8
Output: 6
```

**Solution O(log n)**
```python
def lowest_common_ancestor(root, p, q):
    while root:
        if p < root.data and q < root.data:
            root = root.left
        elif p > root.data and q > root.data:
            root = root.right
        else:
            return root
```

### Problem 3: Kth Smallest Element in BST
```
Find kth smallest element in BST.

Input: root = [3, 1, 4, null, 2], k = 1
Output: 1
```

**Solution O(n)**
```python
def kth_smallest(root, k):
    stack = []
    current = root
    
    while current or stack:
        while current:
            stack.append(current)
            current = current.left
        
        current = stack.pop()
        k -= 1
        
        if k == 0:
            return current.data
        
        current = current.right
```

### Problem 4: Convert Sorted Array to BST
```
Convert sorted array to balanced BST.

Input: nums = [-10, -3, 0, 5, 9]
Output: [0, -3, 9, -10, null, 5]
```

**Solution O(n)**
```python
def sorted_array_to_bst(nums):
    if not nums:
        return None
    
    mid = len(nums) // 2
    
    root = TreeNode(nums[mid])
    root.left = sorted_array_to_bst(nums[:mid])
    root.right = sorted_array_to_bst(nums[mid + 1:])
    
    return root
```

### Problem 5: Binary Tree Level Order Traversal
```
Return level order traversal of tree.

Input: [3, 9, 20, null, null, 15, 7]
Output: [[3], [9, 20], [15, 7]]
```

**Solution O(n)**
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
            level.append(node.data)
            
            if node.left:
                queue.append(node.left)
            if node.right:
                queue.append(node.right)
        
        result.append(level)
    
    return result
```

---

## Part 3: Interview Questions (30 minutes)

### Q1: What is BST?
**Answer:** Binary tree where left subtree < root < right subtree.

### Q2: How to validate BST?
**Answer:** Check each node against min/max bounds recursively.

### Q3: What is LCA?
**Answer:** Lowest common ancestor is deepest node that is ancestor of both.

### Q4: How to find kth smallest in BST?
**Answer:** Inorder traversal, count nodes.

### Q5: What is level order traversal?
**Answer:** Visit nodes level by level using queue (BFS).

---

## Part 4: Daily Practice (30 minutes)

### Today's Problems
```
1. Validate BST (Medium) ✅
2. Lowest Common Ancestor (Medium) ✅
3. Kth Smallest in BST (Medium) ✅
4. Sorted Array to BST (Medium) ✅
5. Level Order Traversal (Medium) ✅
```

### Tomorrow's Preview
```
Day 15: Graphs Basics
- Graph representation
- Adjacency list
- BFS on graphs
- DFS on graphs
```

---

## Summary

```
Today's Topics:
- BST operations
- Validate BST
- Level order traversal
- 5 problems solved

Key Takeaways:
- BST allows O(log n) search
- Use inorder for sorted order
- Use queue for level order traversal
```

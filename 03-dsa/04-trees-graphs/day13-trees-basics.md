# Day 13 — Trees Basics

---

## Learning Objectives
- Understand Tree structure
- Master Binary Tree basics
- Learn tree traversal methods
- Practice with 5 problems

---

## Part 1: Tree Concept (1 hour)

### What is a Tree?
```
Tree: Hierarchical data structure

        10
       /  \
      5    15
     / \   / \
    3   7 12  20

Root: 10 (top node)
Leaf: 3, 7, 12, 20 (no children)
Parent/Child: 10 is parent of 5, 15
```

### Tree Terminology
```
Node: Element containing data
Edge: Connection between nodes
Height: Longest path from root to leaf
Depth: Distance from root to node
Level: Depth + 1
Degree: Number of children
```

### Binary Tree
```
Binary Tree: Each node has at most 2 children

        10
       /  \
      5    15
     /
    3

- Left child: 5
- Right child: 15
```

---

## Part 2: Tree Implementation (1 hour)

### TreeNode Class
```python
class TreeNode:
    def __init__(self, data):
        self.data = data
        self.left = None
        self.right = None

# Build a tree
root = TreeNode(10)
root.left = TreeNode(5)
root.right = TreeNode(15)
root.left.left = TreeNode(3)
root.left.right = TreeNode(7)
root.right.left = TreeNode(12)
root.right.right = TreeNode(20)

# Tree:
#        10
#       /  \
#      5    15
#     / \   / \
#    3   7 12  20
```

### Tree Traversals
```python
# Inorder: Left → Root → Right
def inorder(root):
    if root:
        inorder(root.left)
        print(root.data, end=' ')
        inorder(root.right)

# Preorder: Root → Left → Right
def preorder(root):
    if root:
        print(root.data, end=' ')
        preorder(root.left)
        preorder(root.right)

# Postorder: Left → Right → Root
def postorder(root):
    if root:
        postorder(root.left)
        postorder(root.right)
        print(root.data, end=' ')

# Test
inorder(root)    # 3 5 7 10 12 15 20
preorder(root)   # 10 5 3 7 15 12 20
postorder(root)  # 3 7 5 12 20 15 10
```

---

## Part 3: Problem Solving (3 hours)

### Problem 1: Maximum Depth of Binary Tree
```
Find maximum depth of binary tree.

Input: [3, 9, 20, null, null, 15, 7]
Output: 3
```

**Solution O(n)**
```python
def max_depth(root):
    if not root:
        return 0
    
    left_depth = max_depth(root.left)
    right_depth = max_depth(root.right)
    
    return 1 + max(left_depth, right_depth)

# Test
#        3
#       / \
#      9  20
#        /  \
#       15   7
# Depth = 3
```

### Problem 2: Same Tree
```
Check if two binary trees are identical.

Input: p = [1, 2, 3], q = [1, 2, 3]
Output: true
```

**Solution O(n)**
```python
def is_same_tree(p, q):
    if not p and not q:
        return True
    
    if not p or not q:
        return False
    
    if p.data != q.data:
        return False
    
    return is_same_tree(p.left, q.left) and is_same_tree(p.right, q.right)
```

### Problem 3: Invert Binary Tree
```
Invert a binary tree.

Input:
     4
   /   \
  2     7
 / \   / \
1   3 6   9

Output:
     4
   /   \
  7     2
 / \   / \
9   6 3   1
```

**Solution O(n)**
```python
def invert_tree(root):
    if not root:
        return None
    
    root.left, root.right = root.right, root.left
    
    invert_tree(root.left)
    invert_tree(root.right)
    
    return root
```

### Problem 4: Subtree of Another Tree
```
Check if subRoot is subtree of root.

Input: root = [3,4,5,1,2], subRoot = [4,1,2]
Output: true
```

**Solution O(n × m)**
```python
def is_subtree(root, subRoot):
    if not root:
        return False
    
    if is_same_tree(root, subRoot):
        return True
    
    return is_subtree(root.left, subRoot) or is_subtree(root.right, subRoot)

def is_same_tree(p, q):
    if not p and not q:
        return True
    if not p or not q:
        return False
    if p.data != q.data:
        return False
    return is_same_tree(p.left, q.left) and is_same_tree(p.right, q.right)
```

### Problem 5: Diameter of Binary Tree
```
Find diameter of binary tree (longest path between two nodes).

Input: [1, 2, 3, 4, 5]
Output: 3 (path 4 → 2 → 1 → 3)
```

**Solution O(n)**
```python
def diameter_of_binary_tree(root):
    self.diameter = 0
    
    def depth(node):
        if not node:
            return 0
        
        left = depth(node.left)
        right = depth(node.right)
        
        self.diameter = max(self.diameter, left + right)
        
        return 1 + max(left, right)
    
    depth(root)
    return self.diameter
```

### Problem 6: Level Order Traversal
```
Return nodes level by level (BFS).

Input: [3, 9, 20, null, null, 15, 7]
Output: [[3], [9, 20], [15, 7]]
```

**Solution O(n) — BFS with queue**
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

### Problem 7: Symmetric Tree
```
Check if tree is a mirror of itself.

Input: [1, 2, 2, 3, 4, 4, 3]
Output: True
```

**Solution O(n)**
```python
def is_symmetric(root):
    def is_mirror(a, b):
        if not a and not b:
            return True
        if not a or not b:
            return False
        return (a.data == b.data and
                is_mirror(a.left, b.right) and
                is_mirror(a.right, b.left))
    return is_mirror(root, root)
```

### Problem 8: Path Sum
```
Check if there's a root-to-leaf path summing to target.

Input: root = [5,4,8,11,null,13,4,7,2,null,null,null,1], targetSum = 22
Output: True (5+4+11+2)
```

**Solution O(n)**
```python
def has_path_sum(root, target_sum):
    if not root:
        return False
    if not root.left and not root.right:
        return root.data == target_sum
    return (has_path_sum(root.left, target_sum - root.data) or
            has_path_sum(root.right, target_sum - root.data))
```

### Problem 9: Binary Tree Maximum Path Sum
```
Find max sum along any path in tree (Hard).

Input: [-10, 9, 20, None, None, 15, 7]
Output: 42 (15+20+7)
```

**Solution O(n)**
```python
def max_path_sum(root):
    max_sum = float('-inf')
    def gain(node):
        nonlocal max_sum
        if not node:
            return 0
        left = max(gain(node.left), 0)
        right = max(gain(node.right), 0)
        max_sum = max(max_sum, node.data + left + right)
        return node.data + max(left, right)
    gain(root)
    return max_sum
```

### Problem 10: Count Good Nodes
```
Count nodes where value >= all ancestors.

Input: [3, 1, 4, 3, None, 1, 5]
Output: 4
```

**Solution O(n)**
```python
def good_nodes(root):
    def dfs(node, max_so_far):
        if not node:
            return 0
        good = 1 if node.data >= max_so_far else 0
        new_max = max(max_so_far, node.data)
        return (good + dfs(node.left, new_max) + dfs(node.right, new_max))
    return dfs(root, float('-inf'))
```

### Problem 11: Validate Binary Search Tree
```
Check if tree is a valid BST (recursive with bounds).

Input: [2, 1, 3]
Output: True
```

**Solution O(n)**
```python
def is_valid_bst(root):
    def validate(node, low, high):
        if not node:
            return True
        if node.data <= low or node.data >= high:
            return False
        return (validate(node.left, low, node.data) and
                validate(node.right, node.data, high))
    return validate(root, float('-inf'), float('inf'))
```

---

## Part 4: Common Mistakes to Avoid

```python
# ❌ Mistake 1: Using self.diameter instead of nonlocal (AttributeError)
# Use nonlocal for closures or self.diameter set in __init__

# ❌ Mistake 2: Forgetting level-order empties queue size first
for _ in range(len(queue)):  # capture size before processing

# ❌ Mistake 3: BST validation without bounds
# Just checking left<root<right is wrong — must pass min/max bounds
def wrong(node):
    return (not node.left or node.left.data < node.data) and ...  # FAILS for [10,5,15,null,null,6,20]

# ❌ Mistake 4: Recursion stack overflow on skewed trees (deep)
# Use iterative for very deep trees

# ❌ Mistake 5: Path sum must go root to LEAF
# Returning true when reaching a non-leaf partial sum is wrong
```

---

## Part 5: Interview Questions (30 minutes)

### Q1: What is a binary tree?
**Answer:** Tree where each node has at most 2 children (left, right).

### Q2: Difference between inorder, preorder, postorder?
**Answer:**
- Inorder: Left → Root → Right (sorted for BST)
- Preorder: Root → Left → Right (copy/serialize tree)
- Postorder: Left → Right → Root (delete tree, evaluate postfix)

### Q3: How to find height of tree?
**Answer:** Recursive: height = 1 + max(left_height, right_height). Height of empty = 0.

### Q4: What is diameter?
**Answer:** Longest path between any two nodes (may or may not pass through root). Compute as max(left+right) at each node during height recursion.

### Q5: How to check if trees are identical?
**Answer:** Compare roots, then recursively compare left and right subtrees.

### Q6: How to do level-order traversal (BFS)?
**Answer:** Use a queue; process level by level, enqueue children. Mark visited to avoid cycles.

### Q7: What is the difference between DFS and BFS on a tree?
**Answer:** DFS uses recursion/stack (in/pre/post order). BFS uses queue (level order). BFS finds shortest path; DFS uses less memory on wide trees.

### Q8: How to validate a BST?
**Answer:** Recursive with min/max bounds passed down. Inorder (should be sorted) is an alternative.

### Q9: Time and space complexity of tree traversals?
**Answer:** O(n) time for all traversals. Space: O(h) recursion (balanced O(log n), skewed O(n)); BFS O(w) where w = max level width.

### Q10: When would a tree be better than a hash map?
**Answer:** When you need ordered iteration (BST), range queries, prefix search (trie), or hierarchical relationships.

---

## Part 6: 20+ Practice Problems

```
Easy:
1. Maximum depth of binary tree (LC 104)
2. Same tree (LC 100)
3. Invert binary tree (LC 226)
4. Symmetric tree (LC 101)
5. Diameter of binary tree (LC 543)
6. Subtree of another tree (LC 572)
7. Path sum (LC 112)
8. Balanced binary tree (LC 110)

Medium:
9. Level order traversal (LC 102)
10. Binary tree right side view (LC 199)
11. Validate BST (LC 98)
12. Binary tree zigzag traversal (LC 103)
13. Lowest common ancestor (LC 236)
14. Count good nodes (LC 1448)
15. Construct tree from preorder/inorder (LC 105)

Hard:
16. Binary tree maximum path sum (LC 124)
17. Serialize and deserialize tree (LC 297)
18. Binary tree max width (LC 662)
19. Binary tree cameras (LC 968)
20. Word ladder (LC 127)
```

---

## Summary

```
Today's Topics:
- Tree basics and terminology
- Binary tree traversal (DFS + BFS)
- 11 problems solved
- Common mistakes + templates

Key Takeaways:
- Use recursion for tree problems
- Inorder traversal gives sorted order for BST
- Diameter is longest path between any two nodes
- Use queue for level-order/BFS
- Validate BST with min/max bounds
```

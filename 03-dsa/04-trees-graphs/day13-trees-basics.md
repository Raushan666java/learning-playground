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

---

## Part 4: Interview Questions (30 minutes)

### Q1: What is a binary tree?
**Answer:** Tree where each node has at most 2 children.

### Q2: What is the difference between inorder, preorder, postorder?
**Answer:**
- Inorder: Left → Root → Right (sorted for BST)
- Preorder: Root → Left → Right (copy tree)
- Postorder: Left → Right → Root (delete tree)

### Q3: How to find height of tree?
**Answer:** Recursive: height = 1 + max(left_height, right_height)

### Q4: What is diameter?
**Answer:** Longest path between any two nodes in tree.

### Q5: How to check if trees are identical?
**Answer:** Compare roots, then recursively compare left and right subtrees.

---

## Part 5: Daily Practice (30 minutes)

### Today's Problems
```
1. Maximum Depth (Easy) ✅
2. Same Tree (Easy) ✅
3. Invert Binary Tree (Easy) ✅
4. Subtree of Another Tree (Easy) ✅
5. Diameter of Binary Tree (Medium) ✅
```

### Tomorrow's Preview
```
Day 14: BST + Advanced Traversal
- Binary Search Tree
- Insert/Search/Delete
- Validate BST
- Level order traversal
```

---

## Summary

```
Today's Topics:
- Tree basics and terminology
- Binary tree traversal
- 5 problems solved

Key Takeaways:
- Use recursion for tree problems
- Inorder traversal gives sorted order for BST
- Diameter is longest path between any two nodes
```

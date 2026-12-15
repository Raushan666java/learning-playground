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

### Problem 6: Delete Node in BST
```
Delete a node keeping BST property.

Input: root = [5,3,6,2,4,null,7], key = 3
Output: [5,4,6,2,null,null,7]
```

**Solution O(h)**
```python
def delete_node(root, key):
    if not root:
        return None
    if key < root.data:
        root.left = delete_node(root.left, key)
    elif key > root.data:
        root.right = delete_node(root.right, key)
    else:
        if not root.left:
            return root.right
        if not root.right:
            return root.left
        # two children: replace with inorder successor
        successor = root.right
        while successor.left:
            successor = successor.left
        root.data = successor.data
        root.right = delete_node(root.right, successor.data)
    return root
```

### Problem 7: Binary Tree Right Side View
```
Return nodes visible from right side (level by level).

Input: [1, 2, 3, None, 5, None, 4]
Output: [1, 3, 4]
```

**Solution O(n) — BFS**
```python
def right_side_view(root):
    if not root:
        return []
    result = []
    queue = deque([root])
    while queue:
        n = len(queue)
        for i in range(n):
            node = queue.popleft()
            if i == n - 1:
                result.append(node.data)
            if node.left:
                queue.append(node.left)
            if node.right:
                queue.append(node.right)
    return result
```

### Problem 8: Lowest Common Ancestor of Binary Tree (not just BST)
```
Find LCA in general binary tree (values not ordered).

Input: root = [3,5,1,6,2,0,8,null,null,7,4], p=5, q=1
Output: 3
```

**Solution O(n)**
```python
def lowest_common_ancestor(root, p, q):
    if not root or root.data == p or root.data == q:
        return root
    left = lowest_common_ancestor(root.left, p, q)
    right = lowest_common_ancestor(root.right, p, q)
    if left and right:
        return root
    return left or right
```

### Problem 9: Flatten Binary Tree to Linked List
```
Flatten tree into right-skewed linked list (preorder).

Input: [1,2,5,3,4,null,6]
Output: [1,2,3,4,5,6]
```

**Solution O(n) — reverse preorder**
```python
def flatten(root):
    prev = None
    def dfs(node):
        nonlocal prev
        if not node:
            return
        dfs(node.right)
        dfs(node.left)
        node.right = prev
        node.left = None
        prev = node
    dfs(root)
    return root
```

### Problem 10: Construct Binary Tree from Preorder and Inorder
```
Rebuild tree from its traversal arrays.

Input: preorder=[3,9,20,15,7], inorder=[9,3,15,20,7]
Output: [3,9,20,null,null,15,7]
```

**Solution O(n)**
```python
def build_tree(preorder, inorder):
    index_map = {v: i for i, v in enumerate(inorder)}
    pre_idx = [0]
    def helper(left, right):
        if left > right:
            return None
        root_val = preorder[pre_idx[0]]
        pre_idx[0] += 1
        root = TreeNode(root_val)
        mid = index_map[root_val]
        root.left = helper(left, mid - 1)
        root.right = helper(mid + 1, right)
        return root
    return helper(0, len(inorder) - 1)
```

---

## Part 3: Common Mistakes to Avoid

```python
# ❌ Mistake 1: LCA in BST without checking both < / >
# If p and q split (one left, one right), root is the LCA

# ❌ Mistake 2: Delete node with two children — must use successor/predecessor

# ❌ Mistake 3: Sorted array→BST choosing mid = len//2 (ok) but slicing is O(n)
# Prefer passing l, r indices to avoid O(n) slicing cost

# ❌ Mistake 4: flatten — must visit right THEN left (reverse preorder)
# Visiting left first overwrites the right links

# ❌ Mistake 5: BST validation — only comparing to immediate parent
# MUST pass an overall low/high bound down the recursion
```

---

## Part 4: Interview Questions (30 minutes)

### Q1: What is BST?
**Answer:** Binary tree where left subtree < root < right subtree for every node. Supports O(log n) average search/insert.

### Q2: How to validate BST?
**Answer:** Check each node against min/max bounds recursively, or verify inorder is strictly increasing.

### Q3: What is LCA?
**Answer:** Deepest node that is an ancestor of both p and q. BST: O(log n) via property. General tree: O(n) postorder.

### Q4: How to find kth smallest in BST?
**Answer:** Inorder traversal with a counter; return when counter reaches k. Iterative inorder with stack.

### Q5: What is level order traversal?
**Answer:** Visit nodes level by level using a queue (BFS).

### Q6: Why is a balanced BST important?
**Answer:** Guarantees O(log n) operations. A skewed BST degrades to O(n) like a linked list.

### Q7: How do you keep a BST balanced?
**Answer:** Self-balancing trees — AVL (rotations) and Red-Black trees. Or use a B-tree/AVL structure.

### Q8: What is an inorder successor and how do you find it?
**Answer:** The smallest node greater than given node. If right subtree exists, leftmost of it; otherwise climb ancestors where node is in left subtree.

### Q9: Complexity of BST operations?
**Answer:** O(log n) average balanced, O(n) worst-case skewed. Space O(h).

### Q10: How to serialize/deserialize a tree?
**Answer:** Use preorder with null markers (e.g., "1,2,None,None,3,None,None"); or level order. Deserialize by parsing back.

---

## Part 5: 20+ Practice Problems

```
Easy/Medium:
1. Validate BST (LC 98)
2. Lowest common ancestor BST (LC 235)
3. Kth smallest element (LC 230)
4. Convert sorted array to BST (LC 108)
5. Level order traversal (LC 102)
6. Right side view (LC 199)
7. Insert into BST (LC 701)
8. Delete node in BST (LC 450)

Medium:
9. Lowest common ancestor binary tree (LC 236)
10. Flatten binary tree to linked list (LC 114)
11. Construct tree from preorder/inorder (LC 105)
12. Binary tree zigzag level order (LC 103)
13. Populating next right pointers (LC 116)
14. BST iterator (LC 173)

Hard:
15. Serialize and deserialize binary tree (LC 297)
16. Recover binary search tree (LC 99)
17. Binary tree maximum path sum (LC 124)
18. Search in rotated BST / count nodes (LC 222)
19. Binary tree cameras (LC 968)
20. Sum of distances in tree (LC 834)
```

---

## Summary

```
Today's Topics:
- BST operations (insert/search/delete)
- Validate BST, LCA, kth smallest
- Level order traversal + advanced traversals
- 10 problems solved

Key Takeaways:
- BST allows O(log n) search on balanced trees
- Use inorder for sorted order
- Use queue for level order traversal
- Validate BST with min/max bounds
- LCA: BST property vs general O(n) postorder
```

## Chapter 6: Trees (Binary Trees & BST)

### 6.1 Theory
The vast majority of tree problems are "do something with root, recurse left, recurse right, combine the results" — recursion IS the pattern here. The only real decision points are: what do you compute at each node, and how do you combine children's results. BST problems add one more tool: **inorder traversal visits nodes in sorted order.**

**Company signal:** Extremely common across all companies — often the FIRST coding round problem at product companies because it reveals recursion comfort quickly.

### 6.2 Template
```python
class TreeNode:
    def __init__(self, val=0, left=None, right=None):
        self.val = val
        self.left = left
        self.right = right

def tree_recursion_template(root):
    if not root:
        return 0  # or appropriate base case
    left_result = tree_recursion_template(root.left)
    right_result = tree_recursion_template(root.right)
    return combine(left_result, right_result, root.val)  # define combine per problem
```

### 6.3 Full Solutions

**Problem 81: Maximum Depth of Binary Tree**
```python
def max_depth(root):
    if not root: return 0
    return 1 + max(max_depth(root.left), max_depth(root.right))
```
Time O(n), Space O(h).

---

**Problem 82: Validate Binary Search Tree**
```python
def is_valid_bst(root, low=float('-inf'), high=float('inf')):
    if not root: return True
    if not (low < root.val < high): return False
    return (is_valid_bst(root.left, low, root.val) and
            is_valid_bst(root.right, root.val, high))
```
Time O(n), Space O(h). **Common bug to avoid:** checking only immediate children instead of passing down a valid range from ALL ancestors.

---

**Problem 83: Lowest Common Ancestor of a Binary Tree**
```python
def lowest_common_ancestor(root, p, q):
    if not root or root == p or root == q:
        return root
    left = lowest_common_ancestor(root.left, p, q)
    right = lowest_common_ancestor(root.right, p, q)
    if left and right: return root
    return left or right
```
Time O(n), Space O(h). **Pattern:** each call asks "did you find p or q below you?" — if both children answer yes, current node is the LCA.

---

**Problem 84: Binary Tree Maximum Path Sum**
```python
def max_path_sum(root):
    best = float('-inf')

    def dfs(node):
        nonlocal best
        if not node: return 0
        left = max(dfs(node.left), 0)   # ignore negative contributions
        right = max(dfs(node.right), 0)
        best = max(best, node.val + left + right)  # path THROUGH this node
        return node.val + max(left, right)  # path we can EXTEND upward

    dfs(root)
    return best
```
Time O(n), Space O(h). **Pattern:** distinguish "best path through this node" (for the answer) from "best path extendable to parent" (what you return) — this distinction is the crux of Hard-tier tree DP problems.

---

**Problem 85: Serialize and Deserialize Binary Tree**
```python
def serialize(root):
    vals = []
    def dfs(node):
        if not node:
            vals.append('#')
            return
        vals.append(str(node.val))
        dfs(node.left)
        dfs(node.right)
    dfs(root)
    return ','.join(vals)

def deserialize(data):
    vals = iter(data.split(','))
    def build():
        val = next(vals)
        if val == '#': return None
        node = TreeNode(int(val))
        node.left = build()
        node.right = build()
        return node
    return build()
```
Time O(n), Space O(n). **Pattern:** preorder traversal with explicit null markers — reconstructible unambiguously.

---

**Problem 86: Construct Binary Tree from Preorder and Inorder Traversal**
```python
def build_tree(preorder, inorder):
    inorder_index = {val: i for i, val in enumerate(inorder)}
    self_i = [0]

    def helper(left, right):
        if left > right: return None
        root_val = preorder[self_i[0]]
        self_i[0] += 1
        root = TreeNode(root_val)
        mid = inorder_index[root_val]
        root.left = helper(left, mid - 1)
        root.right = helper(mid + 1, right)
        return root

    return helper(0, len(inorder) - 1)
```
Time O(n), Space O(n). **Pattern:** preorder gives roots in order; inorder tells you left/right subtree boundaries via a precomputed index map (O(n) total, not O(n²)).

### 6.4 Quick-Fire List
87. Invert Binary Tree — swap children recursively
88. Same Tree / Symmetric Tree — recursive structural comparison
89. Diameter of Binary Tree — track global max of (left depth + right depth) while computing depth
90. Level Order Traversal — BFS with a queue, process level by level
91. Binary Tree Right Side View — BFS, take last node of each level
92. Kth Smallest Element in a BST — inorder traversal, stop at kth
93. Convert Sorted Array to BST — recursively pick middle as root
94. Path Sum II (all root-to-leaf paths with target sum) — DFS with backtracking on path list
95. Flatten Binary Tree to Linked List — reverse postorder (right, left, root) with a "prev" pointer
96. Populating Next Right Pointers — BFS level order, or O(1) space using already-connected next pointers
97. Count Complete Tree Nodes — exploit complete-tree structure for O(log²n) instead of O(n)
98. Binary Tree Zigzag Level Order Traversal — BFS + alternate reversing each level
99. Sum Root to Leaf Numbers — DFS carrying accumulated number
100. Delete Node in a BST — find node, then handle 0/1/2-children cases (successor swap for 2 children)

---

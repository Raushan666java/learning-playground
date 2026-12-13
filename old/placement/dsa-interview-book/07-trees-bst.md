## Chapter 6: Trees (Binary Trees & BST)

### 6.1 Theory

The vast majority of tree problems are "do something with root, recurse left, recurse right, combine the results" — recursion IS the pattern here. The only real decision points are: what do you compute at each node, and how do you combine children's results. BST problems add one more tool: **inorder traversal visits nodes in sorted order.**

**Company signal:** Extremely common across all companies — often the FIRST coding round problem at product companies because it reveals recursion comfort quickly.

### 6.1.1 Tree vs BST vs Heap

**Binary Tree:** any node has 0, 1, or 2 children, no ordering requirement. The most general structure.

**Binary Search Tree (BST):** a binary tree where for every node, all values in the LEFT subtree are less than the node and all in the RIGHT subtree are greater. Consequences:
- **Inorder traversal visits nodes in sorted order** — the single most important BST fact
- Search/insert/delete are O(h) where h is tree height; O(log n) if balanced, O(n) if skewed
- To validate a BST, you must compare against a range inherited from ALL ancestors (not just the immediate parent)

**Heap:** a complete binary tree with the **heap property** — parent is always ≤ (min-heap) or ≥ (max-heap) its children. But NO ordering between siblings. Heaps are never called "BSTs"; a BST is not a heap because a BST requires sibling ordering a heap lacks. See Chapter 7 for heaps.

**Interview tip:** if the problem says "binary tree," don't assume it's sorted (a common trap — people write BST solutions that fail). If it says "BST," use the sorted-inorder property.

### 6.1.2 Traversals: Recursive and Iterative

**Recursive (by far the most common in interviews because it's concise):**
- **Preorder:** root, left, right
- **Inorder:** left, root, right (sorted for BST)
- **Postorder:** left, right, root (children before parent — useful for computing subtree results)

```python
def preorder(root):
    if not root: return []
    return [root.val] + preorder(root.left) + preorder(root.right)
```

**Iterative (asked when they want to test stack/queue comfort, or to avoid recursion depth):**
- Iterative inorder/preorder use an explicit `stack`
- Level-order (BFS) uses a `deque`

Recursion is the default and, for most problems, cleaner. But know the iterative inorder (it's a classic interview follow-up) and batch level-order.

### 6.1.3 Recursion on Trees — the mental model

For any node, a tree problem typically asks you to compute something from the node's children and combine:

```
result = combine(left_result, right_result, root.val)
```

The hardest part is often deciding **what to return vs what to accumulate globally**:
- **Return value:** what the subtree rooted here "offers upward" (e.g., depth extendable to parent, path sum extendable to parent)
- **Global accumulator:** the final answer that may span the node (e.g., diameter, max path sum through this node)

This "return vs accumulate" distinction is the crux of hard tree DP (see Max Path Sum, Problem 84, and Diameter).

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

# Iterative inorder (for interviews that test stack comfort)
def inorder_iterative(root):
    result = []
    stack = []
    curr = root
    while curr or stack:
        while curr:
            stack.append(curr)
            curr = curr.left
        curr = stack.pop()
        result.append(curr.val)
        curr = curr.right
    return result

# Level-order BFS with deque
from collections import deque
def level_order(root):
    if not root: return []
    result = []
    dq = deque([root])
    while dq:
        level = []
        for _ in range(len(dq)):
            node = dq.popleft()
            level.append(node.val)
            if node.left: dq.append(node.left)
            if node.right: dq.append(node.right)
        result.append(level)
    return result
```

### 6.3 Full Solutions

**Problem 81: Maximum Depth of Binary Tree**
```python
def max_depth(root):
    if not root: return 0
    return 1 + max(max_depth(root.left), max_depth(root.right))
```
Time O(n), Space O(h). **Pattern:** tree recursion — depth of a node = 1 + max(depth of children). Base case `not root` = 0. This is the template every other tree recursion builds on.

---

**Problem 82: Validate Binary Search Tree**
```python
def is_valid_bst(root, low=float('-inf'), high=float('inf')):
    if not root: return True
    if not (low < root.val < high): return False
    return (is_valid_bst(root.left, low, root.val) and
            is_valid_bst(root.right, root.val, high))
```
Time O(n), Space O(h). **Common bug to avoid:** checking only immediate children instead of passing down a valid range from ALL ancestors. The range `(low, high)` shrinks as you descend — each node's value must fit strictly inside it.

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

---

**Problem 87: Same Tree**
```python
def is_same_tree(p, q):
    if not p and not q: return True
    if not p or not q: return False
    return (p.val == q.val and
            is_same_tree(p.left, q.left) and
            is_same_tree(p.right, q.right))
```
Time O(n), Space O(h). **Pattern:** structural comparison by recursion — both empty → same; one empty → different; else compare values and recurse on matching children.

---

**Problem 88: Invert Binary Tree**
```python
def invert_tree(root):
    if not root: return None
    root.left, root.right = root.right, root.left
    invert_tree(root.left)
    invert_tree(root.right)
    return root
```
Time O(n), Space O(h). **Pattern:** swap children at every node, then recurse. The famous "Google: 90% of engineers couldn't invert a tree" — know it cold.

---

**Problem 89: Binary Tree Level Order Traversal**
```python
from collections import deque

def level_order(root):
    if not root: return []
    result = []
    dq = deque([root])
    while dq:
        level = []
        for _ in range(len(dq)):
            node = dq.popleft()
            level.append(node.val)
            if node.left: dq.append(node.left)
            if node.right: dq.append(node.right)
        result.append(level)
    return result
```
Time O(n), Space O(n). **Pattern:** BFS with a queue; iterate exactly `len(dq)` times per level to snapshot each level cleanly (avoids conflation between levels).

---

**Problem 90: Binary Tree Right Side View**
```python
from collections import deque

def right_side_view(root):
    if not root: return []
    result = []
    dq = deque([root])
    while dq:
        level_size = len(dq)
        for i in range(level_size):
            node = dq.popleft()
            if i == level_size - 1:  # rightmost node of this level
                result.append(node.val)
            if node.left: dq.append(node.left)
            if node.right: dq.append(node.right)
    return result
```
Time O(n), Space O(n). **Pattern:** level-order BFS, but only keep the LAST node of each level. The `i == level_size - 1` check marks the rightmost node.

---

**Problem 91: Diameter of Binary Tree**
```python
def diameter_of_binary_tree(root):
    diameter = 0

    def depth(node):
        nonlocal diameter
        if not node: return 0
        left = depth(node.left)
        right = depth(node.right)
        diameter = max(diameter, left + right)  # path through this node
        return 1 + max(left, right)             # depth extendable upward

    depth(root)
    return diameter
```
Time O(n), Space O(h). **Pattern:** combine "return depth upward" with a global max of "sum of left+right depth at each node." Distinguish return (depth) from accumulate (diameter) — same idea as Max Path Sum (Problem 84).

---

**Problem 92: Kth Smallest Element in a BST**
```python
def kth_smallest(root, k):
    count = [0]
    result = [None]

    def inorder(node):
        if not node or result[0] is not None: return
        inorder(node.left)
        count[0] += 1
        if count[0] == k:
            result[0] = node.val
            return
        inorder(node.right)

    inorder(root)
    return result[0]
```
Time O(k), Space O(h). **Pattern:** inorder visits BST nodes in sorted order — stop at the kth visited. The early-exit via `result is not None` avoids unnecessary work after k is reached.

---

### 6.4 Edge Cases & Pitfalls

**Edge cases to always check:**
- **Empty tree (root is None)** — every recursion must handle the null base case; most templates return 0/None/True.
- **Single node** — depth 1, same-tree trivial, LCA = the node if it's p or q.
- **Skewed tree (all left or all right)** — recursion depth = n; be aware of stack overflow for very deep trees and mention it to the interviewer.
- **BST with duplicates / strict inequality** — a BST requires STRICT inequalities; `low < root.val < high`, not `<=`.
- **Negative values** — Max Path Sum must not assume positive; the `max(x, 0)` guard handles negative subtrees.
- **Both p and q in LEFT subtree** — LCA recursion: only the left recursion returns non-None → that's the LCA.

**Common pitfalls:**
- **Validating BST via immediate children only** — must pass a running `(low, high)` range; checking `left.val < root.val < right.val` misses cases like `[5,4,6,null,null,3,7]` where 3 wrongly sits in the right subtree.
- **Choosing preorder vs postorder for a merge problem** — for "compute subtree then use it," use postorder (children first). For "duplicate/build," use preorder. Getting this wrong mixes up accumulation order.
- **Not distinguishing return vs global accumulator** — e.g., returning the full path sum from `dfs` when you should return only the extendable branch, corrupting the answer.
- **Forgetting the `for _ in range(len(dq))` level snapshot** — without it, BFS blends all levels and level-order output is wrong.
- **Tree vs BST assumption** — writing a BST-sorted-inorder solution on a plain binary tree (or vice versa) crashes or returns wrong answers.
- **Iterative vs recursive depth** — deep recursion can overflow the Python call stack; mention iterative BFS/DFS for very deep trees.

### 6.5 Mock Drill

**Mock interview sequence (aim 6-10 min each):**
1. Max Depth → Diameter (the return-vs-accumulate extension)
2. Validate BST — justify the range-passing to rule out the "3 in right subtree" bug
3. Level Order → Right Side View (level snapshot)
4. Same Tree → Symmetric Tree (the mirror-twin variation)

**Mock interview questions to answer out loud:**
- "Why does validating a BST need a running value range, not just neighbor comparison?" — because a node must be within the range set by ALL ancestors; a value can appear in the right subtree of a root while still being less than that root's ancestor.
- "What's the difference between DFS returning the depth and accumulating the diameter?" — depth = 1 + max(children) returns upward; diameter is a global max captured at each node as left+right.
- "When would you use iterative over recursive tree traversal?" — when the tree is very deep (skewed) and recursion could overflow the call stack; iterative uses an explicit stack.
- "How does BFS differ from DFS on a tree?" — BFS processes level by level (queue); DFS goes depth-first (stack/recursion). Right Side View needs BFS to know each level's boundary.

**Self-test tip:** before every tree problem, define the base case (empty node) and confirm what the function returns for it, then define what it returns for a single node.

### 6.6 Chapter Quiz

**1. How do you correctly validate a BST?**
(a) Check each node's children are ordered
(b) Pass a running (low, high) range down through all ancestors
(c) Sort the whole tree
(d) Check it's complete

**Answer: b**

**2. Inorder traversal of a BST produces:**
(a) Random order
(b) Sorted ascending order
(c) Reverse sorted order
(d) Level order

**Answer: b**

**3. For Max Path Sum, what should the recursive function RETURN to its parent?**
(a) The maximum path sum including the whole subtree
(b) The best path that can be extended upward: node.val + max(left, right)
(c) The sum of all node values
(d) The left depth

**Answer: b**

**4. What distinguishes a heap from a BST?**
(a) A heap has no ordering between siblings
(b) A heap is always sorted
(c) A BST doesn't allow duplicates, forcing a heap shape
(d) Nothing

**Answer: a**

**5. In level-order BFS, why snapshot `len(dq)` before the inner loop?**
(a) To sort the level
(b) To separate nodes of the current level from the next
(c) To limit memory
(d) It's not necessary

**Answer: b**

### 6.7 Exercises

1. Implement inorder traversal iteratively (stack) AND recursively; verify they match on a sample tree.

2. Solve "Symmetric Tree" by writing a helper that compares (a, b) = mirrored subtrees.

3. Solve "Binary Tree Zigzag Level Order Traversal" (BFS + alternate direction each level).

4. Solve "Path Sum II" (find all root-to-leaf paths summing to target) using DFS with backtracking on a path list.

5. Implement "Flatten Binary Tree to Linked List" using reverse postorder (right, left, root) with a global prev pointer.

6. Solve "Count Complete Tree Nodes" leveraging the complete-tree property for O(log²n).

7. Solve "Delete Node in a BST" handling the 0/1/2-children cases (successor swap for 2 children).

---

### 6.8 Quick-Fire List (Pattern-Match These Without Full Re-derivation)

- **Invert Binary Tree** — swap children recursively (Full Solution 88 above)
- **Same Tree** — recurse comparing both nodes' values + subtrees (Full Solution 87 above)
- **Maximum Depth** — 1 + max(left, right) base case null=0
- **Balanced Binary Tree** — post-order height check, bail early if any subtree unbalanced
- **Diameter of Binary Tree** — post-order, track max(left+right) heights (Full Solution 91 above)
- **Binary Tree Level Order Traversal** — BFS queue, one list per level using the current queue size (Full Solution 89 above)
- **Binary Tree Right Side View** — BFS, take the last node of each level (Full Solution 90 above)
- **Validate Binary Search Tree** — inorder must be strictly increasing, or bound each node with (min, max)
- **Kth Smallest in BST** — inorder count, stop at k (Full Solution 92 above)
- **Lowest Common Ancestor (BST)** — route by comparing node values to min/max of root
- **Serialize / Deserialize Binary Tree** — BFS with placeholders, or preorder with null markers
- **Path Sum** — DFS subtracting target, true when leaf reached and target == 0

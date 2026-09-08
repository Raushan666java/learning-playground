# DSA Interview Q&A (100 Questions)

---

## Arrays (20 Questions)

### Q1: What is the difference between array and linked list?
**Answer:**
- Array: Contiguous memory, O(1) access, O(n) insert/delete
- Linked List: Non-contiguous memory, O(n) access, O(1) insert/delete at known position

### Q2: How to find duplicate in array?
**Answer:**
- Brute force: O(n²) compare all pairs
- Hash set: O(n) time, O(n) space
- Sorting: O(n log n) time, O(1) space

### Q3: How to rotate array by k positions?
**Answer:** Reverse entire array, then reverse first k elements, then reverse remaining.

### Q4: How to find missing number in array?
**Answer:** Calculate expected sum (n*(n+1)/2), subtract actual sum.

### Q5: How to merge two sorted arrays?
**Answer:** Use two pointers. Compare elements, add smaller to result.

### Q6: What is Kadane's algorithm?
**Answer:** Finds maximum subarray sum in O(n). Track current sum, reset when negative.

### Q7: How to find pair with given sum?
**Answer:** Use hash set. For each element, check if complement exists.

### Q8: How to sort array of 0s, 1s, and 2s?
**Answer:** Dutch National Flag algorithm. Three pointers: low, mid, high.

### Q9: How to find majority element?
**Answer:** Moore's Voting Algorithm. Candidate + count approach.

### Q10: How to find equilibrium index?
**Answer:** Calculate prefix sum and suffix sum. Index where they're equal.

### Q11: How to find maximum product subarray?
**Answer:** Track both max and min products (negative × negative = positive).

### Q12: How to find trapped rain water?
**Answer:** Two pointers. Track left_max and right_max. Water = min(left_max, right_max) - height.

### Q13: How to merge intervals?
**Answer:** Sort by start time. Merge overlapping intervals.

### Q14: How to find next permutation?
**Answer:** Find first decreasing element from right, swap with next larger, reverse suffix.

### Q15: How to search in rotated sorted array?
**Answer:** Binary search. Determine which half is sorted, then search accordingly.

### Q16: How to find median of two sorted arrays?
**Answer:** Binary search on smaller array. O(log(min(m,n))) time.

### Q17: How to find first missing positive?
**Answer:** Cyclic sort. Place each number in its correct position.

### Q18: How to find longest consecutive sequence?
**Answer:** Hash set. For each number, count consecutive numbers.

### Q19: How to find container with most water?
**Answer:** Two pointers. Move pointer with smaller height.

### Q20: How to find jump game?
**Answer:** Greedy. Track maximum reachable position.

---

## Strings (20 Questions)

### Q21: What is the difference between string and array?
**Answer:** String is immutable in Python. Array (list) is mutable.

### Q22: How to reverse a string?
**Answer:** Two pointers from both ends, swap characters.

### Q23: How to check palindrome?
**Answer:** Two pointers from both ends, compare characters.

### Q24: How to check anagram?
**Answer:** Sort both strings and compare, or use character count.

### Q25: How to find longest substring without repeating?
**Answer:** Sliding window with hash set.

### Q26: How to group anagrams?
**Answer:** Use sorted string as key in hash map.

### Q27: How to find minimum window substring?
**Answer:** Sliding window with character count.

### Q28: How to find first non-repeating character?
**Answer:** Count characters, then find first with count 1.

### Q29: How to implement string compression?
**Answer:** Two pointers. Count consecutive characters.

### Q30: How to find longest palindromic substring?
**Answer:** Expand around each center. O(n²) time.

### Q31: How to convert string to integer?
**Answer:** Implement atoi function. Handle signs, spaces, overflow.

### Q32: How to find all permutations?
**Answer:** Backtracking. Swap characters recursively.

### Q33: How to find all combinations?
**Answer:** Backtracking. Include or exclude each element.

### Q34: How to implement regular expression matching?
**Answer:** Dynamic programming. Handle . and * operators.

### Q35: How to find longest common prefix?
**Answer:** Sort strings, compare first and last.

### Q36: How to find minimum edit distance?
**Answer:** 2D DP. dp[i][j] = min operations to convert word1[0:i] to word2[0:j].

### Q37: How to find valid parentheses?
**Answer:** Stack. Push opening brackets, pop on closing.

### Q38: How to find longest valid parentheses?
**Answer:** Stack or DP. Track valid parentheses length.

### Q39: How to find string to integer (atoi)?
**Answer:** Handle signs, spaces, overflow, non-numeric characters.

### Q40: How to find palindrome partitioning?
**Answer:** Backtracking + DP. Check if substring is palindrome.

---

## Linked Lists (20 Questions)

### Q41: What is a linked list?
**Answer:** Data structure where elements are stored in nodes, each pointing to next node.

### Q42: How to reverse linked list?
**Answer:** Three pointers: prev, current, next. Reverse pointers.

### Q43: How to detect cycle?
**Answer:** Floyd's cycle detection. Slow and fast pointers.

### Q44: How to find middle element?
**Answer:** Slow and fast pointers. Fast moves twice as fast.

### Q45: How to merge two sorted lists?
**Answer:** Two pointers. Compare and merge.

### Q46: How to remove nth node from end?
**Answer:** Two pointers with n gap.

### Q47: How to add two numbers as linked lists?
**Answer:** Iterate both lists, add digits with carry.

### Q48: How to copy list with random pointer?
**Answer:** Hash map to map old nodes to new nodes.

### Q49: How to merge k sorted lists?
**Answer:** Min-heap to efficiently merge.

### Q50: How to reorder list?
**Answer:** Find middle, reverse second half, merge alternately.

### Q51: How to check if linked list is palindrome?
**Answer:** Find middle, reverse second half, compare.

### Q52: How to flatten multilevel linked list?
**Answer:** Recursion or stack. Process child lists.

### Q53: How to rotate list?
**Answer:** Connect tail to head, break at new tail.

### Q54: How to swap nodes in pairs?
**Answer:** Recursive or iterative. Swap data or pointers.

### Q55: How to reverse nodes in k-group?
**Answer:** Reverse k nodes at a time. Recursive.

### Q56: How to delete node in linked list?
**Answer:** Copy next node's data to current node.

### Q57: How to partition list?
**Answer:** Two lists. One for values < x, one for >= x.

### Q58: How to remove duplicates from sorted list?
**Answer:** Iterate and skip duplicate nodes.

### Q59: How to intersection of two linked lists?
**Answer:** Find lengths, align starts, then compare.

### Q60: How to find loop starting node?
**Answer:** Floyd's algorithm. Reset one pointer to head, move both one step.

---

## Trees (20 Questions)

### Q61: What is a binary tree?
**Answer:** Tree where each node has at most 2 children.

### Q62: What is BST?
**Answer:** Binary tree with ordering: left < root < right.

### Q63: What are tree traversals?
**Answer:** Inorder (LNR), Preorder (NLR), Postorder (LRN), Level order (BFS).

### Q64: How to find height of tree?
**Answer:** Recursive: height = 1 + max(left_height, right_height).

### Q65: How to check if tree is balanced?
**Answer:** Check height difference of left and right subtrees <= 1.

### Q66: How to find lowest common ancestor?
**Answer:** Recursively find node in left or right subtree.

### Q67: How to validate BST?
**Answer:** Check each node against min/max bounds recursively.

### Q68: How to find kth smallest element?
**Answer:** Inorder traversal, count nodes.

### Q69: How to convert sorted array to BST?
**Answer:** Binary search. Middle element as root.

### Q70: How to find diameter of tree?
**Answer:** Longest path between any two nodes. Track max(left + right).

### Q71: How to flatten binary tree to linked list?
**Answer:** Preorder traversal, modify pointers.

### Q72: How to find path sum?
**Answer:** Recursively subtract node value from sum.

### Q73: How to find vertical order traversal?
**Answer:** BFS with column tracking.

### Q74: How to find right side view?
**Answer:** BFS, take last node of each level.

### Q75: How to find left side view?
**Answer:** BFS, take first node of each level.

### Q76: How to find top view?
**Answer:** BFS with horizontal distance tracking.

### Q77: How to find bottom view?
**Answer:** BFS with horizontal distance tracking.

### Q78: How to find boundary traversal?
**Answer:** Left boundary + leaves + right boundary (reversed).

### Q79: How to find diagonal traversal?
**Answer:** BFS with diagonal tracking.

### Q80: How to serialize and deserialize tree?
**Answer:** Preorder traversal with markers for null nodes.

---

## Graphs (20 Questions)

### Q81: What is a graph?
**Answer:** Collection of vertices connected by edges.

### Q82: What is BFS?
**Answer:** Level order traversal using queue. O(V + E).

### Q83: What is DFS?
**Answer:** Depth first traversal using stack/recursion. O(V + E).

### Q84: How to detect cycle in directed graph?
**Answer:** DFS with 3 states: unvisited, visiting, visited.

### Q85: How to detect cycle in undirected graph?
**Answer:** DFS with parent tracking.

### Q86: What is topological sort?
**Answer:** Linear ordering of vertices in DAG. Kahn's algorithm or DFS.

### Q87: What is Dijkstra's algorithm?
**Answer:** Shortest path in weighted graph with non-negative weights. O((V + E) log V).

### Q88: What is Bellman-Ford algorithm?
**Answer:** Shortest path with negative weights. Detects negative cycles. O(VE).

### Q89: What is minimum spanning tree?
**Answer:** Subset of edges connecting all vertices with minimum total weight.

### Q90: What is Kruskal's algorithm?
**Answer:** Sort edges, add if no cycle (Union-Find). O(E log E).

### Q91: What is Prim's algorithm?
**Answer:** Grow MST from vertex using priority queue. O(E log V).

### Q92: How to find number of islands?
**Answer:** DFS/BFS on grid, count connected components.

### Q93: How to find connected components?
**Answer:** DFS/BFS from unvisited nodes.

### Q94: How to check bipartite graph?
**Answer:** BFS/DFS with 2-coloring.

### Q95: How to find course schedule?
**Answer:** Topological sort. Check for cycles.

### Q96: How to find cheapest flights?
**Answer:** Modified Dijkstra with stops constraint.

### Q97: How to find word ladder?
**Answer:** BFS. Transform one word at a time.

### Q98: How to clone graph?
**Answer:** DFS/BFS with hash map to track cloned nodes.

### Q99: How to find alien dictionary?
**Answer:** Topological sort on character graph.

### Q100: How to find number of provinces?
**Answer:** DFS/BFS on adjacency matrix. Count connected components.

---

## Summary

```
Category        Questions
──────────────────────────────
Arrays          20 questions
Strings         20 questions
Linked Lists    20 questions
Trees           20 questions
Graphs          20 questions
Total           100 questions
```

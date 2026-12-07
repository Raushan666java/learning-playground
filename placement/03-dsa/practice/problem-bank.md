# DSA Pattern-Wise Problem Bank — Placement Focused

> **Goal**: Master all 18 core DSA patterns with curated LeetCode problems sorted by difficulty.
> Solve using the [3-pass method](../../../11-tools/learning-methods/3-pass-method.md): **Understand → Pattern Match → Code**.

---

## 1. Arrays (Prefix Sum, Kadane's, Rotate, Subarrays)

| # | Problem | Difficulty | Hint |
|---|---------|------------|------|
| 1 | [1. Two Sum](https://leetcode.com/problems/two-sum/) | Easy | Use hash map to store complement |
| 2 | [53. Maximum Subarray](https://leetcode.com/problems/maximum-subarray/) | Easy | Kadane's: keep local max, update global |
| 3 | [189. Rotate Array](https://leetcode.com/problems/rotate-array/) | Easy | Reverse entire array, then reverse k parts |
| 4 | [238. Product of Array Except Self](https://leetcode.com/problems/product-of-array-except-self/) | Medium | Prefix & suffix products in two passes |
| 5 | [560. Subarray Sum Equals K](https://leetcode.com/problems/subarray-sum-equals-k/) | Medium | Prefix sum + hash map of counts |
| 6 | [152. Maximum Product Subarray](https://leetcode.com/problems/maximum-product-subarray/) | Medium | Track max & min (negatives flip) |
| 7 | [974. Subarray Sums Divisible by K](https://leetcode.com/problems/subarray-sums-divisible-by-k/) | Medium | Prefix sum modulo K in hash map |
| 8 | [229. Majority Element II](https://leetcode.com/problems/majority-element-ii/) | Medium | Boyer-Moore with two candidates |
| 9 | [118. Pascal's Triangle](https://leetcode.com/problems/pascals-triangle/) | Easy | Each row builds from previous |
| 10 | [442. Find All Duplicates in an Array](https://leetcode.com/problems/find-all-duplicates-in-an-array/) | Medium | Use index as hash (negate visited) |
| 11 | [15. 3Sum](https://leetcode.com/problems/3sum/) | Medium | Sort + fix one pointer + two-sum on rest |
| 12 | [41. First Missing Positive](https://leetcode.com/problems/first-missing-positive/) | Hard | Place numbers at correct indices (cycle sort) |

---

## 2. Strings (Palindrome, Anagram, Pattern Matching)

| # | Problem | Difficulty | Hint |
|---|---------|------------|------|
| 1 | [125. Valid Palindrome](https://leetcode.com/problems/valid-palindrome/) | Easy | Two pointers skipping non-alphanumeric |
| 2 | [242. Valid Anagram](https://leetcode.com/problems/valid-anagram/) | Easy | Character count map of size 26 |
| 3 | [344. Reverse String](https://leetcode.com/problems/reverse-string/) | Easy | Two pointers swapping chars |
| 4 | [28. Find the Index of First Occurrence](https://leetcode.com/problems/find-the-index-of-first-occurrence-in-a-string/) | Easy | Sliding window or KMP |
| 5 | [5. Longest Palindromic Substring](https://leetcode.com/problems/longest-palindromic-substring/) | Medium | Expand around center (odd/even) |
| 6 | [49. Group Anagrams](https://leetcode.com/problems/group-anagrams/) | Medium | Sort string as key in hash map |
| 7 | [647. Palindromic Substrings](https://leetcode.com/problems/palindromic-substrings/) | Medium | Expand center, count each palindrome |
| 8 | [3. Longest Substring Without Repeating Characters](https://leetcode.com/problems/longest-substring-without-repeating-characters/) | Medium | Sliding window + last-seen index map |
| 9 | [76. Minimum Window Substring](https://leetcode.com/problems/minimum-window-substring/) | Hard | Sliding window with char frequency counts |
| 10 | [10. Regular Expression Matching](https://leetcode.com/problems/regular-expression-matching/) | Hard | DP: match char, handle `*` as zero or more |
| 11 | [394. Decode String](https://leetcode.com/problems/decode-string/) | Medium | Stack of counts and partial strings |
| 12 | [567. Permutation in String](https://leetcode.com/problems/permutation-in-string/) | Medium | Fixed sliding window + char frequency match |

---

## 3. Sliding Window (Fixed + Variable Size)

| # | Problem | Difficulty | Hint |
|---|---------|------------|------|
| 1 | [643. Maximum Average Subarray I](https://leetcode.com/problems/maximum-average-subarray-i/) | Easy | Fixed window, slide and update sum |
| 2 | [209. Minimum Size Subarray Sum](https://leetcode.com/problems/minimum-size-subarray-sum/) | Medium | Expand right, shrink left while ≥ target |
| 3 | [424. Longest Repeating Character Replacement](https://leetcode.com/problems/longest-repeating-character-replacement/) | Medium | Max freq + k determines valid window |
| 4 | [1004. Max Consecutive Ones III](https://leetcode.com/problems/max-consecutive-ones-iii/) | Medium | Variable window, track zero count ≤ k |
| 5 | [340. Longest Substring with At Most K Distinct Characters](https://leetcode.com/problems/longest-substring-with-at-most-k-distinct-characters/) | Medium | Shrink when distinct > k |
| 6 | [1423. Maximum Points You Can Obtain from Cards](https://leetcode.com/problems/maximum-points-you-can-obtain-from-cards/) | Medium | Window on middle, min sum to exclude from ends |
| 7 | [30. Substring with Concatenation of All Words](https://leetcode.com/problems/substring-with-concatenation-of-all-words/) | Hard | Sliding window over word-length chunks |
| 8 | [438. Find All Anagrams in a String](https://leetcode.com/problems/find-all-anagrams-in-a-string/) | Medium | Fixed window + frequency array comparison |
| 9 | [713. Subarray Product Less Than K](https://leetcode.com/problems/subarray-product-less-than-k/) | Medium | Expand right, shrink left while product ≥ k |
| 10 | [480. Sliding Window Median](https://leetcode.com/problems/sliding-window-median/) | Hard | Two heaps (max-heap + min-heap) with lazy deletion |

---

## 4. Two Pointers

| # | Problem | Difficulty | Hint |
|---|---------|------------|------|
| 1 | [26. Remove Duplicates from Sorted Array](https://leetcode.com/problems/remove-duplicates-from-sorted-array/) | Easy | Slow pointer writes, fast scans |
| 2 | [283. Move Zeroes](https://leetcode.com/problems/move-zeroes/) | Easy | Slow pointer tracks insertion position |
| 3 | [977. Squares of a Sorted Array](https://leetcode.com/problems/squares-of-a-sorted-array/) | Easy | Two ends, compare absolute values |
| 4 | [16. 3Sum Closest](https://leetcode.com/problems/3sum-closest/) | Medium | Sort + fix + two pointers, track closest |
| 5 | [167. Two Sum II — Input Array Sorted](https://leetcode.com/problems/two-sum-ii-input-array-is-sorted/) | Medium | Left + right, adjust based on sum |
| 6 | [11. Container With Most Water](https://leetcode.com/problems/container-with-most-water/) | Medium | Two ends, move shorter wall inward |
| 7 | [31. Next Permutation](https://leetcode.com/problems/next-permutation/) | Medium | Find dip from right, swap, reverse suffix |
| 8 | [75. Sort Colors](https://leetcode.com/problems/sort-colors/) | Medium | Dutch flag: three pointers (low, mid, high) |
| 9 | [287. Find the Duplicate Number](https://leetcode.com/problems/find-the-duplicate-number/) | Medium | Floyd's cycle detection on index/value |
| 10 | [42. Trapping Rain Water](https://leetcode.com/problems/trapping-rain-water/) | Hard | Two pointers, track left/right max heights |
| 11 | [18. 4Sum](https://leetcode.com/problems/4sum/) | Medium | Sort + nested loops + two pointers, skip dups |
| 12 | [27. Remove Element](https://leetcode.com/problems/remove-element/) | Easy | Slow pointer overwrites matches |

---

## 5. Hash Maps & Sets

| # | Problem | Difficulty | Hint |
|---|---------|------------|------|
| 1 | [217. Contains Duplicate](https://leetcode.com/problems/contains-duplicate/) | Easy | Insert into set, check exists |
| 2 | [268. Missing Number](https://leetcode.com/problems/missing-number/) | Easy | Sum formula or xor all |
| 3 | [128. Longest Consecutive Sequence](https://leetcode.com/problems/longest-consecutive-sequence/) | Medium | Insert to set, only extend from sequence start |
| 4 | [349. Intersection of Two Arrays](https://leetcode.com/problems/intersection-of-two-arrays/) | Easy | Set intersection, convert back |
| 5 | [202. Happy Number](https://leetcode.com/problems/happy-number/) | Easy | Detect cycle with set of seen sums |
| 6 | [383. Ransom Note](https://leetcode.com/problems/ransom-note/) | Easy | Count magazine chars, decrement for ransom |
| 7 | [347. Top K Frequent Elements](https://leetcode.com/problems/top-k-frequent-elements/) | Medium | Frequency map + bucket sort or heap |
| 8 | [451. Sort Characters By Frequency](https://leetcode.com/problems/sort-characters-by-frequency/) | Medium | Frequency map, sort by value |
| 9 | [136. Single Number](https://leetcode.com/problems/single-number/) | Easy | XOR all — duplicates cancel |
| 10 | [18. 4Sum](https://leetcode.com/problems/4sum/) | Medium | Hash map for pair sums in nested loops |
| 11 | [146. LRU Cache](https://leetcode.com/problems/lru-cache/) | Medium | Doubly linked list + hash map for O(1) |
| 12 | [535. Encode and Decode TinyURL](https://leetcode.com/problems/encode-and-decode-tinyurl/) | Medium | Hash map of code → long URL |

---

## 6. Linked Lists (Fast/Slow, Reverse, Merge)

| # | Problem | Difficulty | Hint |
|---|---------|------------|------|
| 1 | [206. Reverse Linked List](https://leetcode.com/problems/reverse-linked-list/) | Easy | Iterative: prev, curr, next; recursive: head.next.tail |
| 2 | [21. Merge Two Sorted Lists](https://leetcode.com/problems/merge-two-sorted-lists/) | Easy | Dummy head, compare and link |
| 3 | [141. Linked List Cycle](https://leetcode.com/problems/linked-list-cycle/) | Easy | Floyd's: slow +1, fast +2, they meet |
| 4 | [876. Middle of the Linked List](https://leetcode.com/problems/middle-of-the-linked-list/) | Easy | Slow +1, fast +2, return slow |
| 5 | [19. Remove Nth Node From End of List](https://leetcode.com/problems/remove-nth-node-from-end-of-list/) | Medium | Fast advances n steps first, then slow+fast together |
| 6 | [2. Add Two Numbers](https://leetcode.com/problems/add-two-numbers/) | Medium | Dummy head, carry, sum digits |
| 7 | [143. Reorder List](https://leetcode.com/problems/reorder-list/) | Medium | Find mid, reverse second half, interleave |
| 8 | [23. Merge k Sorted Lists](https://leetcode.com/problems/merge-k-sorted-lists/) | Hard | Min-heap of heads or divide-and-conquer merge |
| 9 | [92. Reverse Linked List II](https://leetcode.com/problems/reverse-linked-list-ii/) | Medium | Reverse sublist from left to right |
| 10 | [160. Intersection of Two Linked Lists](https://leetcode.com/problems/intersection-of-two-linked-lists/) | Easy | Align lengths, or two-pointer swap on null |
| 11 | [138. Copy List with Random Pointer](https://leetcode.com/problems/copy-list-with-random-pointer/) | Medium | Interleave copy nodes, assign random, separate |
| 12 | [25. Reverse Nodes in k-Group](https://leetcode.com/problems/reverse-nodes-in-k-group/) | Hard | Reverse k nodes recursively, check length first |

---

## 7. Stacks & Queues (Monotonic Stack, Deque)

| # | Problem | Difficulty | Hint |
|---|---------|------------|------|
| 1 | [20. Valid Parentheses](https://leetcode.com/problems/valid-parentheses/) | Easy | Stack: push opening, pop and match closing |
| 2 | [155. Min Stack](https://leetcode.com/problems/min-stack/) | Easy | Two stacks: values + current min |
| 3 | [232. Implement Queue Using Stacks](https://leetcode.com/problems/implement-queue-using-stacks/) | Easy | Two stacks: in-stack and out-stack |
| 4 | [225. Implement Stack Using Queues](https://leetcode.com/problems/implement-stack-using-queues/) | Easy | One queue: rotate on each push |
| 5 | [739. Daily Temperatures](https://leetcode.com/problems/daily-temperatures/) | Medium | Monotonic decreasing stack of indices |
| 6 | [503. Next Greater Element II](https://leetcode.com/problems/next-greater-element-ii/) | Medium | Monotonic stack, traverse twice for circular |
| 7 | [84. Largest Rectangle in Histogram](https://leetcode.com/problems/largest-rectangle-in-histogram/) | Hard | Monotonic increasing stack, area at pop |
| 8 | [239. Sliding Window Maximum](https://leetcode.com/problems/sliding-window-maximum/) | Hard | Deque: maintain decreasing order, pop expired |
| 9 | [402. Remove K Digits](https://leetcode.com/problems/remove-k-digits/) | Medium | Stack: pop while top > current digit and k left |
| 10 | [636. Exclusive Time of Functions](https://leetcode.com/problems/exclusive-time-of-functions/) | Medium | Stack of [id, start_time], track idle/split |
| 11 | [901. Online Stock Span](https://leetcode.com/problems/online-stock-span/) | Medium | Monotonic stack of (price, span) pairs |
| 12 | [316. Remove Duplicate Letters](https://leetcode.com/problems/remove-duplicate-letters/) | Medium | Stack with freq map and visited set for lexicographic |

---

## 8. Binary Trees (Traversal, BFS, DFS, LCA)

| # | Problem | Difficulty | Hint |
|---|---------|------------|------|
| 1 | [144. Binary Tree Preorder Traversal](https://leetcode.com/problems/binary-tree-preorder-traversal/) | Easy | Root → left → right; recursive or stack |
| 2 | [94. Binary Tree Inorder Traversal](https://leetcode.com/problems/binary-tree-inorder-traversal/) | Easy | Left → root → right; recursive or stack |
| 3 | [145. Binary Tree Postorder Traversal](https://leetcode.com/problems/binary-tree-postorder-traversal/) | Easy | Left → right → root; two stacks for iterative |
| 4 | [102. Binary Tree Level Order Traversal](https://leetcode.com/problems/binary-tree-level-order-traversal/) | Medium | BFS with queue, process each level |
| 5 | [104. Maximum Depth of Binary Tree](https://leetcode.com/problems/maximum-depth-of-binary-tree/) | Easy | Recursive: 1 + max(left, right) |
| 6 | [110. Balanced Binary Tree](https://leetcode.com/problems/balanced-binary-tree/) | Easy | Check height diff ≤ 1 at every node |
| 7 | [236. Lowest Common Ancestor of a Binary Tree](https://leetcode.com/problems/lowest-common-ancestor-of-a-binary-tree/) | Medium | Recursive: return node if p or q found |
| 8 | [124. Binary Tree Maximum Path Sum](https://leetcode.com/problems/binary-tree-maximum-path-sum/) | Hard | Max of left+right+node through each root |
| 9 | [297. Serialize and Deserialize Binary Tree](https://leetcode.com/problems/serialize-and-deserialize-binary-tree/) | Hard | Preorder + null markers; queue to rebuild |
| 10 | [199. Binary Tree Right Side View](https://leetcode.com/problems/binary-tree-right-side-view/) | Medium | Level-order BFS, take last node per level |
| 11 | [105. Construct Binary Tree from Preorder and Inorder](https://leetcode.com/problems/construct-binary-tree-from-preorder-and-inorder-traversal/) | Medium | Preorder[0] is root, find in inorder, split |
| 12 | [543. Diameter of Binary Tree](https://leetcode.com/problems/diameter-of-binary-tree/) | Easy | Max of left+right depth through each node |

---

## 9. Binary Search Trees (Insert, Delete, Validate)

| # | Problem | Difficulty | Hint |
|---|---------|------------|------|
| 1 | [700. Search in a Binary Search Tree](https://leetcode.com/problems/search-in-a-binary-search-tree/) | Easy | Compare value, go left/right recursively |
| 2 | [701. Insert into a Binary Search Tree](https://leetcode.com/problems/insert-into-a-binary-search-tree/) | Medium | Recurse to leaf, insert as child |
| 3 | [450. Delete Node in a BST](https://leetcode.com/problems/delete-node-in-a-bst/) | Medium | Three cases: leaf, one child, two children |
| 4 | [98. Validate Binary Search Tree](https://leetcode.com/problems/validate-binary-search-tree/) | Medium | Pass min/max range down recursively |
| 5 | [235. Lowest Common Ancestor of a BST](https://leetcode.com/problems/lowest-common-ancestor-of-a-binary-search-tree/) | Medium | LCA is between p and q in value |
| 6 | [108. Convert Sorted Array to BST](https://leetcode.com/problems/convert-sorted-array-to-binary-search-tree/) | Easy | Pick middle as root, recursively build |
| 7 | [230. Kth Smallest Element in a BST](https://leetcode.com/problems/kth-smallest-element-in-a-bst/) | Medium | Inorder traversal, count k |
| 8 | [173. Binary Search Tree Iterator](https://leetcode.com/problems/binary-search-tree-iterator/) | Medium | Controlled inorder traversal with stack |
| 9 | [653. Two Sum IV — Input is a BST](https://leetcode.com/problems/two-sum-iv-input-is-a-bst/) | Easy | Inorder to sorted array + two pointers |
| 10 | [99. Recover Binary Search Tree](https://leetcode.com/problems/recover-binary-search-tree/) | Medium | Inorder detects swapped pair; fix pointers |
| 11 | [669. Trim a Binary Search Tree](https://leetcode.com/problems/trim-a-binary-search-tree/) | Medium | Recurse: trim left/right based on range |
| 12 | [1382. Balance a Binary Search Tree](https://leetcode.com/problems/balance-a-binary-search-tree/) | Medium | Inorder to sorted array, rebuild balanced |

---

## 10. Heaps & Priority Queues

| # | Problem | Difficulty | Hint |
|---|---------|------------|------|
| 1 | [1046. Last Stone Weight](https://leetcode.com/problems/last-stone-weight/) | Easy | Max-heap, smash two heaviest |
| 2 | [703. Kth Largest Element in a Stream](https://leetcode.com/problems/kth-largest-element-in-a-stream/) | Easy | Min-heap of size k |
| 3 | [215. Kth Largest Element in an Array](https://leetcode.com/problems/kth-largest-element-in-an-array/) | Medium | Min-heap of size k or quickselect |
| 4 | [973. K Closest Points to Origin](https://leetcode.com/problems/k-closest-points-to-origin/) | Medium | Max-heap of size k or quickselect |
| 5 | [347. Top K Frequent Elements](https://leetcode.com/problems/top-k-frequent-elements/) | Medium | Frequency map + min-heap of size k |
| 6 | [23. Merge k Sorted Lists](https://leetcode.com/problems/merge-k-sorted-lists/) | Hard | Min-heap of heads, poll → link → push next |
| 7 | [295. Find Median from Data Stream](https://leetcode.com/problems/find-median-from-data-stream/) | Hard | Two heaps: max for left, min for right |
| 8 | [621. Task Scheduler](https://leetcode.com/problems/task-scheduler/) | Medium | Max-heap by frequency, cool-down idle slots |
| 9 | [355. Design Twitter](https://leetcode.com/problems/design-twitter/) | Medium | Min-heap of recent tweets per user |
| 10 | [378. Kth Smallest Element in a Sorted Matrix](https://leetcode.com/problems/kth-smallest-element-in-a-sorted-matrix/) | Medium | Min-heap of row heads, pop k times |
| 11 | [767. Reorganize String](https://leetcode.com/problems/reorganize-string/) | Medium | Max-heap, place most frequent, cool-down |
| 12 | [218. The Skyline Problem](https://leetcode.com/problems/the-skyline-problem/) | Hard | Sweep line + max-heap of active heights |

---

## 11. Tries

| # | Problem | Difficulty | Hint |
|---|---------|------------|------|
| 1 | [208. Implement Trie (Prefix Tree)](https://leetcode.com/problems/implement-trie-prefix-tree/) | Medium | Node with children[26] and isEnd flag |
| 2 | [211. Design Add and Search Words Data Structure](https://leetcode.com/problems/design-add-and-search-words-data-structure/) | Medium | Trie + DFS for `.` wildcard |
| 3 | [212. Word Search II](https://leetcode.com/problems/word-search-ii/) | Hard | Trie on words + DFS on board, prune paths |
| 4 | [14. Longest Common Prefix](https://leetcode.com/problems/longest-common-prefix/) | Easy | Vertical scan or Trie: first non-branching path |
| 5 | [720. Longest Word in Dictionary](https://leetcode.com/problems/longest-word-in-dictionary/) | Medium | Trie + BFS/DFS for word built one char at a time |
| 6 | [1268. Search Suggestions System](https://leetcode.com/problems/search-suggestions-system/) | Medium | Trie with priority list or sorted + binary search |
| 7 | [421. Maximum XOR of Two Numbers in an Array](https://leetcode.com/problems/maximum-xor-of-two-numbers-in-an-array/) | Medium | Binary Trie: insert bits, check opposite |
| 8 | [692. Top K Frequent Words](https://leetcode.com/problems/top-k-frequent-words/) | Medium | Trie for sorting + min-heap for top k |
| 9 | [642. Design Search Autocomplete System](https://leetcode.com/problems/design-search-autocomplete-system/) | Hard | Trie with frequency at node, top 3 from subtree |
| 10 | [336. Palindrome Pairs](https://leetcode.com/problems/palindrome-pairs/) | Hard | Trie of reversed words, check palindrome on prefix/suffix |
| 11 | [1023. Camelcase Matching](https://github.com/.../) | Medium | Trie of patterns or two-pointer per query |
| 12 | [677. Map Sum Pairs](https://leetcode.com/problems/map-sum-pairs/) | Medium | Trie node stores sum of all children's values |

---

## 12. Graphs (BFS, DFS, Topological, Shortest Path)

| # | Problem | Difficulty | Hint |
|---|---------|------------|------|
| 1 | [200. Number of Islands](https://leetcode.com/problems/number-of-islands/) | Medium | DFS/BFS on each '1', mark visited |
| 2 | [733. Flood Fill](https://leetcode.com/problems/flood-fill/) | Easy | DFS/BFS from start, replace color |
| 3 | [695. Max Area of Island](https://leetcode.com/problems/max-area-of-island/) | Medium | DFS returns area, track max |
| 4 | [994. Rotting Oranges](https://leetcode.com/problems/rotting-oranges/) | Medium | Multi-source BFS, track minutes |
| 5 | [207. Course Schedule](https://leetcode.com/problems/course-schedule/) | Medium | Topological sort (Kahn's or DFS) on prerequisites |
| 6 | [210. Course Schedule II](https://leetcode.com/problems/course-schedule-ii/) | Medium | Khan's: queue of in-degree 0, build order |
| 7 | [127. Word Ladder](https://leetcode.com/problems/word-ladder/) | Hard | BFS on word graph; replace each char a-z |
| 8 | [743. Network Delay Time](https://leetcode.com/problems/network-delay-time/) | Medium | Dijkstra: min-heap of (time, node) |
| 9 | [417. Pacific Atlantic Water Flow](https://leetcode.com/problems/pacific-atlantic-water-flow/) | Medium | DFS from both oceans, find intersection |
| 10 | [133. Clone Graph](https://leetcode.com/problems/clone-graph/) | Medium | Hash map of original → clone, DFS/BFS |
| 11 | [684. Redundant Connection](https://leetcode.com/problems/redundant-connection/) | Medium | Union-Find: detect cycle in undirected graph |
| 12 | [787. Cheapest Flights Within K Stops](https://leetcode.com/problems/cheapest-flights-within-k-stops/) | Medium | Bellman-Ford or Dijkstra with stops limit |
| 13 | [1584. Min Cost to Connect All Points](https://leetcode.com/problems/min-cost-to-connect-all-points/) | Medium | Prim's (min-heap) or Kruskal's (Union-Find) MST |
| 14 | [1334. Find the City With Smallest Number of Neighbors](https://leetcode.com/problems/find-the-city-with-the-smallest-number-of-neighbors-at-a-threshold-distance/) | Medium | Floyd-Warshall all-pairs shortest path |

---

## 13. Dynamic Programming 1D (Fibonacci, House Robber, Coin Change)

| # | Problem | Difficulty | Hint |
|---|---------|------------|------|
| 1 | [70. Climbing Stairs](https://leetcode.com/problems/climbing-stairs/) | Easy | dp[i] = dp[i-1] + dp[i-2] |
| 2 | [198. House Robber](https://leetcode.com/problems/house-robber/) | Medium | dp[i] = max(dp[i-1], dp[i-2] + nums[i]) |
| 3 | [746. Min Cost Climbing Stairs](https://leetcode.com/problems/min-cost-climbing-stairs/) | Easy | dp[i] = cost[i] + min(dp[i-1], dp[i-2]) |
| 4 | [322. Coin Change](https://leetcode.com/problems/coin-change/) | Medium | dp[amount] = 1 + min(dp[amount - coin] for each coin) |
| 5 | [300. Longest Increasing Subsequence](https://leetcode.com/problems/longest-increasing-subsequence/) | Medium | dp[i] = 1 + max(dp[j]) for j < i and nums[j] < nums[i] |
| 6 | [53. Maximum Subarray](https://leetcode.com/problems/maximum-subarray/) | Easy | Kadane's: local = max(num, local+num), global = max(global, local) |
| 7 | [139. Word Break](https://leetcode.com/problems/word-break/) | Medium | dp[i] = true if dp[j] and s[j:i] in wordSet |
| 8 | [121. Best Time to Buy and Sell Stock](https://leetcode.com/problems/best-time-to-buy-and-sell-stock/) | Easy | Track min price, max profit = max(curr - min) |
| 9 | [377. Combination Sum IV](https://leetcode.com/problems/combination-sum-iv/) | Medium | dp[target] = sum(dp[target - num]) for each num |
| 10 | [279. Perfect Squares](https://leetcode.com/problems/perfect-squares/) | Medium | dp[i] = 1 + min(dp[i - j*j]) for all j*j ≤ i |
| 11 | [91. Decode Ways](https://leetcode.com/problems/decode-ways/) | Medium | dp[i] = dp[i-1] + dp[i-2] if valid two-digit |
| 12 | [740. Delete and Earn](https://leetcode.com/problems/delete-and-earn/) | Medium | House robber on frequency-summed array |
| 13 | [213. House Robber II](https://leetcode.com/problems/house-robber-ii/) | Medium | Two passes: rob(0, n-2) and rob(1, n-1) |

---

## 14. Dynamic Programming 2D (LCS, Edit Distance, KnapSack)

| # | Problem | Difficulty | Hint |
|---|---------|------------|------|
| 1 | [1143. Longest Common Subsequence](https://leetcode.com/problems/longest-common-subsequence/) | Medium | dp[i][j] = dp[i-1][j-1] + 1 if match else max(top, left) |
| 2 | [72. Edit Distance](https://leetcode.com/problems/edit-distance/) | Hard | dp[i][j] = min(insert, delete, replace) + match check |
| 3 | [62. Unique Paths](https://leetcode.com/problems/unique-paths/) | Medium | dp[i][j] = dp[i-1][j] + dp[i][j-1] |
| 4 | [63. Unique Paths II](https://leetcode.com/problems/unique-paths-ii/) | Medium | Same as Unique Paths, skip obstacles |
| 5 | [64. Minimum Path Sum](https://leetcode.com/problems/minimum-path-sum/) | Medium | dp[i][j] = grid[i][j] + min(top, left) |
| 6 | [416. Partition Equal Subset Sum](https://leetcode.com/problems/partition-equal-subset-sum/) | Medium | dp[sum] boolean knapSack: pick or skip |
| 7 | [494. Target Sum](https://leetcode.com/problems/target-sum/) | Medium | dp[index][sum] = dp[index-1][sum-num] + dp[index-1][sum+num] |
| 8 | [221. Maximal Square](https://leetcode.com/problems/maximal-square/) | Medium | dp[i][j] = 1 + min(above, left, diagonal) of ones |
| 9 | [10. Regular Expression Matching](https://leetcode.com/problems/regular-expression-matching/) | Hard | dp[i][j] — match char, handle `*` zero or more |
| 10 | [97. Interleaving String](https://leetcode.com/problems/interleaving-string/) | Medium | dp[i][j] = s3[i+j-1] matches s1 or s2 with dp |
| 11 | [1155. Number of Dice Rolls With Target Sum](https://leetcode.com/problems/number-of-dice-rolls-with-target-sum/) | Medium | dp[d][target] = sum(dp[d-1][target - face]) |
| 12 | [518. Coin Change II](https://leetcode.com/problems/coin-change-ii/) | Medium | dp[amount] += dp[amount - coin] (unbounded knapSack) |

---

## 15. Backtracking (Permutations, Subsets, N-Queens)

| # | Problem | Difficulty | Hint |
|---|---------|------------|------|
| 1 | [78. Subsets](https://leetcode.com/problems/subsets/) | Medium | DFS: include or skip each element |
| 2 | [90. Subsets II](https://leetcode.com/problems/subsets-ii/) | Medium | Subsets with duplicate handling (sort + skip if same) |
| 3 | [46. Permutations](https://leetcode.com/problems/permutations/) | Medium | Swap or used[] tracking, build path |
| 4 | [47. Permutations II](https://leetcode.com/problems/permutations-ii/) | Medium | Sort + skip duplicates when used[i-1] is false |
| 5 | [39. Combination Sum](https://leetcode.com/problems/combination-sum/) | Medium | DFS with index, same element allowed repeatedly |
| 6 | [40. Combination Sum II](https://leetcode.com/problems/combination-sum-ii/) | Medium | Sort + skip duplicates, each element once |
| 7 | [77. Combinations](https://leetcode.com/problems/combinations/) | Medium | DFS: backtrack with start index, build k-length path |
| 8 | [79. Word Search](https://leetcode.com/problems/word-search/) | Medium | DFS from each cell, track visited with marker |
| 9 | [51. N-Queens](https://leetcode.com/problems/n-queens/) | Hard | Place row-by-row, check cols and diagonals |
| 10 | [52. N-Queens II](https://leetcode.com/problems/n-queens-ii/) | Hard | Count placements, same backtracking |
| 11 | [22. Generate Parentheses](https://leetcode.com/problems/generate-parentheses/) | Medium | Track open/close counts, close ≤ open |
| 12 | [37. Sudoku Solver](https://leetcode.com/problems/sudoku-solver/) | Hard | Try '1'-'9', check row/col/box constraints, backtrack |
| 13 | [17. Letter Combinations of a Phone Number](https://leetcode.com/problems/letter-combinations-of-a-phone-number/) | Medium | Map digit → letters, DFS build combinations |

---

## 16. Intervals (Merge, Insert, Non-Overlapping)

| # | Problem | Difficulty | Hint |
|---|---------|------------|------|
| 1 | [56. Merge Intervals](https://leetcode.com/problems/merge-intervals/) | Medium | Sort by start, merge if overlap |
| 2 | [57. Insert Interval](https://leetcode.com/problems/insert-interval/) | Medium | Add before overlap, merge overlapping, add after |
| 3 | [435. Non-Overlapping Intervals](https://leetcode.com/problems/non-overlapping-intervals/) | Medium | Sort by end, greedy: keep earliest finish |
| 4 | [452. Minimum Number of Arrows to Burst Balloons](https://leetcode.com/problems/minimum-number-of-arrows-to-burst-balloons/) | Medium | Sort by end, count arrows where next.start > last.end |
| 5 | [252. Meeting Rooms](https://leetcode.com/problems/meeting-rooms/) | Easy | Sort by start, check no adjacent overlap |
| 6 | [253. Meeting Rooms II](https://leetcode.com/problems/meeting-rooms-ii/) | Medium | Min-heap of end times: rooms needed |
| 7 | [763. Partition Labels](https://leetcode.com/problems/partition-labels/) | Medium | Last occurrence map, partition when index == last |
| 8 | [986. Interval List Intersections](https://leetcode.com/problems/interval-list-intersections/) | Medium | Two pointers, advance the one ending earlier |
| 9 | [1288. Remove Covered Intervals](https://leetcode.com/problems/remove-covered-intervals/) | Medium | Sort by start asc, end desc; track max end |
| 10 | [352. Data Stream as Disjoint Intervals](https://leetcode.com/problems/data-stream-as-disjoint-intervals/) | Hard | TreeSet of intervals, merge on add |
| 11 | [729. My Calendar I](https://leetcode.com/problems/my-calendar-i/) | Medium | TreeMap or sorted list, check overlap |
| 12 | [1855. Maximum Distance Between a Pair of Values](https://leetcode.com/problems/maximum-distance-between-a-pair-of-values/) | Medium | Two pointers + greedy on sorted arrays |

---

## 17. Matrix (BFS, DFS, Rotation)

| # | Problem | Difficulty | Hint |
|---|---------|------------|------|
| 1 | [48. Rotate Image](https://leetcode.com/problems/rotate-image/) | Medium | Transpose + reverse each row |
| 2 | [54. Spiral Matrix](https://leetcode.com/problems/spiral-matrix/) | Medium | Four boundaries (top, bottom, left, right), shrink |
| 3 | [73. Set Matrix Zeroes](https://leetcode.com/problems/set-matrix-zeroes/) | Medium | Use first row/col as markers, two passes |
| 4 | [36. Valid Sudoku](https://leetcode.com/problems/valid-sudoku/) | Medium | Hash sets for row, col, box (index = 3*(r/3) + c/3) |
| 5 | [289. Game of Life](https://leetcode.com/problems/game-of-life/) | Medium | In-place: use 2-bit encoding (next << 1 | current) |
| 6 | [79. Word Search](https://leetcode.com/problems/word-search/) | Medium | DFS from each cell, backtrack with visited marker |
| 7 | [200. Number of Islands](https://leetcode.com/problems/number-of-islands/) | Medium | DFS/BFS each '1', mark visited (sink island) |
| 8 | [695. Max Area of Island](https://leetcode.com/problems/max-area-of-island/) | Medium | DFS returns area, track max |
| 9 | [994. Rotting Oranges](https://leetcode.com/problems/rotting-oranges/) | Medium | Multi-source BFS, count fresh → rot per minute |
| 10 | [240. Search a 2D Matrix II](https://leetcode.com/problems/search-a-2d-matrix-ii/) | Medium | Start top-right, move down/left based on comparison |
| 11 | [542. 01 Matrix](https://leetcode.com/problems/01-matrix/) | Medium | BFS from all zeros, distance = level |
| 12 | [130. Surrounded Regions](https://leetcode.com/problems/surrounded-regions/) | Medium | DFS from border 'O's, mark safe, flip rest |

---

## 18. Bit Manipulation

| # | Problem | Difficulty | Hint |
|---|---------|------------|------|
| 1 | [136. Single Number](https://leetcode.com/problems/single-number/) | Easy | XOR all — duplicates cancel to 0 |
| 2 | [190. Reverse Bits](https://leetcode.com/problems/reverse-bits/) | Easy | Extract LSB, build result left-shift |
| 3 | [191. Number of 1 Bits](https://leetcode.com/problems/number-of-1-bits/) | Easy | n & (n-1) clears lowest set bit |
| 4 | [231. Power of Two](https://leetcode.com/problems/power-of-two/) | Easy | n > 0 and (n & (n-1)) == 0 |
| 5 | [338. Counting Bits](https://leetcode.com/problems/counting-bits/) | Easy | dp[i] = dp[i >> 1] + (i & 1) |
| 6 | [268. Missing Number](https://leetcode.com/problems/missing-number/) | Easy | XOR all indices + values |
| 7 | [371. Sum of Two Integers](https://leetcode.com/problems/sum-of-two-integers/) | Medium | a ^ b (sum), (a & b) << 1 (carry), repeat |
| 8 | [201. Bitwise AND of Numbers Range](https://leetcode.com/problems/bitwise-and-of-numbers-range/) | Medium | Common prefix of m and n bits |
| 9 | [421. Maximum XOR of Two Numbers in an Array](https://leetcode.com/problems/maximum-xor-of-two-numbers-in-an-array/) | Medium | Binary Trie or bit-by-bit greedy mask |
| 10 | [260. Single Number III](https://leetcode.com/problems/single-number-iii/) | Medium | XOR all → diff bit → group and XOR |
| 11 | [78. Subsets](https://leetcode.com/problems/subsets/) | Medium | For i in 0..2^n, bits determine include |
| 12 | [137. Single Number II](https://leetcode.com/problems/single-number-ii/) | Medium | Count bits mod 3, rebuild result |

---

## Mastery Checklist

### How to Use
- Solve each problem using the **3-pass method** (Understand → Pattern → Code)
- After solving, mark `[x]` below
- Revisit any pattern where fewer than 8/12 are solved

### Patterns

| # | Pattern | Solved | Target |
|---|---------|--------|--------|
| 1 | Arrays | `[ ]` | 12 |
| 2 | Strings | `[ ]` | 12 |
| 3 | Sliding Window | `[ ]` | 10 |
| 4 | Two Pointers | `[ ]` | 12 |
| 5 | Hash Maps & Sets | `[ ]` | 12 |
| 6 | Linked Lists | `[ ]` | 12 |
| 7 | Stacks & Queues | `[ ]` | 12 |
| 8 | Binary Trees | `[ ]` | 12 |
| 9 | BST | `[ ]` | 12 |
| 10 | Heaps & Priority Queues | `[ ]` | 12 |
| 11 | Tries | `[ ]` | 12 |
| 12 | Graphs | `[ ]` | 14 |
| 13 | DP 1D | `[ ]` | 13 |
| 14 | DP 2D | `[ ]` | 12 |
| 15 | Backtracking | `[ ]` | 13 |
| 16 | Intervals | `[ ]` | 12 |
| 17 | Matrix | `[ ]` | 12 |
| 18 | Bit Manipulation | `[ ]` | 12 |

**Total problems**: 220+ across 18 patterns  
**Placement-ready when**: All patterns ≥ 8/12 solved, total ≥ 150 solved

### Weekly Tracking

| Week | Problems Solved | Cumulative | Patterns Covered |
|------|----------------|------------|------------------|
| 1 | — | — | Arrays, Strings |
| 2 | — | — | Sliding Window, Two Pointers |
| 3 | — | — | Hash Maps, Linked Lists |
| 4 | — | — | Stacks & Queues, Binary Trees |
| 5 | — | — | BST, Heaps |
| 6 | — | — | Tries, Graphs |
| 7 | — | — | DP 1D, DP 2D |
| 8 | — | — | Backtracking, Intervals |
| 9 | — | — | Matrix, Bit Manipulation |
| 10 | — | — | Review & Mock Interviews |

> **Tip**: Use the [interview practice loop](../../INTERVIEW-PRACTICE-LOOP.md) to score attempts and schedule retests.

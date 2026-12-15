# Day 22 — Week 4 Review + Mock

---

## Learning Objectives
- Review all Week 4 topics
- Solve 5 mixed problems
- Practice under interview pressure

---

## Part 1: Week 4 Review (1 hour)

### Topics Covered
```
Day 19: DP Basics
Day 20: 1D DP Advanced
Day 21: 2D DP Problems
```

### Day-by-Day Recap

| Day | Topic | Core Concept | Key Technique | Problems Solved |
|-----|-------|-------------|---------------|-----------------|
| 19 | DP Basics | Optimal substructure, overlapping subproblems | Top-down memoization, bottom-up tabulation | 5 |
| 20 | 1D DP Advanced | Fibonacci, climbing stairs, house robber, coin change | State compression to O(1) space | 5 |
| 21 | 2D DP Problems | LCS, edit distance, grid paths, matrix chain | 2D table fill, diagonal traversal for intervals | 5 |
| 22 | Review + Mock | Mixed DP problems under time pressure | Pattern selection, state design, space optimization | 5 |

### Key Patterns
```
1. Fibonacci-like: dp[i] = dp[i-1] + dp[i-2]
2. Decision making: dp[i] = max/min(...)
3. Counting: dp[i] = sum(...)
4. 2D DP: dp[i][j] based on neighbors
```

### Time Complexity Summary
```
Problem                 Time        Space
────────────────────────────────────────
Fibonacci               O(n)        O(n)
Climbing Stairs         O(n)        O(1)
House Robber            O(n)        O(1)
Coin Change             O(n*c)      O(n)
LIS                     O(n^2)      O(n)
LCS                     O(m*n)      O(m*n)
Edit Distance           O(m*n)      O(m*n)
```

---

## Part 2: The DP Decision Framework

Before diving into patterns, internalize this four-step framework that applies to every DP problem:

```
Step 1: STATE DESIGN
  What is the smallest set of parameters that fully describes a subproblem?
  Ask: "What do I need to know at position i to make a decision?"
  Common states: index, remaining capacity, current sum, (i, j) pair.

Step 2: TRANSITION / RECURRENCE
  How does the current state relate to smaller subproblems?
  Ask: "What choices can I make at this state, and what subproblem does each lead to?"
  Common transitions: max/min of two choices, sum over possible choices.

Step 3: BASE CASES
  What are the trivially solvable subproblems with no dependencies?
  Ask: "At what point does the recursion stop naturally?"
  Common bases: dp[0] = 0 or 1, empty string/sequence = 0.

Step 4: COMPUTATION ORDER
  When using tabulation, fill the table so that every dependency is computed first.
  Ask: "Does dp[i] depend on dp[i+1] or dp[i-1]?"
  Left-to-right for forward dependencies, right-to-left for backward.
  Diagonal for interval DP.
```

### State Design Heuristics

| Problem Type | Typical State | Example |
|-------------|---------------|---------|
| Sequence processing | dp[i] = best for prefix 0..i | Climbing Stairs, House Robber |
| Two sequences | dp[i][j] = best for s1[0..i] and s2[0..j] | LCS, Edit Distance |
| Knapsack | dp[i][w] = best value using items 0..i with capacity w | 0/1 Knapsack |
| Interval | dp[i][j] = best for subarray i..j | Matrix Chain, Palindrome partition |
| Grid path | dp[i][j] = best path to cell (i,j) | Unique Paths, Min Path Sum |
| Tree | dp[node] = best for subtree rooted at node | DP on Trees |
| Bitmask | dp[mask] = best for subset represented by mask | Traveling Salesman |

---

## Part 3: Pattern Cheat-Sheets

### 1D DP Pattern Cookbook

| Problem | State | Transition | Base | Space Optimized |
|---------|-------|-----------|------|-----------------|
| Fibonacci | dp[i] | dp[i] = dp[i-1] + dp[i-2] | dp[0]=0, dp[1]=1 | Two variables |
| Climbing Stairs | dp[i] | dp[i] = dp[i-1] + dp[i-2] | dp[1]=1, dp[2]=2 | Two variables |
| House Robber | dp[i] | dp[i] = max(dp[i-1], dp[i-2]+nums[i]) | dp[0]=nums[0] | Two variables |
| House Robber II | Two passes | Run House Robber on 0..n-2 and 1..n-1 | Same | Two variables each |
| Coin Change | dp[amt] | dp[amt] = min(dp[amt], dp[amt-coin]+1) | dp[0]=0 | 1D array |
| Coin Change II | dp[amt] | dp[amt] = sum(dp[amt-coin]) for each coin | dp[0]=1 | 1D array |
| Decode Ways | dp[i] | dp[i] = dp[i-1] (if valid) + dp[i-2] (if valid 2-char) | dp[0]=1, dp[1]=1 | Two variables |
| Word Break | dp[i] | dp[i] = OR(dp[j] and s[j:i] in dict) for j < i | dp[0]=True | 1D array |

### Knapsack Variants

| Variant | State | Transition | Key Difference |
|---------|-------|-----------|----------------|
| 0/1 Knapsack | dp[i][w] | max(dp[i-1][w], dp[i-1][w-wt[i]]+val[i]) | Each item used at most once |
| Unbounded Knapsack | dp[i][w] | max(dp[i-1][w], dp[i][w-wt[i]]+val[i]) | Items reusable, same row reference |
| Subset Sum | dp[i][s] | dp[i-1][s] or dp[i-1][s-nums[i]] | Boolean, target sum |
| Partition Equal Subset | dp[i][s] | Subset Sum on nums with target = total/2 | Check if sum/2 reachable |
| Target Sum | dp[i][s] | dp[i-1][s-nums[i]] + dp[i-1][s+nums[i]] | Signed sums |

### LIS / LCS / Edit Distance

| Problem | State | Transition | Time | Space Optimized |
|---------|-------|-----------|------|-----------------|
| LIS (O(n^2)) | dp[i] = LIS ending at i | dp[i] = max(dp[j]+1) for j<i and nums[j]<nums[i] | O(n^2) | O(n) with patience sort |
| LIS (O(n log n)) | tails array | Binary search for position to replace/append | O(n log n) | O(n) |
| LCS | dp[i][j] | match: dp[i-1][j-1]+1; else: max(dp[i-1][j],dp[i][j-1]) | O(mn) | O(min(m,n)) |
| Edit Distance | dp[i][j] | min(replace, insert, delete costs) + subproblem | O(mn) | O(min(m,n)) with careful rollback |

### Grid DP Pattern Cookbook

| Problem | State | Transition | Direction |
|---------|-------|-----------|-----------|
| Unique Paths | dp[i][j] = paths to (i,j) | dp[i][j] = dp[i-1][j] + dp[i][j-1] | Top-left to bottom-right |
| Min Path Sum | dp[i][j] = min cost to (i,j) | dp[i][j] = grid[i][j] + min(dp[i-1][j], dp[i][j-1]) | Top-left to bottom-right |
| Maximal Square | dp[i][j] = max side of square ending here | dp[i][j] = min(dp[i-1][j],dp[i][j-1],dp[i-1][j-1])+1 | Top-left to bottom-right |
| Unique Paths II (obstacles) | dp[i][j] = paths avoiding obstacles | Same as Unique Paths but dp[i][j]=0 if obstacle | Top-left to bottom-right |
| Dungeon Game | dp[i][j] = min HP needed at (i,j) | dp[i][j] = max(1, min(dp[i+1][j],dp[i][j+1]) - hp[i][j]) | Bottom-right to top-left |

### Interval DP Pattern

| Problem | State | Transition | Fill Order |
|---------|-------|-----------|------------|
| Matrix Chain Multiplication | dp[i][j] = min cost to multiply i..j | dp[i][j] = min(dp[i][k]+dp[k+1][j]+cost) for k in i..j-1 | Diagonal by length |
| Palindrome Partitioning | dp[i][j] = min cuts for s[i..j] | dp[i][j] = 0 if palindrome, else min(dp[i][k]+dp[k+1][j])+1 | Diagonal by length |
| Burst Balloons | dp[i][j] = max coins bursting i..j | dp[i][j] = max(dp[i][k-1]+dp[k+1][j]+points) for k in i..j | Diagonal by length |
| Longest Palindromic Subseq | dp[i][j] = LPS in s[i..j] | match: dp[i+1][j-1]+2; else: max(dp[i+1][j],dp[i][j-1]) | Diagonal by length |

### Space Optimization Recipies

| Original Space | Optimized Space | When Applicable | Technique |
|---------------|----------------|-----------------|-----------|
| O(n) dp array | O(1) two variables | Only dp[i-1] and dp[i-2] needed | Rolling variables |
| O(n) dp array | O(w) sliding window | dp[i] depends on recent w values | Deque or circular buffer |
| O(m*n) 2D table | O(n) single row | dp[i][j] depends only on dp[i-1][*] | Single row, overwrite left-to-right |
| O(m*n) 2D table | O(min(m,n)) | Symmetric dependence | Transpose to smaller dimension |
| O(2^n) bitmask | O(n*2^n) memoized | Only for n <= 20 | Memoization with bitmask state |

---

## Part 4: Mock Problems (3 hours)

### Problem 1: Climbing Stairs (Easy)
```
Climb n stairs, 1 or 2 steps at a time.

Input: n = 3
Output: 3
```

**Solution O(n)**
```python
def climb_stairs(n):
    if n <= 2:
        return n
    
    a, b = 1, 2
    
    for _ in range(3, n + 1):
        a, b = b, a + b
    
    return b
```

### Problem 2: House Robber (Medium)
```
Rob houses (no two adjacent), maximize money.

Input: nums = [1, 2, 3, 1]
Output: 4
```

**Solution O(n)**
```python
def rob(nums):
    if not nums:
        return 0
    
    if len(nums) == 1:
        return nums[0]
    
    prev2, prev1 = nums[0], max(nums[0], nums[1])
    
    for i in range(2, len(nums)):
        curr = max(prev1, prev2 + nums[i])
        prev2, prev1 = prev1, curr
    
    return prev1
```

### Problem 3: Longest Common Subsequence (Medium)
```
Find length of longest common subsequence.

Input: text1 = "abcde", text2 = "ace"
Output: 3
```

**Solution O(m * n)**
```python
def longest_common_subsequence(text1, text2):
    m, n = len(text1), len(text2)
    dp = [[0] * (n + 1) for _ in range(m + 1)]
    
    for i in range(1, m + 1):
        for j in range(1, n + 1):
            if text1[i-1] == text2[j-1]:
                dp[i][j] = dp[i-1][j-1] + 1
            else:
                dp[i][j] = max(dp[i-1][j], dp[i][j-1])
    
    return dp[m][n]
```

### Problem 4: Coin Change (Medium)
```
Find minimum coins to make amount.

Input: coins = [1, 5, 10, 25], amount = 30
Output: 2
```

**Solution O(amount * coins)**
```python
def coin_change(coins, amount):
    dp = [float('inf')] * (amount + 1)
    dp[0] = 0
    
    for i in range(1, amount + 1):
        for coin in coins:
            if coin <= i:
                dp[i] = min(dp[i], dp[i - coin] + 1)
    
    return dp[amount] if dp[amount] != float('inf') else -1
```

### Problem 5: Unique Paths (Medium)
```
Count unique paths from top-left to bottom-right.

Input: m = 3, n = 7
Output: 28
```

**Solution O(m * n)**
```python
def unique_paths(m, n):
    dp = [1] * n
    
    for i in range(1, m):
        for j in range(1, n):
            dp[j] += dp[j-1]
    
    return dp[n-1]
```

---

## Part 5: Must-Know Problems (12 Total)

### Problem 1: Fibonacci Number (LC 509)
**Approach:** dp[i] = dp[i-1] + dp[i-2]. Start from dp[0]=0, dp[1]=1. Optimize to O(1) with two variables.
**Complexity:** O(n) time, O(1) space optimized.
**Sketch:** `a,b=0,1; for i in range(2,n+1): a,b=b,a+b; return b.`

### Problem 2: Climbing Stairs (LC 70)
**Approach:** Same as Fibonacci: dp[i] = dp[i-1] + dp[i-2] where dp[i] counts ways to reach step i.
**Complexity:** O(n) time, O(1) space.
**Sketch:** `a,b=1,2; for i in range(2,n): a,b=b,a+b; return b.`

### Problem 3: House Robber (LC 198)
**Approach:** dp[i] = max(dp[i-1], dp[i-2] + nums[i]). At each house, skip or rob.
**Complexity:** O(n) time, O(1) space.
**Sketch:** `prev2, prev1 = nums[0], max(nums[0], nums[1]); for i in 2..n: curr=max(prev1, prev2+nums[i]).`

### Problem 4: Coin Change (LC 322)
**Approach:** dp[amt] = min(dp[amt], dp[amt-coin] + 1) for each coin. Bottom-up from 1 to amount.
**Complexity:** O(amount * coins) time, O(amount) space.
**Sketch:** `dp=[inf]*(amount+1); dp[0]=0; for amt in 1..amount: for coin: dp[amt]=min(dp[amt], dp[amt-coin]+1).`

### Problem 5: Longest Increasing Subsequence (LC 300)
**Approach:** O(n^2): dp[i] = max length LIS ending at i. O(n log n): maintain tails array with binary search.
**Complexity:** O(n log n) time, O(n) space.
**Sketch:** `tails = []; for x in nums: pos = bisect_left(tails, x); if pos == len(tails): tails.append(x) else: tails[pos] = x.`

### Problem 6: Longest Common Subsequence (LC 1143)
**Approach:** dp[i][j] = length of LCS of text1[0..i-1] and text2[0..j-1]. Match adds 1, mismatch takes max of two directions.
**Complexity:** O(m*n) time, O(m*n) space, O(min(m,n)) optimized.
**Sketch:** `if text1[i]==text2[j]: dp[i][j]=dp[i-1][j-1]+1 else: dp[i][j]=max(dp[i-1][j],dp[i][j-1]).`

### Problem 7: Edit Distance (LC 72)
**Approach:** dp[i][j] = min operations to convert word1[0..i-1] to word2[0..j-1]. Three choices: insert, delete, replace.
**Complexity:** O(m*n) time, O(m*n) space.
**Sketch:** `if match: dp[i][j]=dp[i-1][j-1]; else: dp[i][j]=1+min(dp[i-1][j],dp[i][j-1],dp[i-1][j-1]).`

### Problem 8: 0/1 Knapsack (LC 416 variant)
**Approach:** dp[i][w] = max value using first i items with capacity w. Two choices: include or exclude item i.
**Complexity:** O(n*W) time, O(W) space optimized.
**Sketch:** `for item in reversed: for w in W..wt[item]: dp[w]=max(dp[w], dp[w-wt]+val).`

### Problem 9: Unique Paths (LC 62)
**Approach:** dp[i][j] = dp[i-1][j] + dp[i][j-1]. Single row optimization since only previous row needed.
**Complexity:** O(m*n) time, O(n) space.
**Sketch:** `row=[1]*n; for i in 1..m: for j in 1..n: row[j]+=row[j-1].`

### Problem 10: Longest Palindromic Subsequence (LC 516)
**Approach:** Interval DP on s. dp[i][j] = LPS length in s[i..j]. Fill diagonal by increasing length.
**Complexity:** O(n^2) time, O(n^2) space.
**Sketch:** `for length 2..n: for i in 0..n-length: j=i+length-1; if match: dp[i][j]=dp[i+1][j-1]+2; else: max(dp[i+1][j],dp[i][j-1]).`

### Problem 11: Word Break (LC 139)
**Approach:** dp[i] = True if s[0..i-1] can be segmented. For each i, check all j < i where dp[j] is True and s[j..i] is in dictionary.
**Complexity:** O(n^2 * k) time where k is max word length, O(n) space.
**Sketch:** `dp[0]=True; for i in 1..n: for j in 0..i: dp[i] = dp[i] or (dp[j] and s[j:i] in wordSet).`

### Problem 12: Minimum Path Sum (LC 64)
**Approach:** dp[i][j] = minimum cost to reach (i, j) from (0, 0). dp[i][j] = grid[i][j] + min(dp[i-1][j], dp[i][j-1]).
**Complexity:** O(m*n) time, O(n) space optimized.
**Sketch:** `dp = [0]*n; for i in 0..m: for j in 0..n: dp[j] = grid[i][j] + min(dp[j], dp[j-1]) (with boundary checks).`

---

## Part 6: Common Mistakes

1. **Using the wrong recurrence direction.** If dp[i] depends on dp[i+1] (as in dungeon game or stock problems with future constraint), you must fill the table from right to left or bottom to top. Left-to-right produces incorrect results.

2. **Off-by-one in base cases.** Setting dp[0] = 0 when the problem requires dp[0] = 1 (or vice versa) silently propagates through the entire table. Verify your base case against a trivial input of size 1.

3. **Confusing 0/1 knapsack with unbounded knapsack.** In 0/1 knapsack, iterate capacity in reverse to avoid reusing the item. In unbounded knapsack, iterate forward. Reversing this produces wrong answers by allowing multiple uses when only one is permitted.

4. **Forgetting to handle the "impossible" case.** Initialize dp values to infinity (for minimization) or -1 (for reachability) and check before using. Defaulting to 0 makes it look like a valid zero-cost path exists when none does.

5. **Memoizing with the wrong key.** In LIS, memoizing on index alone works, but memoizing on index + last-selected-value without proper pruning leads to exponential states. Choose the minimal sufficient state.

6. **Space optimization destroying the computation order.** When compressing a 2D table to 1D, verify that the overwrite direction does not corrupt values needed by later cells in the same row.

7. **Not pruning impossible states in 2D DP.** In edit distance or LCS, dp[i][0] and dp[0][j] are base cases. Filling them inside the inner loop instead of beforehand leads to using uninitialized values.

8. **Confusing subsequence with substring.** Subsequence allows non-contiguous elements; substring requires contiguity. Applying a subsequence recurrence to a substring problem (or vice versa) produces wrong answers.

9. **Forgetting that dp values can overflow.** In counting problems like "number of ways", the answer can exceed 32-bit integer range. Use modulo arithmetic if the problem specifies it, or Python's arbitrary-precision integers.

10. **Skipping the transition verification on small inputs.** Before committing to a recurrence, manually compute dp[0], dp[1], dp[2] by hand. A wrong transition often shows up by the third value.

11. **Using recursion without memoization for overlapping subproblems.** Pure recursion on Fibonacci recomputes exponentially many times. Always add a memoization cache or convert to tabulation for DP problems.

12. **Mixing up "minimum" vs "maximum" initialization.** For maximization problems, initialize dp to negative infinity or -1. For minimization, initialize to positive infinity. A mismatched initial value silently clips the answer.

---

## Part 7: Mock Interview (1 hour)

### Mock Question 1
```
Given a string, find the longest palindromic subsequence.

Input: s = "bbbab"
Output: 4 ("bbbb")
```

**Solution O(n^2)**
```python
def longest_palindrome_subseq(s):
    n = len(s)
    dp = [[0] * n for _ in range(n)]
    
    for i in range(n):
        dp[i][i] = 1
    
    for length in range(2, n + 1):
        for i in range(n - length + 1):
            j = i + length - 1
            
            if s[i] == s[j]:
                dp[i][j] = dp[i+1][j-1] + 2
            else:
                dp[i][j] = max(dp[i+1][j], dp[i][j-1])
    
    return dp[0][n-1]
```

### Mock Question 2
```
Given a matrix, find the largest square containing only 1s.

Input: matrix = [["1","0","1","0","0"],["1","0","1","1","1"],["1","1","1","1","1"],["1","0","0","1","0"]]
Output: 4
```

**Solution O(m * n)**
```python
def maximal_square(matrix):
    if not matrix:
        return 0
    
    m, n = len(matrix), len(matrix[0])
    dp = [[0] * (n + 1) for _ in range(m + 1)]
    max_side = 0
    
    for i in range(1, m + 1):
        for j in range(1, n + 1):
            if matrix[i-1][j-1] == '1':
                dp[i][j] = min(dp[i-1][j], dp[i][j-1], dp[i-1][j-1]) + 1
                max_side = max(max_side, dp[i][j])
    
    return max_side * max_side
```

---

## Part 8: Weekly Quiz (5 MCQs)

**Q1.** What is the key property that must exist for a problem to be solvable with dynamic programming?
(a) The problem must involve arrays or strings.
(b) The problem must have overlapping subproblems and optimal substructure.
(c) The problem must be solvable with a greedy approach.
(d) The problem must have only one possible decision at each step.

**Answer: B**

**Q2.** In the 0/1 Knapsack problem, why do we iterate the capacity in reverse when using a 1D DP array?
(a) To reduce space complexity.
(b) To ensure each item is used at most once by not overwriting values needed for the current item.
(c) To process items in sorted order.
(d) To handle negative weights.

**Answer: B**

**Q3.** What is the time complexity of the O(n log n) solution for Longest Increasing Subsequence?
(a) O(n)
(b) O(n log n)
(c) O(n^2)
(d) O(log n)

**Answer: B**

**Q4.** In Edit Distance, what are the three operations allowed to transform one string into another?
(a) Copy, Delete, Paste
(b) Insert, Delete, Replace
(c) Add, Remove, Swap
(d) Shift, Rotate, Flip

**Answer: B**

**Q5.** Why is the dungeon game problem solved by filling the DP table from bottom-right to top-left instead of top-left to bottom-right?
(a) Because the princess is at the bottom-right.
(b) Because the required HP at each cell depends on the minimum HP needed to proceed, which is determined by cells to the right and below.
(c) To avoid integer overflow.
(d) It does not matter; both directions give the same answer.

**Answer: B**

---

## Part 9: Week 4 Summary

### Problems Solved
```
Day 19: 5 problems (DP Basics)
Day 20: 5 problems (1D DP Advanced)
Day 21: 5 problems (2D DP)
Day 22: 5 problems (Review + Mock)

Total: 20 problems
```

### Key Takeaways
```
1. Use memoization for recursive DP
2. Use tabulation for iterative DP
3. Identify optimal substructure
4. Space optimization possible in many cases
5. Practice pattern recognition
```

### What to Review Next
- Redo all 12 must-know problems without looking at solutions; aim for correct recurrence within 10 minutes each.
- Practice space optimization by hand on Coin Change and LIS to ensure you understand the variable replacement logic.
- Work through 3 interval DP problems (Matrix Chain Multiplication, Palindrome Partitioning, Burst Balloons) to solidify the diagonal fill pattern.
- Study DP on trees where the state is defined on nodes rather than indices.
- Move to Week 5: Sorting + Searching, which builds efficient primitives that DP solutions sometimes replace.

---

## Next Step

**Start Week 5: Sorting + Searching**

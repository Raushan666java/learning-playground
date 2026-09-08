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
─────────────────────────────────────────
Fibonacci               O(n)        O(n)
Climbing Stairs         O(n)        O(1)
House Robber            O(n)        O(1)
Coin Change             O(n×c)      O(n)
LIS                     O(n²)       O(n)
LCS                     O(m×n)      O(m×n)
Edit Distance           O(m×n)      O(m×n)
```

---

## Part 2: Mock Problems (3 hours)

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

**Solution O(m × n)**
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

**Solution O(amount × coins)**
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

**Solution O(m × n)**
```python
def unique_paths(m, n):
    dp = [1] * n
    
    for i in range(1, m):
        for j in range(1, n):
            dp[j] += dp[j-1]
    
    return dp[n-1]
```

---

## Part 3: Mock Interview (1 hour)

### Mock Question 1
```
Given a string, find the longest palindromic subsequence.

Input: s = "bbbab"
Output: 4 ("bbbb")
```

**Solution O(n²)**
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

**Solution O(m × n)**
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

## Part 4: Week 4 Summary (30 minutes)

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

### Next Week Preview
```
Week 5: Sorting + Searching
- Bubble Sort, Merge Sort, Quick Sort
- Binary Search variations
- Heap operations
```

---

## Next Step

**Start Week 5: Sorting + Searching**

Want me to create the detailed daily lessons?

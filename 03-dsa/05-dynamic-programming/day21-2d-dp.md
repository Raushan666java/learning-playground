# Day 21 — 2D DP Problems

---

## Learning Objectives
- Master 2D DP problems
- Learn grid-based DP
- Practice with 5 problems

---

## Part 1: 2D DP Concept (1 hour)

### What is 2D DP?
```
DP with two dimensions (rows × columns)

Use cases:
- Grid problems
- String comparison
- Matrix chain multiplication
```

### Template
```python
def two_d_dp(grid):
    m, n = len(grid), len(grid[0])
    dp = [[0] * n for _ in range(m)]
    
    # Base cases
    dp[0][0] = grid[0][0]
    
    # Fill table
    for i in range(m):
        for j in range(n):
            # dp[i][j] = ...
            pass
    
    return dp[m-1][n-1]
```

---

## Part 2: Problem Solving (3 hours)

### Problem 1: Longest Common Subsequence
```
Find length of longest common subsequence.

Input: text1 = "abcde", text2 = "ace"
Output: 3 ("ace")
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

# Test
print(longest_common_subsequence("abcde", "ace"))  # 3
```

### Problem 2: Edit Distance
```
Find minimum operations to convert word1 to word2.

Input: word1 = "horse", word2 = "ros"
Output: 3 (horse → rorse → rose → ros)
```

**Solution O(m × n)**
```python
def min_distance(word1, word2):
    m, n = len(word1), len(word2)
    dp = [[0] * (n + 1) for _ in range(m + 1)]
    
    for i in range(m + 1):
        dp[i][0] = i
    
    for j in range(n + 1):
        dp[0][j] = j
    
    for i in range(1, m + 1):
        for j in range(1, n + 1):
            if word1[i-1] == word2[j-1]:
                dp[i][j] = dp[i-1][j-1]
            else:
                dp[i][j] = 1 + min(dp[i-1][j], dp[i][j-1], dp[i-1][j-1])
    
    return dp[m][n]

# Test
print(min_distance("horse", "ros"))  # 3
print(min_distance("intention", "execution"))  # 5
```

### Problem 3: Unique Paths
```
Count unique paths from top-left to bottom-right.

Input: m = 3, n = 7
Output: 28
```

**Solution O(m × n)**
```python
def unique_paths(m, n):
    dp = [[1] * n for _ in range(m)]
    
    for i in range(1, m):
        for j in range(1, n):
            dp[i][j] = dp[i-1][j] + dp[i][j-1]
    
    return dp[m-1][n-1]

# Test
print(unique_paths(3, 7))  # 28
print(unique_paths(3, 2))  # 3
```

### Problem 4: Minimum Path Sum
```
Find path with minimum sum from top-left to bottom-right.

Input: grid = [[1,3,1],[1,5,1],[4,2,1]]
Output: 7
```

**Solution O(m × n)**
```python
def min_path_sum(grid):
    m, n = len(grid), len(grid[0])
    dp = [[0] * n for _ in range(m)]
    
    dp[0][0] = grid[0][0]
    
    for i in range(1, m):
        dp[i][0] = dp[i-1][0] + grid[i][0]
    
    for j in range(1, n):
        dp[0][j] = dp[0][j-1] + grid[0][j]
    
    for i in range(1, m):
        for j in range(1, n):
            dp[i][j] = min(dp[i-1][j], dp[i][j-1]) + grid[i][j]
    
    return dp[m-1][n-1]

# Test
print(min_path_sum([[1,3,1],[1,5,1],[4,2,1]]))  # 7
```

### Problem 5: Coin Change II
```
Count number of ways to make amount.

Input: amount = 5, coins = [1, 2, 5]
Output: 4
```

**Solution O(amount × coins)**
```python
def change(amount, coins):
    dp = [0] * (amount + 1)
    dp[0] = 1
    
    for coin in coins:
        for i in range(coin, amount + 1):
            dp[i] += dp[i - coin]
    
    return dp[amount]

# Test
print(change(5, [1, 2, 5]))  # 4
print(change(3, [2]))  # 0
```

---

## Part 3: Interview Questions (30 minutes)

### Q1: How to solve LCS?
**Answer:** 2D DP where dp[i][j] = length of LCS of text1[0:i] and text2[0:j].

### Q2: Edit Distance operations?
**Answer:** Insert, Delete, Replace. dp[i][j] = min operations to convert word1[0:i] to word2[0:j].

### Q3: Unique Paths approach?
**Answer:** dp[i][j] = dp[i-1][j] + dp[i][j-1] (paths from above + paths from left).

### Q4: Minimum Path Sum?
**Answer:** dp[i][j] = min(dp[i-1][j], dp[i][j-1]) + grid[i][j].

### Q5: Coin Change II pattern?
**Answer:** Unbounded knapsack - iterate coins first, then amounts.

---

## Part 4: Daily Practice (30 minutes)

### Today's Problems
```
1. Longest Common Subsequence (Medium) ✅
2. Edit Distance (Medium) ✅
3. Unique Paths (Medium) ✅
4. Minimum Path Sum (Medium) ✅
5. Coin Change II (Medium) ✅
```

### Tomorrow's Preview
```
Day 22: Week 4 Review + Mock
- Review all problems
- Solve 5 mixed problems
- Mock interview
```

---

## Summary

```
Today's Topics:
- 2D DP problems
- Grid-based DP
- 5 problems solved

Key Takeaways:
- LCS: Compare characters, build 2D table
- Edit Distance: Insert/Delete/Replace operations
- Unique Paths: Sum of paths from above and left
```

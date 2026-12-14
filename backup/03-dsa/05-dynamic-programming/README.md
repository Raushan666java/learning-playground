# Dynamic Programming — DSA Fundamentals

---

## Learning Objectives
- Understand Dynamic Programming concepts
- Learn Memoization (Top-Down)
- Learn Tabulation (Bottom-Up)
- Master classic DP problems
- Practice with real interview problems

---

## 1. What is Dynamic Programming?

DP is an algorithmic technique for solving optimization problems by breaking them down into simpler subproblems and storing the results of subproblems to avoid redundant computations.

### Key Concepts
```
1. Optimal Substructure
   - Optimal solution contains optimal solutions to subproblems

2. Overlapping Subproblems
   - Same subproblems are solved multiple times
```

### Example: Fibonacci
```
Without DP: O(2^n) - Exponential
With DP: O(n) - Linear
```

---

## 2. Memoization (Top-Down)

### What is Memoization?
``Start from main problem and break down into subproblems, storing results."

```python
# Fibonacci with Memoization
def fibonacci_memo(n, memo={}):
    if n in memo:
        return memo[n]
    
    if n <= 1:
        return n
    
    memo[n] = fibonacci_memo(n - 1, memo) + fibonacci_memo(n - 2, memo)
    return memo[n]

print(fibonacci_memo(10))  # 55
```

### Example: Climbing Stairs
```python
def climb_stairs(n, memo={}):
    if n in memo:
        return memo[n]
    
    if n <= 2:
        return n
    
    memo[n] = climb_stairs(n - 1, memo) + climb_stairs(n - 2, memo)
    return memo[n]

print(climb_stairs(5))  # 8
```

---

## 3. Tabulation (Bottom-Up)

### What is Tabulation?
"Start from smallest subproblems and build up to the main problem."

```python
# Fibonacci with Tabulation
def fibonacci_tab(n):
    if n <= 1:
        return n
    
    dp = [0] * (n + 1)
    dp[1] = 1
    
    for i in range(2, n + 1):
        dp[i] = dp[i - 1] + dp[i - 2]
    
    return dp[n]

print(fibonacci_tab(10))  # 55
```

### Example: Climbing Stairs
```python
def climb_stairs(n):
    if n <= 2:
        return n
    
    dp = [0] * (n + 1)
    dp[1] = 1
    dp[2] = 2
    
    for i in range(3, n + 1):
        dp[i] = dp[i - 1] + dp[i - 2]
    
    return dp[n]

print(climb_stairs(5))  # 8
```

---

## 4. Classic DP Problems

### Problem 1: 0/1 Knapsack
```python
def knapsack(weights, values, capacity):
    n = len(weights)
    dp = [[0] * (capacity + 1) for _ in range(n + 1)]
    
    for i in range(1, n + 1):
        for w in range(1, capacity + 1):
            if weights[i - 1] <= w:
                dp[i][w] = max(
                    values[i - 1] + dp[i - 1][w - weights[i - 1]],
                    dp[i - 1][w]
                )
            else:
                dp[i][w] = dp[i - 1][w]
    
    return dp[n][capacity]

weights = [2, 3, 4, 5]
values = [3, 4, 5, 6]
capacity = 8
print(knapsack(weights, values, capacity))  # 10
```

### Problem 2: Longest Common Subsequence
```python
def lcs(s1, s2):
    m, n = len(s1), len(s2)
    dp = [[0] * (n + 1) for _ in range(m + 1)]
    
    for i in range(1, m + 1):
        for j in range(1, n + 1):
            if s1[i - 1] == s2[j - 1]:
                dp[i][j] = dp[i - 1][j - 1] + 1
            else:
                dp[i][j] = max(dp[i - 1][j], dp[i][j - 1])
    
    return dp[m][n]

print(lcs("abcde", "ace"))  # 3
```

### Problem 3: Coin Change
```python
def coin_change(coins, amount):
    dp = [float('inf')] * (amount + 1)
    dp[0] = 0
    
    for coin in coins:
        for i in range(coin, amount + 1):
            dp[i] = min(dp[i], dp[i - coin] + 1)
    
    return dp[amount] if dp[amount] != float('inf') else -1

print(coin_change([1, 5, 10, 25], 30))  # 2
```

### Problem 4: Longest Increasing Subsequence
```python
def lis(nums):
    n = len(nums)
    dp = [1] * n
    
    for i in range(1, n):
        for j in range(i):
            if nums[j] < nums[i]:
                dp[i] = max(dp[i], dp[j] + 1)
    
    return max(dp)

print(lis([10, 9, 2, 5, 3, 7, 101, 18]))  # 4
```

### Problem 5: Maximum Subarray (Kadane's)
```python
def max_subarray(nums):
    max_current = max_global = nums[0]
    
    for i in range(1, len(nums)):
        max_current = max(nums[i], max_current + nums[i])
        if max_current > max_global:
            max_global = max_current
    
    return max_global

print(max_subarray([-2, 1, -3, 4, -1, 2, 1, -5, 4]))  # 6
```

---

## 5. Memoization vs Tabulation

| Aspect | Memoization | Tabulation |
|--------|-------------|------------|
| Direction | Top-Down | Bottom-Up |
| Approach | Recursive | Iterative |
| Space | O(n) | O(n) |
| Speed | Slower (recursion) | Faster |

---

## 6. Interview Problems

### Problem 1: House Robber
```python
def rob(nums):
    if not nums:
        return 0
    
    if len(nums) == 1:
        return nums[0]
    
    dp = [0] * len(nums)
    dp[0] = nums[0]
    dp[1] = max(nums[0], nums[1])
    
    for i in range(2, len(nums)):
        dp[i] = max(dp[i - 1], dp[i - 2] + nums[i])
    
    return dp[-1]

print(rob([1, 2, 3, 1]))  # 4
print(rob([2, 7, 9, 3, 1]))  # 12
```

### Problem 2: Unique Paths
```python
def unique_paths(m, n):
    dp = [[1] * n for _ in range(m)]
    
    for i in range(1, m):
        for j in range(1, n):
            dp[i][j] = dp[i - 1][j] + dp[i][j - 1]
    
    return dp[m - 1][n - 1]

print(unique_paths(3, 7))  # 28
```

### Problem 3: Minimum Path Sum
```python
def min_path_sum(grid):
    m, n = len(grid), len(grid[0])
    
    for i in range(1, m):
        grid[i][0] += grid[i - 1][0]
    
    for j in range(1, n):
        grid[0][j] += grid[0][j - 1]
    
    for i in range(1, m):
        for j in range(1, n):
            grid[i][j] += min(grid[i - 1][j], grid[i][j - 1])
    
    return grid[m - 1][n - 1]

grid = [[1, 3, 1], [1, 5, 1], [4, 2, 1]]
print(min_path_sum(grid))  # 7
```

---

## 7. DP Patterns

### Pattern 1: Linear DP
```
Problems: Fibonacci, Climbing Stairs, House Robber
State: dp[i] depends on dp[i-1] and dp[i-2]
```

### Pattern 2: Grid DP
```
Problems: Unique Paths, Minimum Path Sum
State: dp[i][j] depends on dp[i-1][j] and dp[i][j-1]
```

### Pattern 3: Knapsack
```
Problems: 0/1 Knapsack, Subset Sum, Coin Change
State: dp[i][w] depends on previous items and capacity
```

### Pattern 4: String DP
```
Problems: LCS, Edit Distance, Palindrome
State: dp[i][j] depends on substrings
```

---

## 8. Interview Questions

### Q1: What is dynamic programming?
**Answer:** Algorithmic technique for solving optimization problems by breaking them into subproblems and storing results.

### Q2: What is the difference between memoization and tabulation?
**Answer:**
- Memoization: Top-down, recursive
- Tabulation: Bottom-up, iterative

### Q3: When to use DP?
**Answer:** When problem has optimal substructure and overlapping subproblems.

### Q4: What is the time complexity of DP?
**Answer:** Usually O(n) or O(n²) depending on the number of states.

### Q5: How to identify DP problems?
**Answer:** Look for optimization (max/min), counting, or decision problems with overlapping subproblems.

---

## 9. Summary

| Problem | Approach | Time | Space |
|---------|----------|------|-------|
| Fibonacci | Memo/Tab | O(n) | O(n) |
| Climbing Stairs | Tab | O(n) | O(n) |
| Knapsack | Tab | O(nW) | O(nW) |
| LCS | Tab | O(mn) | O(mn) |
| Coin Change | Tab | O(n²) | O(n) |

---

## Next: Problem Solving Patterns
We'll cover common patterns for solving coding problems.

# Day 19 — Dynamic Programming Basics

---

## Learning Objectives
- Understand Dynamic Programming (DP)
- Learn Memoization vs Tabulation
- Master 1D DP problems
- Practice with 5 problems

---

## Part 1: DP Concept (1 hour)

### What is Dynamic Programming?
```
DP: Solve complex problems by breaking into subproblems

Key Idea:
- Store solutions to subproblems
- Reuse solutions instead of recomputing
- Optimize from exponential to polynomial time
```

### Memoization vs Tabulation
```
Memoization (Top-Down):
- Use recursion
- Cache results
- Only compute when needed

Tabulation (Bottom-Up):
- Use iteration
- Fill table from base cases
- Compute all subproblems
```

### When to Use DP?
```
1. Optimal Substructure
   - Optimal solution contains optimal sub-solutions

2. Overlapping Subproblems
   - Same subproblems solved multiple times

3. Examples:
   - Fibonacci numbers
   - Knapsack problem
   - Longest Common Subsequence
```

---

## Part 2: Problem Solving (3 hours)

### Problem 1: Fibonacci Number
```
Calculate nth Fibonacci number.

Input: n = 5
Output: 5 (0, 1, 1, 2, 3, 5)
```

**Solution 1: Recursion O(2^n)**
```python
def fib(n):
    if n <= 1:
        return n
    return fib(n - 1) + fib(n - 2)
```

**Solution 2: Memoization O(n)**
```python
def fib(n, memo={}):
    if n in memo:
        return memo[n]
    
    if n <= 1:
        return n
    
    memo[n] = fib(n - 1, memo) + fib(n - 2, memo)
    return memo[n]

# Test
print(fib(10))  # 55
```

**Solution 3: Tabulation O(n)**
```python
def fib(n):
    if n <= 1:
        return n
    
    dp = [0] * (n + 1)
    dp[1] = 1
    
    for i in range(2, n + 1):
        dp[i] = dp[i - 1] + dp[i - 2]
    
    return dp[n]

# Test
print(fib(10))  # 55
```

### Problem 2: Climbing Stairs
```
Climb n stairs, 1 or 2 steps at a time.

Input: n = 3
Output: 3 (1+1+1, 1+2, 2+1)
```

**Solution O(n)**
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

# Test
print(climb_stairs(3))  # 3
print(climb_stairs(5))  # 8
```

### Problem 3: House Robber
```
Rob houses (no two adjacent), maximize money.

Input: nums = [1, 2, 3, 1]
Output: 4 (rob house 1 and 3)
```

**Solution O(n)**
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

# Test
print(rob([1, 2, 3, 1]))  # 4
print(rob([2, 7, 9, 3, 1]))  # 12
```

### Problem 4: Coin Change
```
Find minimum coins to make amount.

Input: coins = [1, 5, 10, 25], amount = 30
Output: 2 (25 + 5)
```

**Solution O(amount × coins)**
```python
def coin_change(coins, amount):
    dp = [float('inf')] * (amount + 1)
    dp[0] = 0
    
    for i in range(1, amount + 1):
        for coin in coins:
            if coin <= i and dp[i - coin] + 1 < dp[i]:
                dp[i] = dp[i - coin] + 1
    
    return dp[amount] if dp[amount] != float('inf') else -1

# Test
print(coin_change([1, 5, 10, 25], 30))  # 2
print(coin_change([2], 3))  # -1
```

### Problem 5: Maximum Subarray
```
Find contiguous subarray with largest sum.

Input: nums = [-2, 1, -3, 4, -1, 2, 1, -5, 4]
Output: 6 ([4, -1, 2, 1])
```

**Solution O(n)**
```python
def max_subarray(nums):
    max_current = nums[0]
    max_global = nums[0]
    
    for i in range(1, len(nums)):
        max_current = max(nums[i], max_current + nums[i])
        if max_current > max_global:
            max_global = max_current
    
    return max_global

# Test
print(max_subarray([-2, 1, -3, 4, -1, 2, 1, -5, 4]))  # 6
```

---

## Part 3: Interview Questions (30 minutes)

### Q1: What is Dynamic Programming?
**Answer:** Optimization technique that stores solutions to subproblems to avoid redundant computation.

### Q2: Memoization vs Tabulation?
**Answer:**
- Memoization: Top-down, recursive, lazy computation
- Tabulation: Bottom-up, iterative, eager computation

### Q3: When to use DP?
**Answer:** When problem has optimal substructure and overlapping subproblems.

### Q4: How to identify DP problems?
**Answer:** Count ways, optimize something, "minimum/maximum" in problem.

### Q5: Space optimization in DP?
**Answer:** Only keep track of previous states, not entire table.

---

## Part 4: Daily Practice (30 minutes)

### Today's Problems
```
1. Fibonacci Number (Easy) ✅
2. Climbing Stairs (Easy) ✅
3. House Robber (Medium) ✅
4. Coin Change (Medium) ✅
5. Maximum Subarray (Medium) ✅
```

### Tomorrow's Preview
```
Day 20: 1D DP Advanced
- Longest increasing subsequence
- Word break
- Decode ways
```

---

## Summary

```
Today's Topics:
- Dynamic Programming basics
- Memoization vs Tabulation
- 5 problems solved

Key Takeaways:
- Use memoization for recursive solutions
- Use tabulation for iterative solutions
- Identify optimal substructure
```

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

### Problem 6: Minimum Cost Climbing Stairs
```
Minimum cost to reach top when you can jump 1 or 2 steps (pay to step).

Input: cost = [10, 15, 20]
Output: 15 (15 + 0)
```

**Solution O(n)**
```python
def min_cost_climbing_stairs(cost):
    n = len(cost)
    dp = [0] * (n + 1)
    for i in range(2, n + 1):
        dp[i] = min(dp[i-1] + cost[i-1], dp[i-2] + cost[i-2])
    return dp[n]

print(min_cost_climbing_stairs([10, 15, 20]))  # 15
```

### Problem 7: Unique Paths
```
Count paths from top-left to bottom-right (only down/right).

Input: m = 3, n = 7
Output: 28
```

**Solution O(m×n)**
```python
def unique_paths(m, n):
    dp = [[1] * n for _ in range(m)]
    for i in range(1, m):
        for j in range(1, n):
            dp[i][j] = dp[i-1][j] + dp[i][j-1]
    return dp[m-1][n-1]

print(unique_paths(3, 7))  # 28
```

### Problem 8: Decode Ways
```
Count ways to decode digits ('A'=1...'Z'=26).

Input: s = "226"
Output: 3 ("BZ","VF","BBF")
```

**Solution O(n)**
```python
def num_decodings(s):
    n = len(s)
    dp = [0] * (n + 1)
    dp[0] = 1
    dp[1] = 0 if s[0] == '0' else 1
    for i in range(2, n + 1):
        if s[i-1] != '0':
            dp[i] += dp[i-1]
        two = int(s[i-2:i])
        if 10 <= two <= 26:
            dp[i] += dp[i-2]
    return dp[n]

print(num_decodings("226"))  # 3
```

### Problem 9: House Robber II (circular)
```
Rob in a circle — first and last are adjacent.

Input: nums = [2, 3, 2]
Output: 3
```

**Solution O(n)**
```python
def rob_linear(nums):
    prev, curr = 0, 0
    for n in nums:
        prev, curr = curr, max(curr, prev + n)
    return curr

def rob_circle(nums):
    if len(nums) == 1:
        return nums[0]
    return max(rob_linear(nums[:-1]), rob_linear(nums[1:]))

print(rob_circle([2, 3, 2]))  # 3
```

### Problem 10: Longest Increasing Subsequence
```
Length of longest increasing subsequence.

Input: nums = [10, 9, 2, 5, 3, 7, 101, 18]
Output: 4 ([2,3,7,101])
```

**Solution O(n²) / O(n log n) with patience**
```python
def length_of_lis(nums):
    import bisect
    tails = []
    for x in nums:
        i = bisect.bisect_left(tails, x)
        if i == len(tails):
            tails.append(x)
        else:
            tails[i] = x
    return len(tails)

print(length_of_lis([10, 9, 2, 5, 3, 7, 101, 18]))  # 4
```

---

## Part 3: Common Mistakes to Avoid

```python
# ❌ Mistake 1: Recursion without memoization → 2^n time (fib)
# Always cache results

# ❌ Mistake 2: Index off-by-one
# dp[i] meaning "first i items" vs "item i" — be consistent

# ❌ Mistake 3: House Robber — dp[1] = max(nums[0], nums[1]) not nums[1]
# You may skip house 0

# ❌ Mistake 4: Coin change — inf sentinel, return -1 if unreachable

# ❌ Mistake 5: Forgetting base cases/empty input
# rob([]) → 0, climb_stairs(0/1/2) special cases

# ❌ Mistake 6: Decode ways — handling leading zeros ("06" invalid)
```

---

## Part 4: Interview Questions (30 minutes)

### Q1: What is Dynamic Programming?
**Answer:** Optimization technique storing subproblem solutions to avoid recomputation; converts exponential brute force to polynomial.

### Q2: Memoization vs Tabulation?
**Answer:**
- Memoization: Top-down, recursive, lazy (compute only needed).
- Tabulation: Bottom-up, iterative, eager (fill from base).

### Q3: When to use DP?
**Answer:** Problem has optimal substructure + overlapping subproblems. Cues: count ways, min/max, choices.

### Q4: How to identify DP problems?
**Answer:** "Count ways", "minimum/maximum", "number of ways", constraint-based orderings.

### Q5: Space optimization in DP?
**Answer:** Only keep previous states — use rolling variables (prev/curr) instead of full table when recurrence only needs last few.

### Q6: Why bare recursion is bad for these problems?
**Answer:** Exponential recomputation (fib(40) ≈ 1B calls). Memoization or iteration fixes it.

### Q7: Time/space complexity of tabulation vs memoization?
**Answer:** Both O(states × transition) time typically. Memoization space = recursion stack + cache; tabulation = table (often optimizable to O(1)-O(n)).

### Q8: How do you decide between greedy and DP for coin change?
**Answer:** Greedy works for canonical coin systems (US coins) but fails generally (e.g., coins [1,3,4], amount 6: greedy 4+1+1=3, optimal 3+3=2). Use DP when not proved canonical.

### Q9: What is Kadane's algorithm?
**Answer:** Maximum subarray: keep running local max = max(nums[i], local+nums[i]) and track global max. O(n) time, O(1) space.

### Q10: Difference between subsequence and subarray?
**Answer:** Subarray is contiguous; subsequence can skip elements (preserving order). LIS uses subsequence.

---

## Part 5: 20+ Practice Problems

```
Easy:
1. Fibonacci number (LC 509)
2. Climbing stairs (LC 70)
3. Min cost climbing stairs (LC 746)
4. House robber (LC 198)

Medium:
5. Coin change (LC 322)
6. Maximum subarray (LC 53)
7. Unique paths (LC 62)
8. Decode ways (LC 91)
9. House robber II (LC 213)
10. Longest increasing subsequence (LC 300)
11. Word break (LC 139)
12. Partition equal subset sum (LC 416)

Hard:
13. Coin change II (LC 518)
14. Max product subarray (LC 152)
15. Regular expression matching (LC 10)
16. Burst balloons (LC 312)
17. Stone game (LC 877)
18. Min jump game (LC 45)
```

---

## Summary

```
Today's Topics:
- Dynamic Programming basics
- Memoization vs Tabulation
- 10 problems solved
- Common mistakes + templates

Key Takeaways:
- Use memoization for recursive solutions
- Use tabulation for iterative solutions
- Identify optimal substructure + overlapping subproblems
- Optimize space with rolling variables
- Watch out for base cases and off-by-one
```

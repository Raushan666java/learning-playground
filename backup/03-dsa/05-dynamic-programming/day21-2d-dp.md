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

### Problem 6: Longest Palindromic Subsequence
```
Length of longest palindromic subsequence.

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

print(longest_palindrome_subseq("bbbab"))  # 4
```

### Problem 7: Distinct Subsequences
```
Count distinct ways s contains t as a subsequence.

Input: s = "rabbbit", t = "rabbit"
Output: 3
```

**Solution O(m×n)**
```python
def num_distinct(s, t):
    m, n = len(s), len(t)
    dp = [[0] * (n + 1) for _ in range(m + 1)]
    for i in range(m + 1):
        dp[i][0] = 1
    for i in range(1, m + 1):
        for j in range(1, n + 1):
            dp[i][j] = dp[i-1][j]
            if s[i-1] == t[j-1]:
                dp[i][j] += dp[i-1][j-1]
    return dp[m][n]

print(num_distinct("rabbbit", "rabbit"))  # 3
```

### Problem 8: Uncrossed Lines (LCS variation)
```
Max number of connecting lines between two arrays.

Input: nums1 = [1,4,2], nums2 = [1,2,4]
Output: 2
```

**Solution O(m×n)**
```python
def max_uncrossed_lines(nums1, nums2):
    m, n = len(nums1), len(nums2)
    dp = [[0] * (n + 1) for _ in range(m + 1)]
    for i in range(1, m + 1):
        for j in range(1, n + 1):
            if nums1[i-1] == nums2[j-1]:
                dp[i][j] = dp[i-1][j-1] + 1
            else:
                dp[i][j] = max(dp[i-1][j], dp[i][j-1])
    return dp[m][n]
```

### Problem 9: Maximum Length of Repeated Subarray
```
Longest common contiguous subarray.

Input: nums1 = [1,2,3,2,1], nums2 = [3,2,1,4,7]
Output: 3 ([3,2,1])
```

**Solution O(m×n)**
```python
def find_length(nums1, nums2):
    m, n = len(nums1), len(nums2)
    dp = [[0] * (n + 1) for _ in range(m + 1)]
    best = 0
    for i in range(1, m + 1):
        for j in range(1, n + 1):
            if nums1[i-1] == nums2[j-1]:
                dp[i][j] = dp[i-1][j-1] + 1
                best = max(best, dp[i][j])
    return best
```

### Problem 10: Knapsack (0/1)
```
Max value with weight capacity.

Input: weights=[1,3,4,5], values=[1,4,5,7], capacity=7
Output: 9 (items 1+2)
```

**Solution O(n×capacity)**
```python
def knapsack(weights, values, capacity):
    n = len(weights)
    dp = [0] * (capacity + 1)
    for i in range(n):
        for w in range(capacity, weights[i] - 1, -1):  # downward = 0/1
            dp[w] = max(dp[w], dp[w - weights[i]] + values[i])
    return dp[capacity]

print(knapsack([1,3,4,5],[1,4,5,7],7))  # 9
```

---

## Part 3: Common Mistakes to Avoid

```python
# ❌ Mistake 1: LCS base row/col are ZERO implicitly
# Use (m+1)x(n+1) so indices i-1/j-1 map correctly

# ❌ Mistake 2: Edit distance base cases
# dp[i][0]=i (delete all), dp[0][j]=j (insert all)

# ❌ Mistake 3: Palindromic subseq — fill by LENGTH, not row-major
# inner loop must build from shorter substrings so dp[i+1][j-1] is computed

# ❌ Mistake 4: Knapsack capacity loop DOWNWARD for 0/1
# Upward reuses items (becomes unbounded)

# ❌ Mistake 5: Grid base row/col — first row/col only one path
# Initialize before the main loop

# ❌ Mistake 6: Coin change II coins outer = combinations; amount outer = permutations
```

---

## Part 4: Interview Questions (30 minutes)

### Q1: How to solve LCS?
**Answer:** 2D DP: dp[i][j] = length of LCS of prefixes. Match → diagonal+1; else max of left/up.

### Q2: Edit Distance operations?
**Answer:** Insert, Delete, Replace (all cost 1). dp[i][j] = min ops converting word1[0:i] to word2[0:j].

### Q3: Unique Paths approach?
**Answer:** dp[i][j] = dp[i-1][j] + dp[i][j-1] (paths from above + paths from left).

### Q4: Minimum Path Sum?
**Answer:** dp[i][j] = min(dp[i-1][j], dp[i][j-1]) + grid[i][j], with base row/col initialized.

### Q5: Coin Change II pattern?
**Answer:** Unbounded knapsack — iterate coins outer, amounts inner ascending.

### Q6: Difference between subsequence and subarray/substring in these problems?
**Answer:** Subsequence can skip (LCS, distinct subseq). Subarray/substring is contiguous (max repeated subarray). DP and recurrence differ.

### Q7: Space optimize a 2D DP to 1D?
**Answer:** If dp[i][j] depends only on previous row, keep just two rows (rolling). E.g., LCS/edit distance → two 1D arrays.

### Q8: How to reconstruct the actual LCS (not just length)?
**Answer:** Backtrack through dp table: if chars match move diagonal and take char, else move to larger of up/left.

### Q9: Time/space complexity of these 2D DPs?
**Answer:** O(m×n) time. Space O(m×n), reducible to O(min(m,n)) with rolling rows.

### Q10: When is 2D DP overkill?
**Answer:** If the recurrence only depends on immediately previous row, you can compress; always consider whether you need full table or just prior rows.

---

## Part 5: 20+ Practice Problems

```
Medium:
1. Longest common subsequence (LC 1143)
2. Longest common substring (LC 718)
3. Edit distance (LC 72)
4. Unique paths (LC 62)
5. Minimum path sum (LC 64)
6. Coin change II (LC 518)
7. Longest palindromic subsequence (LC 516)
8. Longest palindromic substring (LC 5)
9. Distinct subsequences (LC 115)
10. Uncrossed lines (LC 1035)

Hard:
11. Regular expression matching (LC 10)
12. Wildcard matching (LC 44)
13. Burst balloons (LC 312)
14. Edit distance variations / wildcard
15. Shortest common supersequence (LC 1092)
16. Minimum window subsequence (LC 727)
17. Palindrome partitioning II (LC 132)
18. Count palindromic subsequences (LC 730)
```

---

## Summary

```
Today's Topics:
- 2D DP problems
- Grid-based DP, LCS, edit distance
- String subsequence problems
- 10 problems solved

Key Takeaways:
- LCS: compare characters, build 2D table
- Edit Distance: Insert/Delete/Replace, base row/col
- Unique Paths: sum of paths from above and left
- Fill palindromic subseq by substring length
- 0/1 knapsack: iterate capacity downward
```

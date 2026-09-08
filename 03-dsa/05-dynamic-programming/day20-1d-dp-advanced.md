# Day 20 — 1D DP Advanced

---

## Learning Objectives
- Master advanced 1D DP problems
- Learn pattern recognition
- Practice with 5 problems

---

## Part 1: Advanced Patterns (1 hour)

### 1D DP Patterns
```
1. Fibonacci-like: dp[i] = dp[i-1] + dp[i-2]
2. Decision making: dp[i] = max/min(dp[i-1], dp[i-2] + value)
3. Counting: dp[i] = sum(dp[i-x] for x in choices)
4. String matching: dp[i] based on previous characters
```

---

## Part 2: Problem Solving (3 hours)

### Problem 1: Longest Increasing Subsequence
```
Find length of longest strictly increasing subsequence.

Input: nums = [10, 9, 2, 5, 3, 7, 101, 18]
Output: 4 ([2, 3, 7, 101])
```

**Solution O(n²)**
```python
def length_of_lis(nums):
    dp = [1] * len(nums)
    
    for i in range(1, len(nums)):
        for j in range(i):
            if nums[j] < nums[i]:
                dp[i] = max(dp[i], dp[j] + 1)
    
    return max(dp)

# Test
print(length_of_lis([10, 9, 2, 5, 3, 7, 101, 18]))  # 4
```

### Problem 2: Word Break
```
Check if string can be segmented into dictionary words.

Input: s = "leetcode", wordDict = ["leet", "code"]
Output: true
```

**Solution O(n² × m)**
```python
def word_break(s, wordDict):
    word_set = set(wordDict)
    dp = [False] * (len(s) + 1)
    dp[0] = True
    
    for i in range(1, len(s) + 1):
        for j in range(i):
            if dp[j] and s[j:i] in word_set:
                dp[i] = True
                break
    
    return dp[len(s)]

# Test
print(word_break("leetcode", ["leet", "code"]))  # True
print(word_break("catsandog", ["cats", "dog", "sand", "and", "cat"]))  # False
```

### Problem 3: Decode Ways
```
Count ways to decode string of digits to letters.

Input: s = "226"
Output: 3 (BZ, BF, BB)
```

**Solution O(n)**
```python
def num_decodings(s):
    if not s or s[0] == '0':
        return 0
    
    n = len(s)
    dp = [0] * (n + 1)
    dp[0] = 1
    dp[1] = 1
    
    for i in range(2, n + 1):
        if s[i-1] != '0':
            dp[i] += dp[i-1]
        
        if 10 <= int(s[i-2:i]) <= 26:
            dp[i] += dp[i-2]
    
    return dp[n]

# Test
print(num_decodings("226"))  # 3
print(num_decodings("06"))   # 0
```

### Problem 4: Maximum Product Subarray
```
Find contiguous subarray with largest product.

Input: nums = [2, 3, -2, 4]
Output: 6
```

**Solution O(n)**
```python
def max_product(nums):
    max_product = nums[0]
    min_product = nums[0]
    result = nums[0]
    
    for i in range(1, len(nums)):
        if nums[i] < 0:
            max_product, min_product = min_product, max_product
        
        max_product = max(nums[i], max_product * nums[i])
        min_product = min(nums[i], min_product * nums[i])
        
        result = max(result, max_product)
    
    return result

# Test
print(max_product([2, 3, -2, 4]))  # 6
print(max_product([-2, 0, -1]))    # 0
```

### Problem 5: Partition Equal Subset Sum
```
Check if array can be partitioned into two equal sum subsets.

Input: nums = [1, 5, 11, 5]
Output: true ([1, 5, 5] and [11])
```

**Solution O(n × sum)**
```python
def can_partition(nums):
    total = sum(nums)
    
    if total % 2 != 0:
        return False
    
    target = total // 2
    dp = [False] * (target + 1)
    dp[0] = True
    
    for num in nums:
        for i in range(target, num - 1, -1):
            dp[i] = dp[i] or dp[i - num]
    
    return dp[target]

# Test
print(can_partition([1, 5, 11, 5]))  # True
print(can_partition([1, 2, 3, 5]))   # False
```

### Problem 6: Coin Change II (number of combinations)
```
Count number of combinations to make amount.

Input: amount = 5, coins = [1, 2, 5]
Output: 4
```

**Solution O(amount × coins)**
```python
def change(amount, coins):
    dp = [0] * (amount + 1)
    dp[0] = 1
    for coin in coins:          # outer loop = coins (counts combinations)
        for i in range(coin, amount + 1):
            dp[i] += dp[i - coin]
    return dp[amount]

print(change(5, [1, 2, 5]))  # 4
```

### Problem 7: Longest Increasing Subsequence (binary search, O(n log n))
```
Patience sorting approach.

Input: nums = [10, 9, 2, 5, 3, 7, 101, 18]
Output: 4
```

**Solution O(n log n)**
```python
import bisect
def length_of_lis_n_log_n(nums):
    tails = []
    for x in nums:
        i = bisect.bisect_left(tails, x)
        if i == len(tails):
            tails.append(x)
        else:
            tails[i] = x
    return len(tails)
```

### Problem 8: Integer Break
```
Break n into positive integers whose product is maximized.

Input: n = 10
Output: 36 (3+3+4)
```

**Solution O(n²)**
```python
def integer_break(n):
    dp = [0] * (n + 1)
    dp[1] = 1
    for i in range(2, n + 1):
        for j in range(1, i):
            dp[i] = max(dp[i], j * max(i - j, dp[i - j]))
    return dp[n]

print(integer_break(10))  # 36
```

### Problem 9: Perfect Squares
```
Fewest perfect squares summing to n.

Input: n = 12
Output: 3 (4+4+4)
```

**Solution O(n√n)**
```python
import math
def num_squares(n):
    dp = [float('inf')] * (n + 1)
    dp[0] = 0
    for i in range(1, n + 1):
        j = 1
        while j * j <= i:
            dp[i] = min(dp[i], dp[i - j*j] + 1)
            j += 1
    return dp[n]

print(num_squares(12))  # 3
```

### Problem 10: Best Time to Buy and Sell Stock II
```
Max profit with unlimited transactions.

Input: prices = [7, 1, 5, 3, 6, 4]
Output: 7
```

**Solution O(n) — greedy/DP**
```python
def max_profit(prices):
    profit = 0
    for i in range(1, len(prices)):
        if prices[i] > prices[i - 1]:
            profit += prices[i] - prices[i - 1]
    return profit

print(max_profit([7, 1, 5, 3, 6, 4]))  # 7
```

---

## Part 3: Common Mistakes to Avoid

```python
# ❌ Mistake 1: Coin Change II — loop coins OUTER
# coins outer => combinations; coins inner => permutations (wrong count)

# ❌ Mistake 2: Partition equal subset — iterate target DOWNWARD
# Upward causes reuse of same coin (unbounded instead of 0/1)

# ❌ Mistake 3: Max product — must swap min/max on negative
# Otherwise you lose the min (which becomes max when times negative)

# ❌ Mistake 4: Decode ways — leading zero handling
# s[i]=='0' means only 2-digit codes, and s[0]=='0' => 0 ways

# ❌ Mistake 5: LIS O(n²) returns max(dp) not dp[-1]
# Longest subseq can end anywhere

# ❌ Mistake 6: Word break — s[j:i] slicing in loop is O(n); fine but use word_set
```

---

## Part 4: Interview Questions (30 minutes)

### Q1: How to solve LIS?
**Answer:** O(n²): dp[i] = max(dp[j]+1) for j<i where nums[j]<nums[i]. O(n log n) via patience sorting with binary search on tails.

### Q2: Word Break approach?
**Answer:** dp[i] = True if s[0:i] can be segmented; for each i, check every prefix split with word_set lookup.

### Q3: Decode Ways pattern?
**Answer:** Climbing-stairs-like: dp[i] from dp[i-1] (1 digit) + dp[i-2] (2 digits 10-26).

### Q4: Maximum product vs maximum sum?
**Answer:** Sum only needs max; product needs both max and min because negative × negative = positive.

### Q5: Partition Equal Subset Sum?
**Answer:** 0/1 Knapsack variant: subset sum to total/2. Iterate target downward to avoid reuse.

### Q6: Difference between coin change (minimum) and coin change II (count)?
**Answer:** Min → exact min coins, inf for unreachable. Count → number of combinations, dp[0]=1, +=.

### Q7: How to prove a coin system is canonical (greedy works)?
**Answer:** Not generally. Use DP unless proven (US coins happen to be canonical; [1,3,4] is not).

### Q8: What's the time complexity of 0/1 knapsack subset sum?
**Answer:** O(n × sum). Space can be optimized to O(sum).

### Q9: When would you prefer O(n log n) LIS over O(n²)?
**Answer:** When n is large (10^5). The O(n log n) doesn't reconstruct the actual sequence, just length.

### Q10: How do you track the actual elements in LIS (not just length)?
**Answer:** Parent pointers / store predecessor index in dp; reconstruct by backtracking (for O(n²) version).

---

## Part 5: 20+ Practice Problems

```
Medium:
1. Longest increasing subsequence (LC 300)
2. Word break (LC 139)
3. Decode ways (LC 91)
4. Maximum product subarray (LC 152)
5. Partition equal subset sum (LC 416)
6. Coin change II (LC 518)
7. Integer break (LC 343)
8. Perfect squares (LC 279)
9. Best time to buy and sell stock II (LC 122)
10. House robber (LC 198)

Advanced Medium/Hard:
11. Target sum (LC 494)
12. Ones and zeroes (LC 474)
13. Palindromic substrings (LC 647)
14. Max sum of k-disjoint subarrays
15. Jump game II (LC 45)
16. Ugly number II (LC 264)
17. Min cost to cut a stick (LC 1547)
18. Predict the winner (LC 486)
```

---

## Summary

```
Today's Topics:
- Advanced 1D DP patterns
- LIS (O(n²) + O(n log n))
- Word break, decode ways
- Subset-sum knapsack
- 10 problems solved

Key Takeaways:
- LIS: dp[i] = max(dp[j] + 1) for j < i
- Word Break: dp[i] = True if segmented
- Track both max and min for product
- Coin combo: coins outer loop
- 0/1 knapsack: iterate target downward
```

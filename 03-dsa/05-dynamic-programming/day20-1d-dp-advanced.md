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

---

## Part 3: Interview Questions (30 minutes)

### Q1: How to solve LIS?
**Answer:** DP with O(n²): dp[i] = max(dp[j] + 1) for all j < i where nums[j] < nums[i].

### Q2: Word Break approach?
**Answer:** DP where dp[i] = True if s[0:i] can be segmented.

### Q3: Decode Ways pattern?
**Answer:** Similar to climbing stairs, consider 1-digit and 2-digit decoding.

### Q4: Maximum product vs maximum sum?
**Answer:** Track both max and min because negative × negative = positive.

### Q5: Partition Equal Subset Sum?
**Answer:** Check if any subset sums to total/2 (0/1 Knapsack variant).

---

## Part 4: Daily Practice (30 minutes)

### Today's Problems
```
1. Longest Increasing Subsequence (Medium) ✅
2. Word Break (Medium) ✅
3. Decode Ways (Medium) ✅
4. Maximum Product Subarray (Medium) ✅
5. Partition Equal Subset Sum (Medium) ✅
```

### Tomorrow's Preview
```
Day 21: 2D DP Problems
- Longest Common Subsequence
- Edit Distance
- Unique Paths
```

---

## Summary

```
Today's Topics:
- Advanced 1D DP problems
- Pattern recognition
- 5 problems solved

Key Takeaways:
- LIS: dp[i] = max(dp[j] + 1) for j < i
- Word Break: dp[i] = True if segmented
- Track both max and min for product
```

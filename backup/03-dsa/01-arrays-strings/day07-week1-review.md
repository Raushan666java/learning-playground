# Day 7 — Week 1 Review + Mock Problems

---

## Learning Objectives
- Review all Week 1 topics
- Solve 5 mixed problems
- Practice under interview pressure

---

## Part 1: Week 1 Review (1 hour)

### Topics Covered
```
Day 1: Arrays basics + Python functions
Day 2: Two pointer technique
Day 3: Sliding window
Day 4: Prefix sum + Kadane's algorithm
Day 5: Strings basics
Day 6: Anagram + Palindrome problems
```

### Key Patterns
```
1. Two Pointer
   - Sorted array pair problems
   - Palindrome check
   - Container with most water

2. Sliding Window
   - Maximum sum subarray
   - Longest substring without repeating
   - Minimum window substring

3. Prefix Sum
   - Range sum queries
   - Subarray sum equals k

4. Hash Map
   - Anagram check
   - Two sum
   - Character counting
```

### Time Complexity Summary
```
Operation           Time
─────────────────────────
Array access        O(1)
Array search        O(n)
Two pointer         O(n)
Sliding window      O(n)
Prefix sum          O(n) preprocessing, O(1) query
String reverse      O(n)
Anagram check       O(n)
Palindrome check    O(n)
```

---

## Part 2: Mock Problems (3 hours)

### Problem 1: Two Sum (Easy)
```
Given array and target, return indices of two numbers that add to target.

Input: nums = [2, 7, 11, 15], target = 9
Output: [0, 1]
```

**Solution O(n)**
```python
def two_sum(nums, target):
    seen = {}
    
    for i, num in enumerate(nums):
        complement = target - num
        
        if complement in seen:
            return [seen[complement], i]
        
        seen[num] = i
    
    return []

# Test
print(two_sum([2, 7, 11, 15], 9))  # [0, 1]
```

### Problem 2: Maximum Subarray (Medium)
```
Find contiguous subarray with largest sum.

Input: nums = [-2, 1, -3, 4, -1, 2, 1, -5, 4]
Output: 6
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

### Problem 3: Valid Palindrome (Easy)
```
Check if string is palindrome (alphanumeric only).

Input: s = "A man, a plan, a canal: Panama"
Output: true
```

**Solution O(n)**
```python
def is_palindrome(s):
    left = 0
    right = len(s) - 1
    
    while left < right:
        while left < right and not s[left].isalnum():
            left += 1
        while left < right and not s[right].isalnum():
            right -= 1
        
        if s[left].lower() != s[right].lower():
            return False
        
        left += 1
        right -= 1
    
    return True

# Test
print(is_palindrome("A man, a plan, a canal: Panama"))  # True
```

### Problem 4: Group Anagrams (Medium)
```
Group strings that are anagrams.

Input: strs = ["eat","tea","tan","ate","nat","bat"]
Output: [["bat"],["nat","tan"],["ate","eat","tea"]]
```

**Solution O(n * k log k)**
```python
from collections import defaultdict

def group_anagrams(strs):
    anagram_map = defaultdict(list)
    
    for s in strs:
        sorted_s = ''.join(sorted(s))
        anagram_map[sorted_s].append(s)
    
    return list(anagram_map.values())

# Test
print(group_anagrams(["eat","tea","tan","ate","nat","bat"]))
```

### Problem 5: Container With Most Water (Medium)
```
Find two lines that together with x-axis form a container
that holds the most water.

Input: height = [1, 8, 6, 2, 5, 4, 8, 3, 7]
Output: 49
```

**Solution O(n)**
```python
def max_area(height):
    left = 0
    right = len(height) - 1
    max_water = 0
    
    while left < right:
        width = right - left
        min_height = min(height[left], height[right])
        water = width * min_height
        max_water = max(max_water, water)
        
        if height[left] < height[right]:
            left += 1
        else:
            right -= 1
    
    return max_water

# Test
print(max_area([1, 8, 6, 2, 5, 4, 8, 3, 7]))  # 49
```

---

## Part 3: Mock Interview (1 hour)

### Interview Format
```
1. Problem statement (2 min)
2. Clarifying questions (3 min)
3. Brute force solution (5 min)
4. Optimal solution (10 min)
5. Code implementation (15 min)
6. Testing (5 min)
7. Complexity analysis (5 min)
```

### Mock Question 1
```
Given an array of integers, return the length of the longest
strictly increasing subsequence.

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

### Mock Question 2
```
Given a string, find the first non-repeating character.

Input: s = "leetcode"
Output: "l"
```

**Solution O(n)**
```python
from collections import Counter

def first_unique_char(s):
    count = Counter(s)
    
    for i, char in enumerate(s):
        if count[char] == 1:
            return i
    
    return -1

# Test
print(first_unique_char("leetcode"))  # 0
print(first_unique_char("aabb"))      # -1
```

### Mock Question 3
```
Given a sorted array, remove duplicates in-place, return new length.

Input: nums = [0,0,1,1,1,2,2,3,3,4]
Output: 5 (first 5 = [0,1,2,3,4])
```

**Solution O(n)**
```python
def remove_duplicates(nums):
    if not nums:
        return 0
    write = 1
    for read in range(1, len(nums)):
        if nums[read] != nums[read - 1]:
            nums[write] = nums[read]
            write += 1
    return write

print(remove_duplicates([0,0,1,1,1,2,2,3,3,4]))  # 5
```

### Mock Question 4
```
Product of array except self (no division).

Input: nums = [1, 2, 3, 4]
Output: [24, 12, 8, 6]
```

**Solution O(n)**
```python
def product_except_self(nums):
    n = len(nums)
    result = [1] * n
    left = 1
    for i in range(n):
        result[i] = left
        left *= nums[i]
    right = 1
    for i in range(n - 1, -1, -1):
        result[i] *= right
        right *= nums[i]
    return result

print(product_except_self([1, 2, 3, 4]))  # [24, 12, 8, 6]
```

---

## Part 4: Self-Assessment Quiz (30 minutes)

Answer before checking the solutions.

```
Q1: What is the time complexity of the sliding-window technique and why?
    → O(n). Each element enters the window once (as right expands) and
      leaves once (as left shrinks), so each is processed at most twice.

Q2: Given all-negative array [-3,-1,-2], what does naive Kadane's (init 0)
    return? How do you fix it?
    → Returns 0 incorrectly. Initialize max_current and max_global with
      nums[0] instead of 0.

Q3: When can you NOT use sliding window with a sum target?
    → When the array contains negative numbers; the window sum is no
      longer monotonically increasing, breaking the shrink-logic.

Q4: How to convert an "exactly k" subarray problem to "at most k"?
    → Use the identity: exactly(k) = at_most(k) - at_most(k-1).

Q5: Why use {0: 1} seed in the "subarray sum equals k" hash map?
    → It accounts for subarrays that start at index 0 (prefix sum 0).

Q6: Difference between substring and subsequence palindrome?
    → Substring is contiguous (expand around center, O(n²));
      subsequence can skip characters (DP, O(n²)).

Q7: What makes a string rearrangeable into a palindrome?
    → At most one character has an odd frequency.

Q8: Why is string concatenation in a loop O(n²)?
    → Strings are immutable; each += creates a new O(len) string.
      Use "".join(...) for O(n).
```

---

## Part 5: Week 1 Summary (30 minutes)

### Problems Solved
```
Day 1: 5 problems (Arrays, Python)
Day 2: 5 problems (Two Pointer)
Day 3: 10 problems (Sliding Window)
Day 4: 10 problems (Prefix Sum, Kadane's)
Day 5: 10 problems (Strings)
Day 6: 10 problems (Anagram, Palindrome)
Day 7: 8 problems (Review + Mock)

Total: 58 problems
```

### Key Takeaways
```
1. Master the patterns, not just individual problems
2. Time complexity analysis is crucial
3. Practice under interview pressure
4. Always ask clarifying questions
5. Start with brute force, then optimize
```

### Pattern → Problem Map
```
Two Pointer        → sorted pair sum, palindrome, container
Sliding Window     → max sum, longest substring, min window
Prefix Sum         → range query, subarray sum == k
Kadane's           → max subarray, max product
Hash Map           → two sum, anagram, char counting
Expand-around-center → palindromic substring count
```

### Next Week Preview
```
Week 2: Linked Lists + Stacks + Queues
- Singly linked list
- Doubly linked list
- Cycle detection
- Reverse linked list
- Stack operations
- Queue operations
```

---

## Next Step

**Start Week 2: Linked Lists**

Want me to create the detailed daily lessons?

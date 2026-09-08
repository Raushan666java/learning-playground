# Day 2 — Two Pointer Technique

---

## Learning Objectives
- Master Two Pointer technique
- Learn when to apply it
- Practice with 5 problems

---

## Part 1: Two Pointer Concept (1 hour)

### What is Two Pointer?
```
Use two pointers to traverse array/string

Left pointer →
[1, 2, 3, 4, 5, 6, 7]
                 ← Right pointer

Meet in middle or traverse from both ends
```

### When to Use?
```
- Sorted array/string
- Pair problems
- Palindrome problems
- Remove duplicates
```

### Template
```python
def two_pointer(arr, target):
    left = 0
    right = len(arr) - 1
    
    while left < right:
        current = arr[left] + arr[right]
        
        if current == target:
            return [left, right]
        elif current < target:
            left += 1
        else:
            right -= 1
    
    return [-1, -1]
```

---

## Part 2: Problem Solving (3 hours)

### Problem 1: Two Sum II (Sorted Array)
```
Given sorted array, find two numbers that add to target.

Input: numbers = [2, 7, 11, 15], target = 9
Output: [1, 2] (1-indexed)
```

**Solution O(n)**
```python
def two_sum_ii(numbers, target):
    left = 0
    right = len(numbers) - 1
    
    while left < right:
        current_sum = numbers[left] + numbers[right]
        
        if current_sum == target:
            return [left + 1, right + 1]
        elif current_sum < target:
            left += 1
        else:
            right -= 1
    
    return [-1, -1]

# Test
print(two_sum_ii([2, 7, 11, 15], 9))  # [1, 2]
```

### Problem 2: Valid Palindrome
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
print(is_palindrome("race a car"))  # False
```

### Problem 3: Remove Duplicates from Sorted Array
```
Remove duplicates in-place, return new length.

Input: nums = [1, 1, 2]
Output: 2, nums = [1, 2, _]
```

**Solution O(n)**
```python
def remove_duplicates(nums):
    if not nums:
        return 0
    
    write_index = 1
    
    for read_index in range(1, len(nums)):
        if nums[read_index] != nums[read_index - 1]:
            nums[write_index] = nums[read_index]
            write_index += 1
    
    return write_index

# Test
nums = [1, 1, 2]
length = remove_duplicates(nums)
print(length)  # 2
print(nums[:length])  # [1, 2]
```

### Problem 4: Container With Most Water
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

### Problem 5: Trapping Rain Water
```
Calculate water trapped between bars.

Input: height = [0, 1, 0, 2, 1, 0, 1, 3, 2, 1, 2, 1]
Output: 6
```

**Solution O(n)**
```python
def trap(height):
    if not height:
        return 0
    
    left = 0
    right = len(height) - 1
    left_max = height[left]
    right_max = height[right]
    water = 0
    
    while left < right:
        if left_max < right_max:
            left += 1
            left_max = max(left_max, height[left])
            water += left_max - height[left]
        else:
            right -= 1
            right_max = max(right_max, height[right])
            water += right_max - height[right]
    
    return water

# Test
print(trap([0, 1, 0, 2, 1, 0, 1, 3, 2, 1, 2, 1]))  # 6
```

---

## Part 3: Interview Questions (30 minutes)

### Q1: When to use two pointer?
**Answer:** Sorted array, pair problems, palindrome.

### Q2: Why does two pointer work on sorted array?
**Answer:** Because we can eliminate half the search space by comparing sum with target.

### Q3: What is the time complexity?
**Answer:** O(n) - Each pointer moves at most n times.

### Q4: Can two pointer work on unsorted array?
**Answer:** No, array must be sorted for most two pointer problems.

### Q5: What is the difference between two pointer and binary search?
**Answer:** Two pointer uses two pointers moving towards each other, binary search divides search space in half.

---

## Part 4: Daily Practice (30 minutes)

### Today's Problems
```
1. Two Sum II (Medium) ✅
2. Valid Palindrome (Easy) ✅
3. Remove Duplicates (Easy) ✅
4. Container With Most Water (Medium) ✅
5. Trapping Rain Water (Hard) ✅
```

### Tomorrow's Preview
```
Day 3: Sliding Window
- Maximum sum subarray
- Longest substring without repeating
- Minimum window substring
- Sliding window maximum
```

---

## Summary

```
Today's Topics:
- Two pointer technique
- When to apply it
- 5 problems solved

Key Takeaways:
- Use two pointers for sorted array pair problems
- Move pointers based on comparison
- O(n) time complexity
```

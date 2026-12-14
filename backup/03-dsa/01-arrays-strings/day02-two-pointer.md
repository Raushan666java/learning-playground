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

**Signs you should use two pointer:**
- Array/string is sorted
- Problem involves pairs
- Need to find elements from both ends
- Searching for specific sum/difference
- Removing duplicates in-place

### Q2: Why does two pointer work on sorted array?
**Answer:** Because we can eliminate half the search space by comparing sum with target.

**Key insight:**
```
If sum < target and array sorted ascending:
- Increase left pointer (sum increases)
- Right pointer products are too small

If sum > target:
- Decrease right pointer (sum decreases)
- Left pointer products are too large
```

### Q3: What is the time complexity?
**Answer:** O(n) - Each pointer moves at most n times.

**Space complexity:** O(1) - No extra space needed.

### Q4: Can two pointer work on unsorted array?
**Answer:** No, array must be sorted for most two pointer problems. If unsorted, sort first (O(n log n)) or use hash map (O(n) time, O(n) space).

### Q5: What is the difference between two pointer and binary search?
**Answer:** Two pointer uses two pointers moving towards each other, binary search divides search space in half.

```
Two Pointer:        Binary Search:
[1, 2, 3, 4, 5]     [1, 2, 3, 4, 5]
 ↑        ↑          ↑     ↑
left       right     low   high
```

### Q6: How do you handle duplicates with two pointer?
**Answer:** Skip duplicates by advancing pointer while character/value is the same.

```python
# Skip duplicates
while left < right and nums[left] == nums[left + 1]:
    left += 1
while left < right and nums[right] == nums[right - 1]:
    right -= 1
```

### Q7: What is the three-pointer technique?
**Answer:** Similar to two pointer, but with three pointers (e.g., Dutch National Flag problem for 0s, 1s, 2s).

```python
def sort_colors(nums):
    low, mid, high = 0, 0, len(nums) - 1
    while mid <= high:
        if nums[mid] == 0:
            nums[low], nums[mid] = nums[mid], nums[low]
            low += 1
            mid += 1
        elif nums[mid] == 1:
            mid += 1
        else:  # nums[mid] == 2
            nums[mid], nums[high] = nums[high], nums[mid]
            high -= 1
    return nums
```

### Q8: How to check if a linked list has a cycle using two pointers?
**Answer:** Use Floyd's algorithm - fast pointer moves 2 steps, slow moves 1 step. If they meet, there's a cycle.

### Q9: What is the difference between fast-slow pointer and head-tail pointer?
**Answer:**
- Head-tail: Both start at ends, move towards each other (used for pair problems)
- Fast-slow: Both start at beginning, one moves faster (used for cycle detection, middle element)

### Q10: When does two pointer NOT work?
**Answer:**
- When array needs to be reordered in complex ways
- When you need to consider all combinations (O(n²) needed)
- When elements have dependencies on global state

---

## Part 4: Additional Practice Problems

### Problem 6: Three Sum
```python
def three_sum(nums):
    """
    Find all unique triplets that sum to zero.
    """
    nums.sort()
    result = []
    
    for i in range(len(nums) - 2):
        # Skip duplicates
        if i > 0 and nums[i] == nums[i - 1]:
            continue
        
        left, right = i + 1, len(nums) - 1
        target = -nums[i]
        
        while left < right:
            current = nums[left] + nums[right]
            if current == target:
                result.append([nums[i], nums[left], nums[right]])
                left += 1
                right -= 1
                # Skip duplicates
                while left < right and nums[left] == nums[left - 1]:
                    left += 1
                while left < right and nums[right] == nums[right + 1]:
                    right -= 1
            elif current < target:
                left += 1
            else:
                right -= 1
    
    return result

print(three_sum([-1, 0, 1, 2, -1, -4]))
# Output: [[-1, -1, 2], [-1, 0, 1]]
```

### Problem 7: Merge Sorted Array (In-place)
```python
def merge_sorted(nums1, m, nums2, n):
    """
    Merge nums2 into nums1 in-place.
    """
    p1, p2, write = m - 1, n - 1, m + n - 1
    
    while p2 >= 0:
        if p1 >= 0 and nums1[p1] > nums2[p2]:
            nums1[write] = nums1[p1]
            p1 -= 1
        else:
            nums1[write] = nums2[p2]
            p2 -= 1
        write -= 1
    
    return nums1

print(merge_sorted([1, 2, 3, 0, 0, 0], 3, [2, 5, 6], 3))
# Output: [1, 2, 2, 3, 5, 6]
```

### Problem 8: Find Pair with Given Difference
```python
def find_pair_difference(nums, target):
    """
    Find pair with difference equal to target.
    """
    nums.sort()  # Sort first
    left, right = 0, 1
    
    while right < len(nums):
        diff = nums[right] - nums[left]
        
        if diff == target:
            return [nums[left], nums[right]]
        elif diff < target:
            right += 1
        else:
            left += 1
    
    return None

print(find_pair_difference([5, 20, 3, 2, 50, 80], 78))
# Output: [2, 80]
```

### Problem 9: Valid Anagram
```python
def is_anagram(s, t):
    """
    Check if two strings are anagrams (using counters).
    """
    from collections import Counter
    return Counter(s) == Counter(t)

print(is_anagram("anagram", "nagaram"))  # True
print(is_anagram("rat", "car"))          # False
```

### Problem 10: Move Zeroes with Two Pointer
```python
def move_zeroes(nums):
    """
    Move all zeros to end while maintaining order.
    """
    left = 0
    for right in range(len(nums)):
        if nums[right] != 0:
            nums[left], nums[right] = nums[right], nums[left]
            left += 1
    return nums

print(move_zeroes([0, 1, 0, 3, 12]))
# Output: [1, 3, 12, 0, 0]
```

---

## Part 5: Pattern Summary

```
Problem Type                    Two Pointer Approach
────────────────────────────────────────────────────────
Pair sum in sorted array       Left + right pointers
Palindrome check               Left + right pointers
Remove duplicates              Fast + slow pointers
Container water                Left + right pointers
Trapping rain water            Left + right max
Three sum                      i + left + right
Cycle detection                Fast + slow pointers
Middle of linked list          Fast + slow pointers
```

---

## Summary

```
Today's Topics:
- Two pointer technique
- When to apply it
- 10 problems solved (5 core + 5 additional)

Key Takeaways:
- Use two pointers for sorted array pair problems
- Move pointers based on comparison
- O(n) time complexity
- Fast-slow vs head-tail pointers
- Handle duplicates by skipping

Pattern Recognition:
- Sorted array + pair → Two pointer
- String + palindrome → Two pointer
- In-place modification → Fast-slow pointer
```

---

## Tomorrow's Preview

```
Day 3: Sliding Window
- Maximum sum subarray
- Longest substring without repeating
- Minimum window substring
- Sliding window maximum

Pattern Recognition:
- Contiguous subarray/string → Sliding window
- "Longest/shortest/containing" → Sliding window
- O(n) vs O(n²) optimization
```

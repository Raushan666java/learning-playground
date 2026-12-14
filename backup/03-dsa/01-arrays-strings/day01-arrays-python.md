# Day 1 — Arrays Basics + Python Functions

---

## Learning Objectives
- Master Array fundamentals
- Learn Python list operations
- Understand time complexity
- Practice with 5 problems

---

## Part 1: Arrays (2 hours)

### What is an Array?
```
Array: Contiguous memory allocation

Index:   0    1    2    3    4
Value: [10,  20,  30,  40,  50]

Access: O(1) - Direct access by index
Search: O(n) - Linear search
Insert: O(n) - May need to shift elements
Delete: O(n) - May need to shift elements
```

### Array Operations
```python
# Create array
arr = [10, 20, 30, 40, 50]

# Access
print(arr[0])      # 10 (first element)
print(arr[-1])     # 50 (last element)
print(arr[2])      # 30 (third element)

# Insert
arr.append(60)     # Add to end: [10, 20, 30, 40, 50, 60]
arr.insert(2, 25)  # Insert at index 2: [10, 20, 25, 30, 40, 50, 60]

# Delete
arr.remove(30)     # Remove by value: [10, 20, 25, 40, 50, 60]
arr.pop()          # Remove last: [10, 20, 25, 40, 50]
arr.pop(0)         # Remove at index: [20, 25, 40, 50]

# Search
print(30 in arr)   # True
print(arr.index(30))  # Index of 30

# Sort
arr.sort()              # Ascending
arr.sort(reverse=True)  # Descending

# Length
print(len(arr))  # 4
```

### Time Complexity
```
Operation           Time
─────────────────────────
Access              O(1)
Search              O(n)
Insert (end)        O(1)
Insert (middle)     O(n)
Delete              O(n)
```

---

## Part 2: Python Functions (1 hour)

### Function Basics
```python
# Function definition
def greet(name):
    print(f"Hello, {name}!")

# Function call
greet("Raushan")  # Hello, Raushan!
```

### Parameters and Return
```python
# Function with parameters and return
def add(a, b):
    return a + b

result = add(3, 5)
print(result)  # 8
```

### Default Parameters
```python
def greet(name, message="Hello"):
    print(f"{message}, {name}!")

greet("Raushan")           # Hello, Raushan!
greet("Raushan", "Hi")     # Hi, Raushan!
```

### *args and **kwargs
```python
# *args - variable positional arguments
def add_all(*args):
    return sum(args)

print(add_all(1, 2, 3))  # 6

# **kwargs - variable keyword arguments
def show_info(**kwargs):
    for key, value in kwargs.items():
        print(f"{key}: {value}")

show_info(name="Raushan", age=25)
# name: Raushan
# age: 25
```

### Lambda Functions
```python
# Regular function
def square(x):
    return x ** 2

# Lambda equivalent
square = lambda x: x ** 2

print(square(5))  # 25
```

### Higher-Order Functions
```python
# Map - apply function to each element
numbers = [1, 2, 3, 4, 5]
squared = list(map(lambda x: x**2, numbers))
print(squared)  # [1, 4, 9, 16, 25]

# Filter - filter elements
even = list(filter(lambda x: x % 2 == 0, numbers))
print(even)  # [2, 4]
```

---

## Part 3: Problem Solving (2 hours)

### Problem 1: Two Sum
```
Given an array of integers and a target,
return indices of two numbers that add up to target.

Example:
Input: nums = [2, 7, 11, 15], target = 9
Output: [0, 1] (because nums[0] + nums[1] = 2 + 7 = 9)
```

**Solution 1: Brute Force O(n²)**
```python
def two_sum(nums, target):
    for i in range(len(nums)):
        for j in range(i + 1, len(nums)):
            if nums[i] + nums[j] == target:
                return [i, j]
    return []
```

**Solution 2: Hash Map O(n)**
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

### Problem 2: Best Time to Buy/Sell Stock
```
Given an array where prices[i] is the price of stock on day i,
find the maximum profit from one buy and one sell.

Example:
Input: prices = [7, 1, 5, 3, 6, 4]
Output: 5 (buy at 1, sell at 6)
```

**Solution O(n)**
```python
def max_profit(prices):
    min_price = float('inf')
    max_profit = 0
    
    for price in prices:
        min_price = min(min_price, price)
        profit = price - min_price
        max_profit = max(max_profit, profit)
    
    return max_profit

# Test
print(max_profit([7, 1, 5, 3, 6, 4]))  # 5
```

### Problem 3: Contains Duplicate
```
Given an array, return true if any element appears twice.

Example:
Input: nums = [1, 2, 3, 1]
Output: true
```

**Solution 1: Using Set O(n)**
```python
def contains_duplicate(nums):
    return len(nums) != len(set(nums))

# Test
print(contains_duplicate([1, 2, 3, 1]))  # True
print(contains_duplicate([1, 2, 3, 4]))  # False
```

**Solution 2: Using Hash Map O(n)**
```python
def contains_duplicate(nums):
    seen = set()
    
    for num in nums:
        if num in seen:
            return True
        seen.add(num)
    
    return False
```

### Problem 4: Maximum Subarray
```
Find the contiguous subarray with the largest sum.

Example:
Input: nums = [-2, 1, -3, 4, -1, 2, 1, -5, 4]
Output: 6 (subarray [4, -1, 2, 1])
```

**Solution: Kadane's Algorithm O(n)**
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

### Problem 5: Move Zeroes
```
Move all zeroes to the end while maintaining order.

Example:
Input: nums = [0, 1, 0, 3, 12]
Output: [1, 3, 12, 0, 0]
```

**Solution O(n)**
```python
def move_zeroes(nums):
    write_index = 0
    
    for read_index in range(len(nums)):
        if nums[read_index] != 0:
            nums[write_index] = nums[read_index]
            write_index += 1
    
    for i in range(write_index, len(nums)):
        nums[i] = 0
    
    return nums

# Test
print(move_zeroes([0, 1, 0, 3, 12]))  # [1, 3, 12, 0, 0]
```

---

## Part 4: Interview Questions (30 minutes)

### Q1: What is the time complexity of array access?
**Answer:** O(1) - Direct access by index.
**Interview tip:** Arrays use contiguous memory, so index calculation is direct.

### Q2: What is the time complexity of searching in unsorted array?
**Answer:** O(n) - Need to check each element.
**Follow-up:** How to search faster? Sort first (O(n log n)) then binary search (O(log n)).

### Q3: What is the difference between array and list?
**Answer:** Array is fixed size, list is dynamic. In Python, list is the default.
**Interview tip:** In C/Java, arrays are fixed. In Python, lists are dynamic arrays.

### Q4: How to find duplicate in array?
**Answer:** Use set or hash map to track seen elements.
**Follow-up:** What if memory is limited? Sort first then check adjacent elements.

### Q5: What is Kadane's algorithm?
**Answer:** Algorithm to find maximum subarray sum in O(n).
**Key insight:** At each position, decide whether to extend current subarray or start new.

### Q6: How to reverse an array in place?
**Answer:** Use two pointers from start and end, swap until they meet.

```python
def reverse_array(arr):
    left, right = 0, len(arr) - 1
    while left < right:
        arr[left], arr[right] = arr[right], arr[left]
        left += 1
        right -= 1
    return arr
```

### Q7: How to find the second largest element?
**Answer:** Track both largest and second largest in one pass.

```python
def second_largest(arr):
    if len(arr) < 2:
        return None
    
    first = second = float('-inf')
    for num in arr:
        if num > first:
            second = first
            first = num
        elif num > second and num != first:
            second = num
    
    return second if second != float('-inf') else None
```

### Q8: How to rotate array by k positions?
**Answer:** Reverse three times - entire array, first k elements, remaining elements.

```python
def rotate(arr, k):
    n = len(arr)
    k = k % n
    arr.reverse()
    arr[:k] = reversed(arr[:k])
    arr[k:] = merged reversed(arr[k:])
    return arr
```

### Q9: How to merge two sorted arrays?
**Answer:** Use two pointers, compare and merge.

```python
def merge_sorted(a, b):
    result = []
    i = j = 0
    while i < len(a) and j < len(b):
        if a[i] < b[j]:
            result.append(a[i])
            i += 1
        else:
            result.append(b[j])
            j += 1
    result.extend(a[i:])
    result.extend(b[j:])
    return result
```

### Q10: What is the difference between array and linked list?
**Answer:**
- Array: Contiguous memory, O(1) access, O(n) insert/delete
- Linked List: Non-contiguous, O(n) access, O(1) insert/delete

**Interview tip:** Use arrays when you need fast access, linked lists when you need frequent insertions/deletions.

---

## Part 5: Daily Practice (30 minutes)

### Today's Problems (5 Core + 5 Additional)
```
Core Problems (MUST DO):
1. Two Sum (Easy) ✅
2. Best Time to Buy/Sell Stock (Easy) ✅
3. Contains Duplicate (Easy) ✅
4. Maximum Subarray (Medium) ✅
5. Move Zeroes (Easy) ✅

Additional Problems (Practice):
6. Merge Sorted Array (Easy)
7. Rotate Array (Medium)
8. Find Minimum in Rotated Sorted Array (Medium)
9. Product of Array Except Self (Medium)
10. Maximum Product Subarray (Medium)
```

### Additional Problem Solutions

#### Problem 6: Merge Sorted Array
```python
def merge(nums1, m, nums2, n):
    """
    Merge nums2 into nums1 in-place.
    nums1 has length m+n, with first m elements.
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

# Test
print(merge([1, 2, 3, 0, 0, 0], 3, [2, 5, 6], 3))
# Output: [1, 2, 2, 3, 5, 6]
```

#### Problem 7: Rotate Array
```python
def rotate(nums, k):
    """
    Rotate array to the right by k steps.
    """
    n = len(nums)
    k = k % n
    
    # Reverse entire array
    nums.reverse()
    # Reverse first k elements
    nums[:k] = reversed(nums[:k])
    # Reverse remaining elements
    nums[k:] = reversed(nums[k:])
    
    return nums

# Test
print(rotate([1, 2, 3, 4, 5, 6, 7], 3))
# Output: [5, 6, 7, 1, 2, 3, 4]
```

#### Problem 8: Find Minimum in Rotated Sorted Array
```python
def find_min(nums):
    """
    Find minimum element in rotated sorted array.
    """
    left, right = 0, len(nums) - 1
    
    while left < right:
        mid = (left + right) // 2
        
        if nums[mid] > nums[right]:
            left = mid + 1
        else:
            right = mid
    
    return nums[left]

# Test
print(find_min([4, 5, 6, 7, 0, 1, 2]))
# Output: 0
```

#### Problem 9: Product of Array Except Self
```python
def product_except_self(nums):
    """
    Return array where each element is product of all other elements.
    Do not use division.
    """
    n = len(nums)
    result = [1] * n
    
    # Left pass
    left_product = 1
    for i in range(n):
        result[i] = left_product
        left_product *= nums[i]
    
    # Right pass
    right_product = 1
    for i in range(n - 1, -1, -1):
        result[i] *= right_product
        right_product *= nums[i]
    
    return result

# Test
print(product_except_self([1, 2, 3, 4]))
# Output: [24, 12, 8, 6]
```

#### Problem 10: Maximum Product Subarray
```python
def max_product(nums):
    """
    Find contiguous subarray with maximum product.
    """
    if not nums:
        return 0
    
    max_product = nums[0]
    min_product = nums[0]
    result = nums[0]
    
    for i in range(1, len(nums)):
        # Store max_product before update
        temp_max = max_product
        
        # Update max and min products
        max_product = max(nums[i], temp_max * nums[i], min_product * nums[i])
        min_product = min(nums[i], temp_max * nums[i], min_product * nums[i])
        
        # Update result
        result = max(result, max_product)
    
    return result

# Test
print(max_product([2, 3, -2, 4]))
# Output: 6

print(max_product([-2, 0, -1]))
# Output: 0
```

### Complexity Analysis for All Problems
```
Problem                     Time        Space
──────────────────────────────────────────────────
Two Sum                     O(n)        O(n)
Buy/Sell Stock              O(n)        O(1)
Contains Duplicate          O(n)        O(n)
Maximum Subarray            O(n)        O(1)
Move Zeroes                 O(n)        O(1)
Merge Sorted Array          O(n+m)      O(1)
Rotate Array                O(n)        O(1)
Find Min Rotated            O(log n)    O(1)
Product Except Self         O(n)        O(1)
Max Product Subarray        O(n)        O(1)
```

---

## Summary

```
Today's Topics:
- Array basics, operations, time complexity
- Python functions, parameters, return
- Lambda, map, filter
- 10 problems solved (5 core + 5 additional)

Key Takeaways:
- Array access is O(1)
- Use hash map for O(n) search
- Kadane's algorithm for max subarray
- Two pointer technique for in-place operations
- Python functions are first-class citizens

Time Complexity Cheat Sheet:
- Access: O(1)
- Search (unsorted): O(n)
- Search (sorted): O(log n)
- Insert (end): O(1)
- Insert (middle): O(n)
- Delete: O(n)
```

---

## Tomorrow's Preview

```
Day 2: Two Pointer Technique
- Pair with sum in sorted array
- Check palindrome string
- Remove duplicates from sorted array
- Container with most water
- Trapping rain water (Hard)

Pattern Recognition:
- Two pointers move towards each other
- Used when array is sorted or needs pairing
- Reduces O(n²) to O(n)
```

---

## Weekly Progress Tracker

```
Day 1: Arrays Basics ✅ (Current)
Day 2: Two Pointer
Day 3: Sliding Window
Day 4: Prefix Sum + Kadane's
Day 5: Strings Basics
Day 6: Anagram & Palindrome
Day 7: Week 1 Review + Mock Test
```

---

## Resources for Further Learning

1. **LeetCode Problems:**
   - Two Sum (#1)
   - Best Time to Buy/Sell Stock (#121)
   - Contains Duplicate (#217)
   - Maximum Subarray (#53)
   - Move Zeroes (#283)

2. **Additional Practice:**
   - Merge Sorted Array (#88)
   - Rotate Array (#189)
   - Product of Array Except Self (#238)
   - Maximum Product Subarray (#152)

3. **Visualization:**
   - https://visualgo.net/en/array
   - https://www.cs.usfca.edu/~galles/visualization/

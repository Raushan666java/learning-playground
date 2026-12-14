# Arrays & Strings — DSA Fundamentals

---

## Learning Objectives
- Master Array operations and techniques
- Learn String manipulation
- Understand Two Pointer technique
- Learn Sliding Window pattern
- Practice with real interview problems

---

## 1. Arrays

### What is an Array?
```
Array: Contiguous memory allocation

Index:   0    1    2    3    4
Value: [10,  20,  30,  40,  50]

Access: O(1)
Search: O(n)
Insert: O(n)
Delete: O(n)
```

### Basic Operations
```python
# Create array
arr = [10, 20, 30, 40, 50]

# Access
print(arr[0])      # 10
print(arr[-1])     # 50

# Insert
arr.append(60)     # Add to end
arr.insert(2, 25)  # Insert at index 2

# Delete
arr.remove(30)     # Remove by value
arr.pop()          # Remove last
arr.pop(0)         # Remove at index

# Search
print(30 in arr)   # True
print(arr.index(30))  # Index of 30

# Sort
arr.sort()
arr.sort(reverse=True)
```

---

## 2. Two Pointer Technique

### What is Two Pointer?
```
Use two pointers to traverse array/string

Left pointer →
[1, 2, 3, 4, 5, 6, 7]
                 ← Right pointer
```

### Example 1: Pair with Sum
```python
def two_sum(arr, target):
    left = 0
    right = len(arr) - 1
    
    while left < right:
        current_sum = arr[left] + arr[right]
        
        if current_sum == target:
            return [left, right]
        elif current_sum < target:
            left += 1
        else:
            right -= 1
    
    return [-1, -1]

# Usage
arr = [1, 2, 3, 4, 5, 6, 7]
print(two_sum(arr, 9))  # [2, 6] (3 + 6 = 9)
```

### Example 2: Check Palindrome
```python
def is_palindrome(s):
    left = 0
    right = len(s) - 1
    
    while left < right:
        if s[left] != s[right]:
            return False
        left += 1
        right -= 1
    
    return True

print(is_palindrome("racecar"))  # True
print(is_palindrome("hello"))    # False
```

### Example 3: Remove Duplicates
```python
def remove_duplicates(arr):
    if not arr:
        return 0
    
    write_index = 1
    
    for read_index in range(1, len(arr)):
        if arr[read_index] != arr[read_index - 1]:
            arr[write_index] = arr[read_index]
            write_index += 1
    
    return write_index

arr = [1, 1, 2, 2, 3, 3, 4]
length = remove_duplicates(arr)
print(arr[:length])  # [1, 2, 3, 4]
```

---

## 3. Sliding Window

### What is Sliding Window?
```
Window of fixed size moves across array

[1, 2, 3, 4, 5, 6, 7]
 ^-----^              Window size = 3
    ^-----^
       ^-----^
```

### Example 1: Maximum Sum Subarray
```python
def max_sum_subarray(arr, k):
    if len(arr) < k:
        return -1
    
    # Calculate sum of first window
    window_sum = sum(arr[:k])
    max_sum = window_sum
    
    # Slide the window
    for i in range(k, len(arr)):
        window_sum = window_sum - arr[i - k] + arr[i]
        max_sum = max(max_sum, window_sum)
    
    return max_sum

arr = [1, 4, 2, 10, 23, 3, 1, 0, 20]
print(max_sum_subarray(arr, 4))  # 39 (10 + 23 + 3 + 1)
```

### Example 2: Longest Substring Without Repeating
```python
def longest_unique_substring(s):
    char_set = set()
    left = 0
    max_length = 0
    
    for right in range(len(s)):
        while s[right] in char_set:
            char_set.remove(s[left])
            left += 1
        
        char_set.add(s[right])
        max_length = max(max_length, right - left + 1)
    
    return max_length

print(longest_unique_substring("abcabcbb"))  # 3 ("abc")
print(longest_unique_substring("bbbbb"))     # 1 ("b")
```

---

## 4. Strings

### String Operations
```python
# Create
s = "Hello World"

# Access
print(s[0])      # H
print(s[-1])     # d

# Slice
print(s[0:5])    # Hello
print(s[6:])     # World

# Methods
print(s.upper())        # HELLO WORLD
print(s.lower())        # hello world
print(s.replace("World", "Python"))  # Hello Python
print(s.split())        # ['Hello', 'World']
print(s.find("World"))  # 6
print(s.count("l"))     # 3
```

### String as Array
```python
# Strings are immutable
s = "Hello"
# s[0] = "h"  # ❌ TypeError

# Convert to list for modification
s_list = list(s)
s_list[0] = "h"
s = "".join(s_list)
print(s)  # hello
```

---

## 5. Common Array Patterns

### Pattern 1: Rotate Array
```python
def rotate_array(arr, k):
    n = len(arr)
    k = k % n
    
    arr[:] = arr[-k:] + arr[:-k]
    return arr

print(rotate_array([1, 2, 3, 4, 5], 2))  # [4, 5, 1, 2, 3]
```

### Pattern 2: Merge Sorted Arrays
```python
def merge_sorted(arr1, arr2):
    result = []
    i = j = 0
    
    while i < len(arr1) and j < len(arr2):
        if arr1[i] < arr2[j]:
            result.append(arr1[i])
            i += 1
        else:
            result.append(arr2[j])
            j += 1
    
    result.extend(arr1[i:])
    result.extend(arr2[j:])
    
    return result

print(merge_sorted([1, 3, 5], [2, 4, 6]))  # [1, 2, 3, 4, 5, 6]
```

### Pattern 3: Find Missing Number
```python
def find_missing(arr):
    n = len(arr) + 1
    expected_sum = n * (n + 1) // 2
    actual_sum = sum(arr)
    return expected_sum - actual_sum

print(find_missing([1, 2, 4, 5, 6]))  # 3
```

### Pattern 4: Maximum Subarray (Kadane's Algorithm)
```python
def max_subarray(arr):
    max_current = arr[0]
    max_global = arr[0]
    
    for i in range(1, len(arr)):
        max_current = max(arr[i], max_current + arr[i])
        if max_current > max_global:
            max_global = max_current
    
    return max_global

print(max_subarray([-2, 1, -3, 4, -1, 2, 1, -5, 4]))  # 6
```

---

## 6. Interview Problems

### Problem 1: Two Sum
```python
def two_sum(arr, target):
    seen = {}
    
    for i, num in enumerate(arr):
        complement = target - num
        
        if complement in seen:
            return [seen[complement], i]
        
        seen[num] = i
    
    return [-1, -1]

print(two_sum([2, 7, 11, 15], 9))  # [0, 1]
```

### Problem 2: Best Time to Buy/Sell Stock
```python
def max_profit(prices):
    min_price = float('inf')
    max_profit = 0
    
    for price in prices:
        min_price = min(min_price, price)
        profit = price - min_price
        max_profit = max(max_profit, profit)
    
    return max_profit

print(max_profit([7, 1, 5, 3, 6, 4]))  # 5
```

### Problem 3: Contains Duplicate
```python
def contains_duplicate(arr):
    return len(arr) != len(set(arr))

print(contains_duplicate([1, 2, 3, 1]))  # True
print(contains_duplicate([1, 2, 3, 4]))  # False
```

---

## 7. Time Complexity

| Operation | Array | 
|-----------|-------|
| Access | O(1) |
| Search | O(n) |
| Insert (end) | O(1) |
| Insert (middle) | O(n) |
| Delete | O(n) |

---

## 8. Interview Questions

### Q1: What is the difference between array and list?
**Answer:** Array is fixed size, list is dynamic. In Python, list is the default.

### Q2: How to find duplicate in array?
**Answer:** Use set or hash map to track seen elements.

### Q3: What is Kadane's algorithm?
**Answer:** Algorithm to find maximum subarray sum in O(n).

### Q4: How to rotate array by k positions?
**Answer:** Reverse technique or slicing.

### Q5: What is two pointer technique?
**Answer:** Using two pointers to traverse from both ends.

---

## 9. Summary

| Pattern | When to Use |
|---------|-------------|
| Two Pointer | Sorted array, pair problems |
| Sliding Window | Subarray/substring problems |
| Hash Map | Lookup, duplicates |
| Kadane's | Maximum subarray |

---

## Next: Linked Lists
We'll cover singly linked lists, doubly linked lists, and common problems.

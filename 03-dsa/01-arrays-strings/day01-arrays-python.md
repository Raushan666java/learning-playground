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

### Q2: What is the time complexity of searching in unsorted array?
**Answer:** O(n) - Need to check each element.

### Q3: What is the difference between array and list?
**Answer:** Array is fixed size, list is dynamic. In Python, list is the default.

### Q4: How to find duplicate in array?
**Answer:** Use set or hash map to track seen elements.

### Q5: What is Kadane's algorithm?
**Answer:** Algorithm to find maximum subarray sum in O(n).

---

## Part 5: Daily Practice (30 minutes)

### Today's Problems
```
1. Two Sum (Easy) ✅
2. Best Time to Buy/Sell Stock (Easy) ✅
3. Contains Duplicate (Easy) ✅
4. Maximum Subarray (Medium) ✅
5. Move Zeroes (Easy) ✅
```

### Tomorrow's Preview
```
Day 2: Two Pointer Technique
- Pair with sum
- Check palindrome
- Remove duplicates
- Container with most water
```

---

## Summary

```
Today's Topics:
- Array basics, operations, time complexity
- Python functions, parameters, return
- Lambda, map, filter
- 5 problems solved

Key Takeaways:
- Array access is O(1)
- Use hash map for O(n) search
- Kadane's algorithm for max subarray
- Python functions are first-class citizens
```

# Python Lists

---

## Learning Objectives
- Understand what lists are
- Master list operations and methods
- Learn list comprehensions
- Practice with real examples

---

## 1. What is a List?

A list is an ordered, mutable collection of items.

```python
# Creating lists
numbers = [1, 2, 3, 4, 5]
names = ["Raushan", "John", "Sarah"]
mixed = [1, "hello", 3.14, True]
empty = []

print(numbers)    # [1, 2, 3, 4, 5]
print(type(numbers))  # <class 'list'>
```

---

## 2. List Indexing

```python
names = ["Raushan", "John", "Sarah", "Mike"]

# Indexing (0-based)
print(names[0])    # Raushan
print(names[1])    # John
print(names[-1])   # Mike (last)
print(names[-2])   # Sarah (second to last)

# Slicing
print(names[0:2])  # ['Raushan', 'John']
print(names[1:])   # ['John', 'Sarah', 'Mike']
print(names[:2])   # ['Raushan', 'John']
print(names[::2])  # ['Raushan', 'Sarah'] (every 2nd)
print(names[::-1]) # ['Mike', 'Sarah', 'John', 'Raushan'] (reversed)
```

---

## 3. List is Mutable

```python
numbers = [1, 2, 3, 4, 5]

# Change element
numbers[0] = 10
print(numbers)  # [10, 2, 3, 4, 5]

# Change slice
numbers[1:3] = [20, 30]
print(numbers)  # [10, 20, 30, 4, 5]
```

---

## 4. List Operations

### Concatenation
```python
list1 = [1, 2, 3]
list2 = [4, 5, 6]

# Using +
combined = list1 + list2
print(combined)  # [1, 2, 3, 4, 5, 6]

# Using extend
list1.extend(list2)
print(list1)  # [1, 2, 3, 4, 5, 6]
```

### Repetition
```python
# Repeat list
zeros = [0] * 5
print(zeros)  # [0, 0, 0, 0, 0]
```

### Membership
```python
numbers = [1, 2, 3, 4, 5]

print(3 in numbers)    # True
print(6 in numbers)    # False
print(6 not in numbers)  # True
```

---

## 5. List Methods

### Add Elements
```python
numbers = [1, 2, 3]

# append() - Add to end
numbers.append(4)
print(numbers)  # [1, 2, 3, 4]

# insert() - Add at index
numbers.insert(1, 10)
print(numbers)  # [1, 10, 2, 3, 4]

# extend() - Add multiple
numbers.extend([5, 6, 7])
print(numbers)  # [1, 10, 2, 3, 4, 5, 6, 7]
```

### Remove Elements
```python
numbers = [1, 2, 3, 4, 5]

# remove() - Remove first occurrence
numbers.remove(3)
print(numbers)  # [1, 2, 4, 5]

# pop() - Remove and return
last = numbers.pop()
print(last)     # 5
print(numbers)  # [1, 2, 4]

first = numbers.pop(0)
print(first)    # 1
print(numbers)  # [2, 4]

# del - Remove by index
del numbers[0]
print(numbers)  # [4]

# clear() - Remove all
numbers.clear()
print(numbers)  # []
```

### Sort Elements
```python
numbers = [3, 1, 4, 1, 5, 9, 2, 6]

# sort() - Sort in place
numbers.sort()
print(numbers)  # [1, 1, 2, 3, 4, 5, 6, 9]

numbers.sort(reverse=True)
print(numbers)  # [9, 6, 5, 4, 3, 2, 1, 1]

# sorted() - Return new sorted list
original = [3, 1, 4, 1, 5]
new_sorted = sorted(original)
print(new_sorted)  # [1, 1, 3, 4, 5]
print(original)    # [3, 1, 4, 1, 5] (unchanged)

# reverse() - Reverse in place
numbers = [1, 2, 3]
numbers.reverse()
print(numbers)  # [3, 2, 1]
```

### Other Methods
```python
numbers = [1, 2, 3, 2, 4, 2]

# count() - Count occurrences
print(numbers.count(2))  # 3

# index() - Find index
print(numbers.index(3))  # 2

# copy() - Create copy
copy = numbers.copy()
print(copy)  # [1, 2, 3, 2, 4, 2]
```

---

## 6. List Comprehensions

### Basic Syntax
```python
# [expression for item in iterable]

# Create list of squares
squares = [x**2 for x in range(10)]
print(squares)  # [0, 1, 4, 9, 16, 25, 36, 49, 64, 81]

# Filter (add condition)
even_squares = [x**2 for x in range(10) if x % 2 == 0]
print(even_squares)  # [0, 4, 16, 36, 64]
```

### Real Examples
```python
# Convert to uppercase
names = ["raushan", "john", "sarah"]
upper_names = [name.upper() for name in names]
print(upper_names)  # ['RAUSHAN', 'JOHN', 'SARAH']

# Filter long words
words = ["hello", "world", "python", "hi", "code"]
long_words = [w for w in words if len(w) > 4]
print(long_words)  # ['hello', 'world', 'python']

# Flatten nested list
nested = [[1, 2], [3, 4], [5, 6]]
flat = [num for sublist in nested for num in sublist]
print(flat)  # [1, 2, 3, 4, 5, 6]

# Create tuples
pairs = [(x, y) for x in range(3) for y in range(3)]
print(pairs)  # [(0,0), (0,1), (0,2), (1,0), ...]
```

---

## 7. Nested Lists

```python
# 2D list (matrix)
matrix = [
    [1, 2, 3],
    [4, 5, 6],
    [7, 8, 9]
]

# Access elements
print(matrix[0][0])  # 1
print(matrix[1][2])  # 6

# Iterate
for row in matrix:
    for item in row:
        print(item, end=" ")
    print()

# Output:
# 1 2 3
# 4 5 6
# 7 8 9
```

---

## 8. Real-World Examples

### Example 1: Find Maximum
```python
def find_max(numbers):
    if not numbers:
        return None
    
    max_num = numbers[0]
    for num in numbers[1:]:
        if num > max_num:
            max_num = num
    return max_num

print(find_max([3, 1, 4, 1, 5, 9]))  # 9
```

### Example 2: Remove Duplicates
```python
def remove_duplicates(numbers):
    result = []
    for num in numbers:
        if num not in result:
            result.append(num)
    return result

print(remove_duplicates([1, 2, 2, 3, 3, 3]))  # [1, 2, 3]

# Using set (faster)
def remove_duplicates_set(numbers):
    return list(set(numbers))
```

### Example 3: Matrix Transpose
```python
def transpose(matrix):
    return [[row[i] for row in matrix] for i in range(len(matrix[0]))]

matrix = [
    [1, 2, 3],
    [4, 5, 6]
]
print(transpose(matrix))
# [[1, 4], [2, 5], [3, 6]]
```

### Example 4: Flatten List
```python
def flatten(lst):
    result = []
    for item in lst:
        if isinstance(item, list):
            result.extend(flatten(item))
        else:
            result.append(item)
    return result

nested = [1, [2, 3], [4, [5, 6]]]
print(flatten(nested))  # [1, 2, 3, 4, 5, 6]
```

---

## 9. Exercises

### Exercise 1: Sum of Even Numbers
```python
# Sum all even numbers in a list
numbers = [1, 2, 3, 4, 5, 6, 7, 8, 9, 10]

# Write your code here
```

### Exercise 2: Find Duplicates
```python
# Find all duplicate elements
numbers = [1, 2, 3, 2, 4, 3, 5]

# Write your code here
```

### Exercise 3: Rotate List
```python
# Rotate list by k positions
numbers = [1, 2, 3, 4, 5]
k = 2

# Write your code here
```

### Exercise 4: Matrix Multiplication
```python
# Multiply two matrices
A = [[1, 2], [3, 4]]
B = [[5, 6], [7, 8]]

# Write your code here
```

---

## 10. Interview Questions

### Q1: What is the difference between append() and extend()?
**Answer:**
- `append()` adds single element
- `extend()` adds multiple elements

```python
a = [1, 2]
a.append([3, 4])
print(a)  # [1, 2, [3, 4]]

b = [1, 2]
b.extend([3, 4])
print(b)  # [1, 2, 3, 4]
```

### Q2: What is the difference between sort() and sorted()?
**Answer:**
- `sort()` modifies list in place, returns None
- `sorted()` returns new sorted list, original unchanged

```python
a = [3, 1, 2]
a.sort()
print(a)  # [1, 2, 3]

b = [3, 1, 2]
c = sorted(b)
print(b)  # [3, 1, 2] (unchanged)
print(c)  # [1, 2, 3]
```

### Q3: How are lists different from tuples?
**Answer:**
- Lists are mutable, tuples are immutable
- Lists use [], tuples use ()
- Lists are slower, tuples are faster
- Tuples can be dictionary keys

**Interview tip:** Use tuples for fixed data, lists for dynamic collections.

### Q4: What is list comprehension?
**Answer:**
Concise way to create lists.

```python
# Traditional
squares = []
for x in range(10):
    squares.append(x**2)

# List comprehension
squares = [x**2 for x in range(10)]
```

**Interview tip:** List comprehension is more Pythonic and faster than for loops.

### Q5: How to flatten a nested list?
**Answer:**
```python
# Using list comprehension
nested = [[1, 2], [3, 4], [5, 6]]
flat = [num for sublist in nested for num in sublist]

# Using recursion (for deeply nested)
def flatten(lst):
    result = []
    for item in lst:
        if isinstance(item, list):
            result.extend(flatten(item))
        else:
            result.append(item)
    return result
```

### Q6: What is the difference between remove(), pop(), and del?
**Answer:**
- `remove()`: Removes first occurrence by value (raises ValueError if not found)
- `pop()`: Removes and returns by index (raises IndexError if out of range)
- `del`: Removes by index or slice (no return value)

```python
lst = [1, 2, 3, 4, 5]

lst.remove(3)   # Remove value 3
x = lst.pop()   # Remove and return last
del lst[0]      # Remove by index
```

### Q7: What is the time complexity of list operations?
**Answer:**
```
Operation              Complexity
──────────────────────────────────
Indexing               O(1)
Append                 O(1) amortized
Insert (middle)        O(n)
Remove                 O(n)
pop() (end)            O(1)
pop(i) (middle)        O(n)
Search (x in list)     O(n)
Membership (set)       O(1)
Sort                   O(n log n)
```

### Q8: When to use a list vs a set for membership checking?
**Answer:** Set for O(1) lookup (large data), list when order matters or duplicates allowed.

### Q9: What is the difference between = and copy() for lists?
**Answer:**
- `=` creates a reference (same object)
- `copy()` creates a shallow copy (new list, same elements)

```python
a = [1, 2, 3]
b = a          # Same object
b.append(4)
print(a)       # [1, 2, 3, 4] (a ALSO changed!)

c = a.copy()   # Separate object
c.append(5)
print(a)       # [1, 2, 3, 4] (a unchanged)
```

### Q10: What is the difference between shallow and deep copy?
**Answer:**
- `copy()` (shallow): New outer list, same inner objects
- `copy.deepcopy()` (deep): New list and new inner objects

```python
import copy

original = [[1, 2], [3, 4]]
shallow = original.copy()       # New outer, same inner
deep = copy.deepcopy(original)  # New outer AND inner

shallow[0][0] = 99
print(original)  # [[99, 2], [3, 4]] (affected!)

deep[0][0] = 99
print(original)  # [[1, 2], [3, 4]] (independent)
```

### Q11: What is a list slice and how does it work?
**Answer:** `list[start:stop:step]` creates a new list from elements.

```python
lst = [0, 1, 2, 3, 4, 5, 6, 7, 8, 9]
print(lst[2:5])    # [2, 3, 4]
print(lst[:3])     # [0, 1, 2]
print(lst[::2])    # [0, 2, 4, 6, 8]
print(lst[::-1])   # [9, 8, 7, 6, 5, 4, 3, 2, 1, 0]
```

### Q12: How to find all indices of a value?
**Answer:** Use list comprehension with enumerate().

```python
def find_all(lst, value):
    return [i for i, x in enumerate(lst) if x == value]

print(find_all([1, 2, 3, 2, 4, 2], 2))  # [1, 3, 5]
```

### Q13: What is the difference between extending with += and extend()?
**Answer:** Both are similar, but `+=` reassigns (works with any iterable), `extend()` modifies in place.

### Q14: How to rotate a list by k positions in Python?
**Answer:**
```python
def rotate(lst, k):
    k = k % len(lst)
    return lst[-k:] + lst[:-k]

print(rotate([1, 2, 3, 4, 5], 2))  # [4, 5, 1, 2, 3]
```

### Q15: What memory overhead does a list have?
**Answer:** Lists store references (8 bytes each on 64-bit) plus overallocation (~12.5%). A list of n elements uses ~8n + overhead bytes.

---

## 11. 50+ Practice Problems

### Easy (15 Problems)
```python
# 1. Find maximum
def find_max(lst):
    return max(lst) if lst else None

# 2. Find minimum
def find_min(lst):
    return min(lst) if lst else None

# 3. Sum of elements
def list_sum(lst):
    return sum(lst)

# 4. Average of elements
def list_average(lst):
    return sum(lst) / len(lst) if lst else 0

# 5. Count even numbers
def count_even(lst):
    return sum(1 for x in lst if x % 2 == 0)

# 6. Check if all positive
def all_positive(lst):
    return all(x > 0 for x in lst)

# 7. Check if any negative
def any_negative(lst):
    return any(x < 0 for x in lst)

# 8. Reverse list
def reverse_lst(lst):
    return lst[::-1]

# 9. Remove first element
def remove_first(lst):
    return lst[1:] if lst else []

# 10. Remove last element
def remove_last(lst):
    return lst[:-1] if lst else []

# 11. Check if list is sorted
def is_sorted(lst):
    return lst == sorted(lst)

# 12. Count occurrences
def count_occurrences(lst, val):
    return lst.count(val)

# 13. Find index of first even
def first_even_index(lst):
    for i, x in enumerate(lst):
        if x % 2 == 0:
            return i
    return -1

# 14. Convert to set (remove duplicates)
def unique_values(lst):
    return list(set(lst))

# 15. Extract even numbers
def get_even(lst):
    return [x for x in lst if x % 2 == 0]
```

### Medium (20 Problems)
```python
# 16. Find second largest
def second_largest(lst):
    unique = list(set(lst))
    if len(unique) < 2:
        return None
    unique.sort()
    return unique[-2]

# 17. Rotate list
def rotate_list(lst, k):
    k = k % len(lst)
    return lst[-k:] + lst[:-k]

# 18. Remove duplicates (preserving order)
def remove_dup_preserve(lst):
    seen = set()
    result = []
    for x in lst:
        if x not in seen:
            seen.add(x)
            result.append(x)
    return result

# 19. Find missing number
def find_missing(lst):
    n = len(lst) + 1
    return n * (n + 1) // 2 - sum(lst)

# 20. Compute product except self
def product_except_self(lst):
    n = len(lst)
    result = [1] * n
    left = 1
    for i in range(n):
        result[i] = left
        left *= lst[i]
    right = 1
    for i in range(n - 1, -1, -1):
        result[i] *= right
        right *= lst[i]
    return result

# 21. Find all pairs summing to target
def find_pairs(lst, target):
    seen = set()
    pairs = []
    for num in lst:
        complement = target - num
        if complement in seen:
            pairs.append((complement, num))
        seen.add(num)
    return pairs

# 22. Merge two sorted lists
def merge_sorted(a, b):
    return sorted(a + b)

# 23. Find intersection of two lists
def intersection(lst1, lst2):
    return list(set(lst1) & set(lst2))

# 24. Find union of two lists
def union(lst1, lst2):
    return list(set(lst1) | set(lst2))

# 25. Find difference of two lists
def difference(lst1, lst2):
    return list(set(lst1) - set(lst2))

# 26. Longest increasing subarray
def longest_increasing(nums):
    if not nums:
        return 0
    max_len = 1
    curr = 1
    for i in range(1, len(nums)):
        if nums[i] > nums[i - 1]:
            curr += 1
            max_len = max(max_len, curr)
        else:
            curr = 1
    return max_len

# 27. Count distinct elements
def distinct_count(lst):
    return len(set(lst))

# 28. Find most frequent element
def most_frequent(lst):
    return max(set(lst), key=lst.count)

# 29. Check if list palindrome
def is_palindrome_list(lst):
    return lst == lst[::-1]

# 30. Zip two lists
def zip_lists(a, b):
    return list(zip(a, b))

# 31. Swap first and last
def swap_ends(lst):
    if len(lst) >= 2:
        lst[0], lst[-1] = lst[-1], lst[0]
    return lst

# 32. Find sublist sum (sliding window)
def max_subarray_sum(nums, k):
    if k > len(nums):
        return None
    window_sum = sum(nums[:k])
    max_sum = window_sum
    for i in range(k, len(nums)):
        window_sum += nums[i] - nums[i - k]
        max_sum = max(max_sum, window_sum)
    return max_sum

# 33. Check if two lists have common element
def has_common(a, b):
    return bool(set(a) & set(b))

# 34. Find frequent elements (top k)
def top_k_frequent(lst, k):
    from collections import Counter
    return [x for x, _ in Counter(lst).most_common(k)]

# 35. Interleave two lists
def interleave(a, b):
    result = []
    for x, y in zip(a, b):
        result.extend([x, y])
    return result
```

### Hard (15 Problems)
```python
# 36. Find subarray with given sum
def subarray_sum(nums, target):
    seen = {0: -1}
    curr_sum = 0
    for i, num in enumerate(nums):
        curr_sum += num
        if curr_sum - target in seen:
            return [seen[curr_sum - target] + 1, i]
        seen[curr_sum] = i
    return []

# 37. Three sum to zero
def three_sum_zero(lst):
    lst.sort()
    result = []
    for i in range(len(lst) - 2):
        if i > 0 and lst[i] == lst[i - 1]:
            continue
        left, right = i + 1, len(lst) - 1
        while left < right:
            s = lst[i] + lst[left] + lst[right]
            if s == 0:
                result.append([lst[i], lst[left], lst[right]])
                left += 1
                right -= 1
            elif s < 0:
                left += 1
            else:
                right -= 1
    return result

# 38. Longest consecutive sequence
def longest_consecutive(lst):
    nums = set(lst)
    longest = 0
    for num in nums:
        if num - 1 not in nums:
            curr = num
            count = 1
            while curr + 1 in nums:
                curr += 1
                count += 1
            longest = max(longest, count)
    return longest

# 39. Trapping rain water
def trap_water(height):
    left, right = 0, len(height) - 1
    left_max = right_max = water = 0
    while left < right:
        if height[left] < height[right]:
            left_max = max(left_max, height[left])
            water += left_max - height[left]
            left += 1
        else:
            right_max = max(right_max, height[right])
            water += right_max - height[right]
            right -= 1
    return water

# 40. Find duplicated numbers (Floyd's)
def find_duplicate(nums):
    slow = nums[0]
    fast = nums[nums[0]]
    while slow != fast:
        slow = nums[slow]
        fast = nums[nums[fast]]
    slow = 0
    while slow != fast:
        slow = nums[slow]
        fast = nums[fast]
    return slow

# 41. Spiral matrix
def spiral_matrix(n):
    matrix = [[0] * n for _ in range(n)]
    num = 1
    top, bottom, left, right = 0, n - 1, 0, n - 1
    while top <= bottom and left <= right:
        for i in range(left, right + 1):
            matrix[top][i] = num
            num += 1
        top += 1
        for i in range(top, bottom + 1):
            matrix[i][right] = num
            num += 1
        right -= 1
        for i in range(right, left - 1, -1):
            matrix[bottom][i] = num
            num += 1
        bottom -= 1
        for i in range(bottom, top - 1, -1):
            matrix[i][left] = num
            num += 1
        left += 1
    return matrix

# 42. Rotate matrix 90 degrees
def rotate_matrix(matrix):
    n = len(matrix)
    for i in range(n):
        for j in range(i + 1, n):
            matrix[i][j], matrix[j][i] = matrix[j][i], matrix[i][j]
    for i in range(n):
        matrix[i].reverse()
    return matrix

# 43. Find median of merged sorted arrays
def find_median_sorted(a, b):
    merged = sorted(a + b)
    n = len(merged)
    mid = n // 2
    if n % 2 == 0:
        return (merged[mid - 1] + merged[mid]) / 2
    return merged[mid]

# 44. Maximum product subarray
def max_product(nums):
    if not nums:
        return 0
    max_prod = min_prod = result = nums[0]
    for num in nums[1:]:
        choices = (num, max_prod * num, min_prod * num)
        max_prod, min_prod = max(choices), min(choices)
        result = max(result, max_prod)
    return result

# 45. Find peak element
def find_peak(nums):
    left, right = 0, len(nums) - 1
    while left < right:
        mid = (left + right) // 2
        if nums[mid] > nums[mid + 1]:
            right = mid
        else:
            left = mid + 1
    return left

# 46. Next greater element
def next_greater(nums):
    stack = []
    result = [-1] * len(nums)
    for i in range(len(nums) - 1, -1, -1):
        while stack and stack[-1] <= nums[i]:
            stack.pop()
        if stack:
            result[i] = stack[-1]
        stack.append(nums[i])
    return result

# 47. Find pair with maximum product
def max_product_pair(nums):
    max1 = max2 = float('-inf')
    min1 = min2 = float('inf')
    for num in nums:
        if num > max1:
            max2, max1 = max1, num
        elif num > max2:
            max2 = num
        if num < min1:
            min2, min1 = min1, num
        elif num < min2:
            min2 = num
    return max(max1 * max2, min1 * min2)

# 48. Move zeros to end
def move_zeros(nums):
    left = 0
    for i in range(len(nums)):
        if nums[i] != 0:
            nums[left], nums[i] = nums[i], nums[left]
            left += 1
    return nums

# 49. Sort colors (0, 1, 2)
def sort_colors(nums):
    left, mid, right = 0, 0, len(nums) - 1
    while mid <= right:
        if nums[mid] == 0:
            nums[left], nums[mid] = nums[mid], nums[left]
            left += 1
            mid += 1
        elif nums[mid] == 1:
            mid += 1
        else:
            nums[mid], nums[right] = nums[right], nums[mid]
            right -= 1
    return nums

# 50. Find first and last position
def first_and_last(nums, target):
    def binary_search(find_first):
        left, right = 0, len(nums) - 1
        result = -1
        while left <= right:
            mid = (left + right) // 2
            if nums[mid] == target:
                result = mid
                if find_first:
                    right = mid - 1
                else:
                    left = mid + 1
            elif nums[mid] < target:
                left = mid + 1
            else:
                right = mid - 1
        return result
    return [binary_search(True), binary_search(False)]
```

---

## 12. Common Mistakes to Avoid

```python
# ❌ Mistake 1: Using mutable list as default argument
def func(lst=[]):  # Bad!
    lst.append(1)
    return lst

# ✅ Correct: Use None
def func(lst=None):
    if lst is None:
        lst = []
    lst.append(1)
    return lst

# ❌ Mistake 2: Modifying list while iterating
lst = [1, 2, 3, 4, 5]
for x in lst:
    if x % 2 == 0:
        lst.remove(x)  # Bad! Skips elements

# ✅ Correct: Copy or filter
lst = [x for x in lst if x % 2 != 0]

# ❌ Mistake 3: Using [] instead of list()
# Both fine, but be careful with mutable defaults

# ❌ Mistake 4: Confusing copy and reference
a = [1, 2, 3]
b = a  # Bad! Same object
b.append(4)
print(a)  # [1, 2, 3, 4] (a changed too!)

# ✅ Correct
b = a.copy()

# ❌ Mistake 5: Forgetting negative indexing
lst = [1, 2, 3]
# lst[-1] is 3 (last element), not an error
print(lst[-1])  # 3
```

---

## 13. Quick Reference Card

```python
# Creation
lst = [1, 2, 3]
lst = list(range(10))
lst = [x for x in range(10)]

# Common operations
len(lst)              # Length
lst.append(x)         # Add to end
lst.insert(i, x)      # Insert at index
lst.extend(other)     # Add multiple
lst.pop()             # Remove and return last
lst.remove(x)         # Remove by value
del lst[i]            # Remove by index
lst.sort()            # Sort in place
sorted(lst)           # New sorted list
lst.reverse()         # Reverse in place
x in lst              # Membership
lst.index(x)          # Find index
lst.count(x)          # Count occurrences
lst.copy()            # Shallow copy
max(lst), min(lst)    # Extrema
sum(lst)              # Sum
```

---

## 14. Time Complexity Cheat Sheet

```
Operation              Complexity
──────────────────────────────────
Indexing               O(1)
Append                 O(1) amortized
Insert (end)           O(1)
Insert (middle)        O(n)
Remove (by value)      O(n)
pop() (end)            O(1)
pop(i) (middle)        O(n)
Search (x in list)     O(n)
Sort                   O(n log n)
len(lst)               O(1)
Slice                  O(k)
List comprehension     O(n)
```

---

## 15. Summary

| Method | Description | Example |
|--------|-------------|---------|
| append(x) | Add to end | [1,2].append(3) → [1,2,3] |
| insert(i,x) | Add at index | [1,2].insert(1,10) → [1,10,2] |
| extend(lst) | Add multiple | [1,2].extend([3,4]) → [1,2,3,4] |
| remove(x) | Remove first x | [1,2,1].remove(1) → [2,1] |
| pop(i) | Remove and return | [1,2,3].pop() → 3 |
| sort() | Sort in place | [3,1,2].sort() → [1,2,3] |
| reverse() | Reverse in place | [1,2,3].reverse() → [3,2,1] |
| index(x) | Find index | [1,2,3].index(2) → 1 |
| count(x) | Count occurrences | [1,2,1].count(1) → 2 |
| copy() | Create copy | [1,2].copy() → [1,2] |

---

## Next: Dictionaries
We'll cover dictionary operations, methods, and dictionary comprehensions.

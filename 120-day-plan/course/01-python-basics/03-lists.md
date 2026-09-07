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

### Q5: How to flatten a nested list?
**Answer:**
```python
# Using list comprehension
nested = [[1, 2], [3, 4], [5, 6]]
flat = [num for sublist in nested for num in sublist]

# Using recursion
def flatten(lst):
    result = []
    for item in lst:
        if isinstance(item, list):
            result.extend(flatten(item))
        else:
            result.append(item)
    return result
```

---

## 11. Summary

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

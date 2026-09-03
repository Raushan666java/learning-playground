# Day 4: Lists - Your First Data Structure

## What You'll Learn Today
1. Creating lists
2. Accessing list items
3. Modifying lists
4. Adding items
5. Removing items
6. List methods
7. Slicing
8. Nested lists
9. List comprehensions
10. Practice problems

---

## 1. Creating Lists

Lists store multiple items in one variable.

```python
# Empty list
empty_list = []

# List with items
fruits = ["apple", "banana", "cherry"]
numbers = [1, 2, 3, 4, 5]
mixed = ["hello", 42, 3.14, True]

print(fruits)  # ['apple', 'banana', 'cherry']
print(numbers)  # [1, 2, 3, 4, 5]
```

### Check list length:
```python
fruits = ["apple", "banana", "cherry"]
print(len(fruits))  # 3
```

---

## 2. Accessing List Items

### By index:
```python
fruits = ["apple", "banana", "cherry"]

print(fruits[0])   # apple (first item)
print(fruits[1])   # banana (second item)
print(fruits[2])   # cherry (third item)
```

**Note:** Index starts at 0, not 1.

### By negative index:
```python
fruits = ["apple", "banana", "cherry"]

print(fruits[-1])  # cherry (last item)
print(fruits[-2])  # banana (second to last)
print(fruits[-3])  # apple (third to last)
```

---

## 3. Modifying Lists

Lists are mutable (can be changed).

```python
fruits = ["apple", "banana", "cherry"]

fruits[0] = "orange"
print(fruits)  # ['orange', 'banana', 'cherry']

fruits[1] = "grape"
print(fruits)  # ['orange', 'grape', 'cherry']
```

---

## 4. Adding Items

### append(): Add to end
```python
fruits = ["apple", "banana"]

fruits.append("cherry")
print(fruits)  # ['apple', 'banana', 'cherry']

fruits.append("date")
print(fruits)  # ['apple', 'banana', 'cherry', 'date']
```

### insert(): Add at specific position
```python
fruits = ["apple", "banana"]

fruits.insert(1, "cherry")  # Insert at index 1
print(fruits)  # ['apple', 'cherry', 'banana']
```

### extend(): Add multiple items
```python
fruits = ["apple"]
more_fruits = ["banana", "cherry"]

fruits.extend(more_fruits)
print(fruits)  # ['apple', 'banana', 'cherry']
```

---

## 5. Removing Items

### remove(): Remove by value
```python
fruits = ["apple", "banana", "cherry"]

fruits.remove("banana")
print(fruits)  # ['apple', 'cherry']
```

### pop(): Remove by index (returns removed item)
```python
fruits = ["apple", "banana", "cherry"]

removed = fruits.pop()
print(removed)  # cherry
print(fruits)   # ['apple', 'banana']

removed = fruits.pop(0)
print(removed)  # apple
print(fruits)   # ['banana']
```

### del: Remove by index
```python
fruits = ["apple", "banana", "cherry"]

del fruits[1]
print(fruits)  # ['apple', 'cherry']
```

### clear(): Remove all items
```python
fruits = ["apple", "banana", "cherry"]

fruits.clear()
print(fruits)  # []
```

---

## 6. List Methods

```python
numbers = [3, 1, 4, 1, 5, 9, 2, 6]

# sort(): Sort in place
numbers.sort()
print(numbers)  # [1, 1, 2, 3, 4, 5, 6, 9]

# reverse(): Reverse in place
numbers.reverse()
print(numbers)  # [9, 6, 5, 4, 3, 2, 1, 1]

# index(): Find position
print(numbers.index(5))  # 2

# count(): Count occurrences
print(numbers.count(1))  # 2

# copy(): Create a copy
numbers_copy = numbers.copy()
```

---

## 7. Slicing

Get part of a list.

```python
numbers = [0, 1, 2, 3, 4, 5, 6, 7, 8, 9]

print(numbers[2:5])   # [2, 3, 4] (from 2 to 5, not including 5)
print(numbers[:5])    # [0, 1, 2, 3, 4] (from start)
print(numbers[5:])    # [5, 6, 7, 8, 9] (to end)
print(numbers[::2])   # [0, 2, 4, 6, 8] (every 2nd)
print(numbers[::-1])  # [9, 8, 7, 6, 5, 4, 3, 2, 1, 0] (reversed)
```

---

## 8. Nested Lists

Lists inside lists.

```python
# 2D list (matrix)
matrix = [
    [1, 2, 3],
    [4, 5, 6],
    [7, 8, 9]
]

print(matrix[0])      # [1, 2, 3]
print(matrix[0][0])   # 1
print(matrix[1][2])   # 6

# Loop through 2D list
for row in matrix:
    for item in row:
        print(item, end=" ")
    print()
```

Output:
```
1 2 3 
4 5 6 
7 8 9 
```

---

## 9. List Comprehensions

Short way to create lists.

### Basic syntax:
```python
new_list = [expression for item in iterable]
```

### Example:
```python
# Without comprehension
squares = []
for x in range(5):
    squares.append(x ** 2)

# With comprehension
squares = [x ** 2 for x in range(5)]
print(squares)  # [0, 1, 4, 9, 16]
```

### With condition:
```python
# Even numbers only
evens = [x for x in range(10) if x % 2 == 0]
print(evens)  # [0, 2, 4, 6, 8]
```

### Transform strings:
```python
names = ["alice", "bob", "charlie"]
upper_names = [name.upper() for name in names]
print(upper_names)  # ['ALICE', 'BOB', 'CHARLIE']
```

---

## 10. Practice Problems

### Problem 1: Find Maximum
```python
numbers = [23, 45, 12, 67, 34, 89, 56]

max_num = numbers[0]
for num in numbers:
    if num > max_num:
        max_num = num

print(f"Maximum: {max_num}")  # 89
```

### Problem 2: Remove Duplicates
```python
numbers = [1, 2, 2, 3, 4, 4, 5]

unique = []
for num in numbers:
    if num not in unique:
        unique.append(num)

print(unique)  # [1, 2, 3, 4, 5]
```

### Problem 3: Merge Sorted Lists
```python
list1 = [1, 3, 5, 7]
list2 = [2, 4, 6, 8]

merged = sorted(list1 + list2)
print(merged)  # [1, 2, 3, 4, 5, 6, 7, 8]
```

### Problem 4: Count Words
```python
sentence = "hello world hello python world hello"
words = sentence.split()

word_count = {}
for word in words:
    if word in word_count:
        word_count[word] += 1
    else:
        word_count[word] = 1

print(word_count)  # {'hello': 3, 'world': 2, 'python': 1}
```

### Problem 5: Filter List
```python
numbers = [1, -2, 3, -4, 5, -6]

positive = [num for num in numbers if num > 0]
print(positive)  # [1, 3, 5]
```

### Problem 6: Flatten List
```python
nested = [[1, 2], [3, 4], [5, 6]]

flat = []
for sublist in nested:
    for item in sublist:
        flat.append(item)

print(flat)  # [1, 2, 3, 4, 5, 6]
```

### Problem 7: Rotate List
```python
numbers = [1, 2, 3, 4, 5]

# Rotate right by 2
rotated = numbers[-2:] + numbers[:-2]
print(rotated)  # [4, 5, 1, 2, 3]
```

### Problem 8: Find Second Largest
```python
numbers = [23, 45, 12, 67, 34, 89, 56]

unique_numbers = list(set(numbers))
unique_numbers.sort(reverse=True)
print(f"Second largest: {unique_numbers[1]}")  # 56
```

---

## Summary

| Concept | Syntax | Example |
|---------|--------|---------|
| Create | `[]` or `list()` | `fruits = ["apple", "banana"]` |
| Access | `list[index]` | `fruits[0]` |
| Modify | `list[index] = value` | `fruits[0] = "orange"` |
| Add | `append()`, `insert()` | `fruits.append("cherry")` |
| Remove | `remove()`, `pop()`, `del` | `fruits.remove("apple")` |
| Slice | `list[start:end]` | `fruits[1:3]` |
| Length | `len()` | `len(fruits)` |
| Sort | `sort()` | `fruits.sort()` |
| Reverse | `reverse()` | `fruits.reverse()` |
| Comprehension | `[expr for x in seq]` | `[x*2 for x in range(5)]` |

---

## What You Learned Today

1. ✅ Lists store multiple items
2. ✅ Index starts at 0
3. ✅ Lists are mutable
4. ✅ append(), insert(), extend() add items
5. ✅ remove(), pop(), del remove items
6. ✅ Slicing gets part of a list
7. ✅ Nested lists are lists inside lists
8. ✅ List comprehensions are short loops
9. ✅ Practice problems

---

## Tomorrow (Day 5)

**Dictionaries & Sets**
- Creating dictionaries
- Accessing values
- Adding/removing items
- Dictionary methods
- Sets
- Practice problems

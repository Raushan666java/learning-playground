# Python Control Flow

---

## Learning Objectives
- Master if/elif/else statements
- Understand for and while loops
- Learn loop control statements
- Practice with real examples

---

## 1. If/Elif/Else

### Basic If
```python
age = 25

if age >= 18:
    print("You can vote")
```

### If/Else
```python
age = 15

if age >= 18:
    print("You can vote")
else:
    print("You cannot vote")
```

### If/Elif/Else
```python
score = 85

if score >= 90:
    grade = "A"
elif score >= 80:
    grade = "B"
elif score >= 70:
    grade = "C"
elif score >= 60:
    grade = "D"
else:
    grade = "F"

print(f"Score: {score}, Grade: {grade}")
```

### Nested If
```python
age = 25
has_id = True

if age >= 18:
    if has_id:
        print("You can enter")
    else:
        print("You need ID")
else:
    print("You are too young")
```

### Ternary Operator
```python
age = 25
status = "adult" if age >= 18 else "minor"
print(status)  # adult
```

---

## 2. For Loops

### Basic For Loop
```python
# Iterate over list
fruits = ["apple", "banana", "cherry"]
for fruit in fruits:
    print(fruit)

# Iterate over string
for char in "Hello":
    print(char)

# Iterate over range
for i in range(5):
    print(i)  # 0, 1, 2, 3, 4

for i in range(2, 6):
    print(i)  # 2, 3, 4, 5

for i in range(0, 10, 2):
    print(i)  # 0, 2, 4, 6, 8
```

### Enumerate
```python
fruits = ["apple", "banana", "cherry"]

for index, fruit in enumerate(fruits):
    print(f"{index}: {fruit}")

# Output:
# 0: apple
# 1: banana
# 2: cherry
```

### Zip
```python
names = ["Raushan", "John", "Sarah"]
ages = [25, 30, 35]

for name, age in zip(names, ages):
    print(f"{name} is {age} years old")

# Output:
# Raushan is 25 years old
# John is 30 years old
# Sarah is 35 years old
```

### Nested Loops
```python
# Multiplication table
for i in range(1, 6):
    for j in range(1, 6):
        print(f"{i*j:4}", end="")
    print()

# Output:
#    1   2   3   4   5
#    2   4   6   8  10
#    3   6   9  12  15
#    4   8  12  16  20
#    5  10  15  20  25
```

---

## 3. While Loops

### Basic While Loop
```python
count = 0
while count < 5:
    print(count)
    count += 1

# Output: 0, 1, 2, 3, 4
```

### While with Condition
```python
password = ""
while password != "secret":
    password = input("Enter password: ")
print("Access granted!")
```

### Infinite Loop
```python
# Use Ctrl+C to stop
while True:
    user_input = input("Enter 'quit' to exit: ")
    if user_input == "quit":
        break
```

---

## 4. Loop Control

### Break
```python
# Stop loop early
for i in range(10):
    if i == 5:
        break
    print(i)

# Output: 0, 1, 2, 3, 4
```

### Continue
```python
# Skip current iteration
for i in range(10):
    if i % 2 == 0:
        continue
    print(i)

# Output: 1, 3, 5, 7, 9
```

### Else (Loop Else)
```python
# Executes when loop completes without break
for i in range(5):
    if i == 10:
        break
else:
    print("Loop completed without break")

# Output: Loop completed without break
```

### Pass
```python
# Do nothing (placeholder)
for i in range(5):
    if i == 3:
        pass  # TODO: handle this case
    print(i)
```

---

## 5. List Comprehension

### Basic Syntax
```python
# [expression for item in iterable]

# Squares
squares = [x**2 for x in range(10)]
print(squares)  # [0, 1, 4, 9, 16, 25, 36, 49, 64, 81]

# With condition
even_squares = [x**2 for x in range(10) if x % 2 == 0]
print(even_squares)  # [0, 4, 16, 36, 64]

# With if/else
result = ["even" if x % 2 == 0 else "odd" for x in range(5)]
print(result)  # ['even', 'odd', 'even', 'odd', 'even']
```

### Nested Comprehension
```python
# Flatten nested list
nested = [[1, 2], [3, 4], [5, 6]]
flat = [num for sublist in nested for num in sublist]
print(flat)  # [1, 2, 3, 4, 5, 6]

# Matrix transpose
matrix = [[1, 2, 3], [4, 5, 6]]
transposed = [[row[i] for row in matrix] for i in range(3)]
print(transposed)  # [[1, 4], [2, 5], [3, 6]]
```

---

## 6. Dictionary Comprehension

```python
# {key: value for item in iterable}

# Square numbers as dict
squares = {x: x**2 for x in range(5)}
print(squares)  # {0: 0, 1: 1, 2: 4, 3: 9, 4: 16}

# Filter
even = {x: x**2 for x in range(10) if x % 2 == 0}
print(even)  # {0: 0, 2: 4, 4: 16, 6: 36, 8: 64}

# Invert dict
original = {"a": 1, "b": 2}
inverted = {v: k for k, v in original.items()}
print(inverted)  # {1: 'a', 2: 'b'}
```

---

## 7. Real-World Examples

### Example 1: FizzBuzz
```python
for i in range(1, 101):
    if i % 3 == 0 and i % 5 == 0:
        print("FizzBuzz")
    elif i % 3 == 0:
        print("Fizz")
    elif i % 5 == 0:
        print("Buzz")
    else:
        print(i)
```

### Example 2: Prime Checker
```python
def is_prime(n):
    if n < 2:
        return False
    for i in range(2, int(n**0.5) + 1):
        if n % i == 0:
            return False
    return True

print(is_prime(17))  # True
print(is_prime(15))  # False
```

### Example 3: Matrix Operations
```python
def matrix_add(A, B):
    return [[A[i][j] + B[i][j] for j in range(len(A[0]))] 
            for i in range(len(A))]

A = [[1, 2], [3, 4]]
B = [[5, 6], [7, 8]]
print(matrix_add(A, B))
# [[6, 8], [10, 12]]
```

### Example 4: Flatten and Filter
```python
def flatten_and_filter(nested, condition):
    return [item for sublist in nested for item in sublist if condition(item)]

nested = [[1, 2, 3], [4, 5, 6], [7, 8, 9]]
result = flatten_and_filter(nested, lambda x: x % 2 == 0)
print(result)  # [2, 4, 6, 8]
```

---

## 8. Exercises

### Exercise 1: Count Vowels
```python
# Count vowels in a string
text = "Hello World"

# Write your code here
```

### Exercise 2: Find Factors
```python
# Find all factors of a number
n = 12

# Write your code here
```

### Exercise 3: Matrix Multiplication
```python
# Multiply two matrices
A = [[1, 2], [3, 4]]
B = [[5, 6], [7, 8]]

# Write your code here
```

### Exercise 4: Group Anagrams
```python
# Group words that are anagrams
words = ["eat", "tea", "tan", "ate", "nat", "bat"]

# Write your code here
```

---

## 9. Interview Questions

### Q1: What is the difference between for and while?
**Answer:**
- `for`: Iterate over sequence, known iterations
- `while`: Repeat until condition is false, unknown iterations

```python
# For: known iterations
for i in range(10):
    print(i)

# While: unknown iterations
while user_input != "quit":
    user_input = input("Enter command: ")
```

### Q2: What is the difference between break and continue?
**Answer:**
- `break`: Exit loop completely
- `continue`: Skip current iteration, continue loop

```python
# Break: stop at 5
for i in range(10):
    if i == 5:
        break
    print(i)  # 0, 1, 2, 3, 4

# Continue: skip 5
for i in range(10):
    if i == 5:
        continue
    print(i)  # 0, 1, 2, 3, 4, 6, 7, 8, 9
```

### Q3: What is list comprehension?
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

### Q4: What is the time complexity of loops?
**Answer:**
- Single loop: O(n)
- Nested loops: O(n²)
- Triple nested: O(n³)

```python
# O(n)
for i in range(n):
    print(i)

# O(n²)
for i in range(n):
    for j in range(n):
        print(i, j)
```

### Q5: What is the difference between range() and enumerate()?
**Answer:**
- `range()`: Generate sequence of numbers
- `enumerate()`: Generate index-value pairs

```python
# range()
for i in range(5):
    print(i)  # 0, 1, 2, 3, 4

# enumerate()
for i, val in enumerate(["a", "b", "c"]):
    print(i, val)
# 0 a
# 1 b
# 2 c
```

---

## 10. Summary

| Statement | Description | Example |
|-----------|-------------|---------|
| if | Conditional execution | if x > 0: print("positive") |
| elif | Else if | elif x == 0: print("zero") |
| else | Default case | else: print("negative") |
| for | Iterate over sequence | for i in range(10): |
| while | Repeat while condition | while x > 0: |
| break | Exit loop | break |
| continue | Skip iteration | continue |
| pass | Do nothing | pass |

---

## Next: Functions
We'll cover function definition, parameters, return values, and scope.

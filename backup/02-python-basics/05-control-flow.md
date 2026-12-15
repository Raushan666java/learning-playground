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

### Q6: How does the loop `else` clause work?
**Answer:**
The `else` runs only if the loop completes normally (no `break`). Useful for search loops.

```python
def find_first_even(nums):
    for x in nums:
        if x % 2 == 0:
            print(f"Found {x}")
            break
    else:
        print("No even number found")

find_first_even([1, 3, 5])  # No even number found
find_first_even([1, 2, 5])  # Found 2
```

### Q7: What is the difference between `range()` and `xrange()`?
**Answer:**
In Python 3 there is only `range()`, which is a lazy sequence (generates values on demand — memory efficient for large ranges). `xrange()` was the Python 2 lazy version.

### Q8: When would you use `while True` plus `break`?
**Answer:**
Menus / REPL loops / listening loops where the exit condition is inside the body (e.g., `if command == "quit": break`).

### Q9: How do you iterate over a dictionary?
**Answer:**
```python
d = {"a": 1, "b": 2}
for k in d:                    # keys
    ...
for k, v in d.items():          # both
    ...
for v in d.values():            # values
    ...
```

### Q10: What is short-circuit evaluation and how can loops/ifs exploit it?
**Answer:**
`and`/`or` evaluate lazily: `a and b` only evaluates `b` if `a` is truthy; `a or b` only evaluates `b` if `a` is falsy. Avoids errors and wasted computation.

```python
if x is not None and x > 10:   # safe — x>10 only if x not None
```

---

## 10. Common Mistakes to Avoid

```python
# ❌ Mistake 1: Infinite loop — forgetting to update the condition
count = 0
while count < 5:      # count never incremented → infinite loop
    print(count)
# ✅ count += 1 inside the loop

# ❌ Mistake 2: Using assignment = instead of comparison == in conditions
if x = 5:            # SyntaxError — must be x == 5

# ❌ Mistake 3: Off-by-one with range
list(range(5))       # [0,1,2,3,4] — NOT up to 5 inclusive
# Use range(1, n+1) for 1..n

# ❌ Mistake 4: Mutating a list while iterating it
for x in nums:
    if x < 0:
        nums.remove(x)      # skips elements — dangerous
# ✅ Iterate over a copy: for x in nums[:]:

# ❌ Mistake 5: Forgetting 'else' associates with the loop (for-else), not if
for i in range(3):
    if i == 5:
        break
else:
    print("Only runs if no break")

# ❌ Mistake 6: Using mutable default comparisons / re-checking conditions
# Be explicit with conditions; avoid deep nested ifs (use guard clauses)
```

---

## 11. More Exercises (with solutions)

### Exercise 5: Find the largest number without max()
```python
nums = [3, 7, 2, 9, 5]
largest = nums[0]
for n in nums[1:]:
    if n > largest:
        largest = n
print(largest)  # 9
```

### Exercise 6: Count words in a sentence
```python
sentence = "the quick brown fox jumps over the lazy dog"
words = sentence.split()
count = {}
for w in words:
    count[w] = count.get(w, 0) + 1
print(count["the"])  # 2
```

### Exercise 7: Generate Fibonacci up to n with a while loop
```python
def fib_up_to(n):
    a, b = 0, 1
    result = []
    while a <= n:
        result.append(a)
        a, b = b, a + b
    return result
print(fib_up_to(50))  # [0, 1, 1, 2, 3, 5, 8, 13, 21, 34]
```

### Exercise 8: Print a right triangle pattern
```python
n = 5
for i in range(1, n + 1):
    print("*" * i)
```

### Exercise 9: Find common elements of two lists (loop version)
```python
a = [1, 2, 3, 4, 5]
b = [4, 5, 6, 7]
common = []
for x in a:
    if x in b:
        common.append(x)
print(common)  # [4, 5]
```

### Exercise 10: Implement linear search
```python
def linear_search(items, target):
    for i, val in enumerate(items):
        if val == target:
            return i
    return -1
print(linear_search([10, 20, 30, 40], 30))  # 2
print(linear_search([10, 20, 30, 40], 99))  # -1
```

---

## 12. Summary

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
| else (loop) | Runs when no break | for..else |

## Practical Takeaways
- Use `for` when iteration count is known, `while` when it depends on a condition.
- Use list/dict comprehensions for concise, readable transformations.
- Prefer `enumerate` over manual index tracking.
- Avoid mutating collections while iterating — iterate over a copy.
- Use `for...else` to express "not found" cleanly.

## Chapter Quiz (5 MCQ)

1. What does the following print?
   ```python
   for i in range(1, 4):
       print(i, end=" ")
   ```
   a) `1 2 3 4`  b) `1 2 3`  c) `0 1 2 3`  d) `0 1 2`
   **Answer: b**

2. Which keyword exits a loop immediately?
   a) `continue`  b) `break`  c) `pass`  d) `else`
   **Answer: b**

3. `[x for x in range(10) if x % 2 == 0]` produces:
   a) all evens 0-8  b) all odds 0-9  c) all numbers 0-9  d) squares
   **Answer: a**

4. The `else` clause on a `for` loop runs when:
   a) the loop always runs  b) the loop completes without `break`  c) a `continue` occurs  d) never
   **Answer: b**

5. Which loop construct is best for "read input until user types 'quit'"?
   a) `for i in range(...)`  b) `while True` with `break`  c) list comprehension  d) dictionary comprehension
   **Answer: b**

## Next: Functions
We'll cover function definition, parameters, return values, and scope.

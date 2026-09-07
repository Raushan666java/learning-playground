# Python Generators

---

## Learning Objectives
- Understand what generators are
- Master generator functions and expressions
- Learn iterator patterns
- Practice with real examples

---

## 1. What is a Generator?

A generator is a function that returns an iterator using `yield` instead of `return`.

```python
def countdown(n):
    while n > 0:
        yield n
        n -= 1

# Usage
for num in countdown(5):
    print(num)
# Output: 5, 4, 3, 2, 1
```

---

## 2. Generator vs List

### List (Memory Heavy)
```python
def get_squares_list(n):
    result = []
    for i in range(n):
        result.append(i ** 2)
    return result

# Creates entire list in memory
squares = get_squares_list(1000000)
```

### Generator (Memory Efficient)
```python
def get_squares_generator(n):
    for i in range(n):
        yield i ** 2

# Generates one at a time
for square in get_squares_generator(1000000):
    pass  # Memory efficient!
```

---

## 3. Generator Functions

### Basic Generator
```python
def simple_generator():
    yield 1
    yield 2
    yield 3

# Usage
gen = simple_generator()
print(next(gen))  # 1
print(next(gen))  # 2
print(next(gen))  # 3
# print(next(gen))  # ❌ StopIteration
```

### Generator with Loop
```python
def even_numbers(n):
    for i in range(n):
        if i % 2 == 0:
            yield i

# Usage
for num in even_numbers(10):
    print(num, end=" ")
# Output: 0 2 4 6 8
```

### Infinite Generator
```python
def infinite_counter():
    n = 0
    while True:
        yield n
        n += 1

# Usage (be careful!)
counter = infinite_counter()
for _ in range(5):
    print(next(counter), end=" ")
# Output: 0 1 2 3 4
```

---

## 4. Generator Expressions

### Basic Syntax
```python
# List comprehension
squares_list = [x**2 for x in range(10)]

# Generator expression
squares_gen = (x**2 for x in range(10))

# Usage
print(type(squares_gen))  # <class 'generator'>

for square in squares_gen:
    print(square, end=" ")
```

### Memory Comparison
```python
import sys

# List
list_comp = [x**2 for x in range(1000)]
print(f"List size: {sys.getsizeof(list_comp)} bytes")

# Generator
gen_exp = (x**2 for x in range(1000))
print(f"Generator size: {sys.getsizeof(gen_exp)} bytes")
```

---

## 5. Generator Methods

### send() Method
```python
def accumulator():
    total = 0
    while True:
        value = yield total
        if value is None:
            break
        total += value

# Usage
acc = accumulator()
next(acc)  # Initialize
print(acc.send(10))   # 10
print(acc.send(20))   # 30
print(acc.send(30))   # 60
```

### throw() Method
```python
def generator():
    try:
        while True:
            yield "Working"
    except ValueError:
        yield "Error caught"

# Usage
gen = generator()
print(next(gen))  # Working
print(gen.throw(ValueError))  # Error caught
```

### close() Method
```python
def generator():
    try:
        while True:
            yield "Working"
    except GeneratorExit:
        print("Generator closed")

# Usage
gen = generator()
print(next(gen))  # Working
gen.close()  # Generator closed
```

---

## 6. yield from

### Delegating to Sub-generators
```python
def sub_generator():
    yield 1
    yield 2
    yield 3

def main_generator():
    yield "Start"
    yield from sub_generator()
    yield "End"

# Usage
for value in main_generator():
    print(value, end=" ")
# Output: Start 1 2 3 End
```

### Flattening Nested Lists
```python
def flatten(nested_list):
    for item in nested_list:
        if isinstance(item, list):
            yield from flatten(item)
        else:
            yield item

# Usage
nested = [1, [2, 3], [4, [5, 6]]]
for item in flatten(nested):
    print(item, end=" ")
# Output: 1 2 3 4 5 6
```

---

## 7. Real-World Examples

### Example 1: Read Large File
```python
def read_large_file(file_path):
    with open(file_path, 'r') as file:
        for line in file:
            yield line.strip()

# Usage - Memory efficient for large files
for line in read_large_file("large_file.txt"):
    process(line)
```

### Example 2: Database Pagination
```python
def get_all_users(page_size=100):
    offset = 0
    while True:
        users = db.query(f"SELECT * FROM users LIMIT {page_size} OFFSET {offset}")
        if not users:
            break
        yield users
        offset += page_size

# Usage
for page in get_all_users():
    for user in page:
        process(user)
```

### Example 3: Infinite Sequence
```python
def fibonacci():
    a, b = 0, 1
    while True:
        yield a
        a, b = b, a + b

# Usage
fib = fibonacci()
for _ in range(10):
    print(next(fib), end=" ")
# Output: 0 1 1 2 3 5 8 13 21 34
```

### Example 4: Pipeline Processing
```python
def read_data(source):
    for item in source:
        yield item

def filter_data(data, condition):
    for item in data:
        if condition(item):
            yield item

def transform_data(data, func):
    for item in data:
        yield func(item)

# Usage
raw_data = range(100)
pipeline = transform_data(
    filter_data(
        read_data(raw_data),
        lambda x: x % 2 == 0
    ),
    lambda x: x ** 2
)

for result in pipeline:
    print(result, end=" ")
```

---

## 8. Generators vs Iterators

### Iterator Class
```python
class Count:
    def __init__(self, start, end):
        self.current = start
        self.end = end
    
    def __iter__(self):
        return self
    
    def __next__(self):
        if self.current >= self.end:
            raise StopIteration
        value = self.current
        self.current += 1
        return value

# Usage
for num in Count(0, 5):
    print(num, end=" ")
```

### Generator Function
```python
def count(start, end):
    while start < end:
        yield start
        start += 1

# Usage
for num in count(0, 5):
    print(num, end=" ")
```

### Comparison
```
- Generator is more concise
- Generator is memory efficient
- Iterator class is more flexible
- Generator is easier to understand
```

---

## 9. Exercises

### Exercise 1: Range Generator
```python
# Create a generator that yields numbers in a range
def my_range(start, stop, step=1):
    # Write your code here
    pass

for num in my_range(0, 10, 2):
    print(num, end=" ")
# Output: 0 2 4 6 8
```

### Exercise 2: Chunk Generator
```python
# Create a generator that yields chunks of a list
def chunk(lst, size):
    # Write your code here
    pass

for chunk in chunk([1, 2, 3, 4, 5, 6, 7], 3):
    print(chunk)
# Output: [1, 2, 3], [4, 5, 6], [7]
```

### Exercise 3: Infinite Fibonacci
```python
# Create an infinite Fibonacci generator
def fibonacci():
    # Write your code here
    pass

fib = fibonacci()
for _ in range(10):
    print(next(fib), end=" ")
# Output: 0 1 1 2 3 5 8 13 21 34
```

---

## 10. Interview Questions

### Q1: What is the difference between yield and return?
**Answer:**
- `return`: Send value back, function ends
- `yield`: Pause function, resume later

```python
def generator():
    yield 1
    yield 2
    yield 3

def function():
    return 1
    return 2
    return 3
```

### Q2: What are the benefits of generators?
**Answer:**
- Memory efficient (lazy evaluation)
- Can represent infinite sequences
- Pipeline processing
- More readable code

### Q3: What is the difference between a generator and an iterator?
**Answer:**
- Generator: Function with yield
- Iterator: Class with `__iter__` and `__next__`
- Generator is more concise

### Q4: What is yield from?
**Answer:**
Delegates to sub-generator.

```python
def sub():
    yield 1
    yield 2

def main():
    yield from sub()
    yield 3
```

### Q5: How do generators handle memory?
**Answer:**
- Generate values one at a time
- Don't store entire sequence in memory
- Use when working with large datasets

---

## 11. Summary

| Feature | Generator | List |
|---------|-----------|------|
| Syntax | yield | append to list |
| Memory | Efficient | Stores all values |
| Speed | Lazy evaluation | Eager evaluation |
| Use case | Large data, infinite sequences | Small data, random access |

---

## Next: OOP
We'll cover classes, objects, inheritance, and polymorphism.

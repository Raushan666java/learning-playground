# PYTHON FOR AI/ML ENGINEER — COMPLETE COURSE

---

# PART 1: PYTHON BASICS

---

## 1.1 Variables and Data Types

### What is a Variable?
A variable is a named container that stores data.

```python
# Creating variables
name = "Raushan"      # str (string)
age = 25              # int (integer)
height = 5.9          # float (decimal)
is_student = True     # bool (boolean)

# Check type
print(type(name))     # <class 'str'>
print(type(age))      # <class 'int'>
print(type(height))   # <class 'float'>
print(type(is_student))  # <class 'bool'>
```

### Variable Rules
```python
# VALID variable names
user_name = "Raushan"
user2 = "Raushan"
_private = "Raushan"
MAX_SIZE = 100

# INVALID variable names
# 2user = "Raushan"    # Cannot start with number
# user-name = "Raushan"  # Cannot use hyphen
# user name = "Raushan"  # Cannot use space
# class = "Raushan"      # Cannot use reserved words
```

### Type Conversion
```python
# String to Integer
age_str = "25"
age_int = int(age_str)

# Integer to String
age = 25
age_str = str(age)

# String to Float
price_str = "99.99"
price_float = float(price_str)

# Integer to Float
x = 10
x_float = float(x)  # 10.0

# Float to Integer (truncates decimal)
x = 9.9
x_int = int(x)  # 9 (not 10!)
```

---

## 1.2 Strings — Complete Guide

### Creating Strings
```python
# Single quotes
name = 'Raushan'

# Double quotes
name = "Raushan"

# Triple quotes (multiline)
bio = """
I am a developer.
I am learning AI.
I want to get hired.
"""

# Escape characters
text = "He said \"Hello\""
text = "Line1\nLine2"  # newline
text = "Tab\there"     # tab
```

### String Operations
```python
name = "Raushan Kumar"

# Length
print(len(name))  # 13

# Concatenation
first = "Raushan"
last = "Kumar"
full = first + " " + last  # "Raushan Kumar"

# Repetition
print("=" * 30)  # "=============================="

# Indexing
print(name[0])   # "R"
print(name[-1])  # "r"

# Slicing
print(name[0:7])   # "Raushan"
print(name[8:])    # "Kumar"
print(name[:7])    # "Raushan"
print(name[::-1])  # "ramuK nashuaR" (reversed)
```

### String Methods
```python
text = "  Hello World  "

print(text.upper())      # "  HELLO WORLD  "
print(text.lower())      # "  hello world  "
print(text.strip())      # "Hello World" (removes spaces)
print(text.title())      # "  Hello World  "
print(text.replace("World", "Python"))  # "  Hello Python  "
print(text.find("World"))  # 9 (index)
print(text.count("l"))    # 3

# Check content
print("Hello".isalpha())   # True (all letters)
print("123".isdigit())     # True (all numbers)
print("Hello123".isalnum())  # True (letters/numbers)
print("  ".isspace())      # True (all spaces)
```

### f-strings (Best Way)
```python
name = "Raushan"
age = 25
salary = 50000

# Basic f-string
print(f"My name is {name}")

# With expressions
print(f"Next year I'll be {age + 1}")

# With functions
print(f"Name in uppercase: {name.upper()}")

# Formatting numbers
pi = 3.14159
print(f"Pi is {pi:.2f}")  # "Pi is 3.14"

# Padding
for i in range(1, 6):
    print(f"Step {i:2d}: {'#' * i}")
```

---

## 1.3 Lists — Complete Guide

### Creating Lists
```python
# Empty list
empty = []

# List with items
fruits = ["apple", "banana", "cherry"]
numbers = [1, 2, 3, 4, 5]
mixed = ["hello", 42, 3.14, True]

# From another list
list1 = list("Hello")  # ['H', 'e', 'l', 'l', 'o']
```

### Accessing Elements
```python
fruits = ["apple", "banana", "cherry", "date", "elderberry"]

# By index
print(fruits[0])    # "apple"
print(fruits[-1])   # "elderberry"

# Slicing
print(fruits[1:4])  # ["banana", "cherry", "date"]
print(fruits[:3])   # ["apple", "banana", "cherry"]
print(fruits[2:])   # ["cherry", "date", "elderberry"]
print(fruits[::2])  # ["apple", "cherry", "elderberry"]
print(fruits[::-1]) # ["elderberry", "date", "cherry", "banana", "apple"]
```

### Modifying Lists
```python
fruits = ["apple", "banana", "cherry"]

# Change element
fruits[0] = "orange"
print(fruits)  # ["orange", "banana", "cherry"]

# Add elements
fruits.append("date")        # Add to end
fruits.insert(1, "fig")      # Add at index 1
fruits.extend(["grape", "kiwi"])  # Add multiple

# Remove elements
fruits.remove("banana")      # Remove by value
popped = fruits.pop()        # Remove and return last
popped = fruits.pop(0)       # Remove and return at index
del fruits[0]                # Remove by index
fruits.clear()               # Remove all

# Other operations
fruits = ["cherry", "apple", "banana"]
fruits.sort()                # Sort in place
fruits.sort(reverse=True)    # Sort descending
fruits.reverse()             # Reverse in place
fruits.copy()                # Create copy
fruits.count("apple")        # Count occurrences
fruits.index("banana")       # Find index
```

### List Comprehensions
```python
# Basic syntax: [expression for item in iterable]

# Squares
squares = [x**2 for x in range(10)]
print(squares)  # [0, 1, 4, 9, 16, 25, 36, 49, 64, 81]

# With condition
evens = [x for x in range(20) if x % 2 == 0]
print(evens)  # [0, 2, 4, 6, 8, 10, 12, 14, 16, 18]

# Transform strings
names = ["alice", "bob", "charlie"]
upper_names = [name.upper() for name in names]
print(upper_names)  # ["ALICE", "BOB", "CHARLIE"]

# Nested list
matrix = [[i*j for j in range(1, 4)] for i in range(1, 4)]
print(matrix)  # [[1, 2, 3], [2, 4, 6], [3, 6, 9]]
```

---

## 1.4 Dictionaries — Complete Guide

### Creating Dictionaries
```python
# Empty dictionary
empty = {}

# With data
person = {
    "name": "Raushan",
    "age": 25,
    "city": "Bihar",
    "skills": ["Python", "AI", "FastAPI"]
}

# From tuples
dict_from_tuples = dict([("a", 1), ("b", 2), ("c", 3)])

# Dictionary comprehension
squares = {x: x**2 for x in range(1, 6)}
print(squares)  # {1: 1, 2: 4, 3: 9, 4: 16, 5: 25}
```

### Accessing Values
```python
person = {"name": "Raushan", "age": 25, "city": "Bihar"}

# Direct access (raises error if key doesn't exist)
print(person["name"])  # "Raushan"

# Using get() (returns None if key doesn't exist)
print(person.get("name"))      # "Raushan"
print(person.get("email"))     # None
print(person.get("email", "N/A"))  # "N/A" (default)

# Check if key exists
print("name" in person)     # True
print("email" in person)    # False
```

### Modifying Dictionaries
```python
person = {"name": "Raushan", "age": 25}

# Add/modify
person["email"] = "raushan@example.com"
person["age"] = 26

# Update multiple
person.update({"city": "Bihar", "phone": "1234567890"})

# Remove
del person["phone"]
email = person.pop("email")  # Remove and return
last = person.popitem()  # Remove last item
person.clear()  # Remove all
```

### Looping Through Dictionaries
```python
person = {"name": "Raushan", "age": 25, "city": "Bihar"}

# Loop through keys
for key in person:
    print(key)  # name, age, city

# Loop through values
for value in person.values():
    print(value)  # Raushan, 25, Bihar

# Loop through key-value pairs
for key, value in person.items():
    print(f"{key}: {value}")
```

---

## 1.5 Tuples and Sets

### Tuples (Immutable Lists)
```python
# Creating tuples
colors = ("red", "green", "blue")
single = (1,)  # Note the comma for single element

# Accessing
print(colors[0])    # "red"
print(colors[-1])   # "blue"
print(colors[0:2])  # ("red", "green")

# Unpacking
x, y, z = (1, 2, 3)
print(x, y, z)  # 1 2 3

# Swap
a, b = 1, 2
a, b = b, a
print(a, b)  # 2 1

# Why use tuples?
# 1. Faster than lists
# 2. Can be dictionary keys
# 3. Protects data from modification
```

### Sets (Unique Elements)
```python
# Creating sets
fruits = {"apple", "banana", "cherry"}
numbers = set([1, 2, 2, 3, 3, 3])
print(numbers)  # {1, 2, 3}

# Operations
fruits.add("date")
fruits.remove("banana")
fruits.discard("fig")  # No error if not found

# Set operations
set1 = {1, 2, 3, 4}
set2 = {3, 4, 5, 6}

print(set1 | set2)  # Union: {1, 2, 3, 4, 5, 6}
print(set1 & set2)  # Intersection: {3, 4}
print(set1 - set2)  # Difference: {1, 2}
print(set1 ^ set2)  # Symmetric difference: {1, 2, 5, 6}

# Remove duplicates
numbers = [1, 2, 2, 3, 3, 3, 4, 4, 4, 4]
unique = list(set(numbers))
print(unique)  # [1, 2, 3, 4]
```

---

## 1.6 Control Flow

### if/elif/else
```python
age = 25

if age < 13:
    print("Child")
elif age < 18:
    print("Teenager")
elif age < 65:
    print("Adult")
else:
    print("Senior")

# Nested if
if age >= 18:
    if age >= 21:
        print("Can drink and vote")
    else:
        print("Can vote only")

# Ternary operator
status = "adult" if age >= 18 else "minor"
```

### for Loop
```python
# Range
for i in range(5):  # 0, 1, 2, 3, 4
    print(i)

for i in range(2, 6):  # 2, 3, 4, 5
    print(i)

for i in range(0, 10, 2):  # 0, 2, 4, 6, 8
    print(i)

# Loop through list
fruits = ["apple", "banana", "cherry"]
for fruit in fruits:
    print(fruit)

# With index
for index, fruit in enumerate(fruits):
    print(f"{index}: {fruit}")

# Loop through dictionary
person = {"name": "Raushan", "age": 25}
for key, value in person.items():
    print(f"{key}: {value}")

# Loop through string
for char in "Hello":
    print(char)
```

### while Loop
```python
# Basic while
count = 0
while count < 5:
    print(count)
    count += 1

# With break
while True:
    user_input = input("Enter 'quit' to exit: ")
    if user_input == "quit":
        break

# With continue
for i in range(10):
    if i % 2 == 0:
        continue  # Skip even numbers
    print(i)  # Only prints odd numbers
```

---

## 1.7 Functions — Complete Guide

### Basic Functions
```python
# Function definition
def greet(name):
    return f"Hello, {name}!"

# Call
print(greet("Raushan"))  # "Hello, Raushan!"

# Multiple parameters
def add(a, b):
    return a + b

print(add(5, 3))  # 8

# Multiple return values
def get_info():
    return "Raushan", 25, "Bihar"

name, age, city = get_info()
```

### Default Parameters
```python
def greet(name, greeting="Hello"):
    return f"{greeting}, {name}!"

print(greet("Raushan"))              # "Hello, Raushan!"
print(greet("Raushan", "Hi"))        # "Hi, Raushan!"
print(greet("Raushan", "Good morning"))  # "Good morning, Raushan!"
```

### *args and **kwargs
```python
# *args - variable number of arguments
def add_all(*args):
    total = 0
    for num in args:
        total += num
    return total

print(add_all(1, 2, 3, 4, 5))  # 15

# **kwargs - variable keyword arguments
def print_info(**kwargs):
    for key, value in kwargs.items():
        print(f"{key}: {value}")

print_info(name="Raushan", age=25, city="Bihar")

# Both together
def func(*args, **kwargs):
    print("Args:", args)
    print("Kwargs:", kwargs)

func(1, 2, 3, name="Raushan", age=25)
```

### Lambda Functions
```python
# Lambda = one-line function
add = lambda a, b: a + b
print(add(5, 3))  # 8

# With map
numbers = [1, 2, 3, 4, 5]
squared = list(map(lambda x: x**2, numbers))
print(squared)  # [1, 4, 9, 16, 25]

# With filter
evens = list(filter(lambda x: x % 2 == 0, numbers))
print(evens)  # [2, 4]

# With sorted
students = [("Alice", 85), ("Bob", 92), ("Charlie", 78)]
sorted_students = sorted(students, key=lambda x: x[1], reverse=True)
print(sorted_students)  # [('Bob', 92), ('Alice', 85), ('Charlie', 78)]
```

### Closures
```python
def multiplier(factor):
    def multiply(number):
        return number * factor
    return multiply

double = multiplier(2)
triple = multiplier(3)

print(double(5))   # 10
print(triple(5))   # 15
```

---

## 1.8 Decorators — Complete Guide

### What is a Decorator?
A decorator is a function that adds functionality to another function.

```python
# Basic decorator
def my_decorator(func):
    def wrapper(*args, **kwargs):
        print("Before function call")
        result = func(*args, **kwargs)
        print("After function call")
        return result
    return wrapper

@my_decorator
def say_hello(name):
    print(f"Hello, {name}!")

say_hello("Raushan")
# Output:
# Before function call
# Hello, Raushan!
# After function call
```

### Practical Decorators
```python
import time
from functools import wraps

# Timer decorator
def timer(func):
    @wraps(func)
    def wrapper(*args, **kwargs):
        start = time.time()
        result = func(*args, **kwargs)
        end = time.time()
        print(f"{func.__name__} took {end-start:.4f} seconds")
        return result
    return wrapper

# Retry decorator
def retry(max_attempts=3):
    def decorator(func):
        @wraps(func)
        def wrapper(*args, **kwargs):
            for attempt in range(max_attempts):
                try:
                    return func(*args, **kwargs)
                except Exception as e:
                    if attempt == max_attempts - 1:
                        raise
                    print(f"Attempt {attempt + 1} failed: {e}")
        return wrapper
    return decorator

# Cache decorator
def cache(ttl=300):
    def decorator(func):
        cache = {}
        @wraps(func)
        def wrapper(*args):
            if args in cache:
                return cache[args]
            result = func(*args)
            cache[args] = result
            return result
        return wrapper
    return decorator

# Usage
@timer
def slow_function():
    time.sleep(1)
    return "Done"

@retry(max_attempts=3)
def unstable_function():
    # Might fail
    pass
```

---

## 1.9 Generators — Complete Guide

### What is a Generator?
A generator is a function that produces values one at a time using `yield`.

```python
# Basic generator
def count_up_to(n):
    i = 1
    while i <= n:
        yield i
        i += 1

# Use
for num in count_up_to(5):
    print(num)  # 1, 2, 3, 4, 5

# Generator expression
squares = (x**2 for x in range(10))
print(sum(squares))  # 285
```

### Why Generators?
```python
# Regular function - stores all in memory
def get_squares_list(n):
    squares = []
    for i in range(n):
        squares.append(i**2)
    return squares

# Generator - yields one at a time
def get_squares_gen(n):
    for i in range(n):
        yield i**2

# For 1 billion numbers:
# List: Uses ~8GB memory
# Generator: Uses ~0 memory
```

### Practical Examples
```python
# Read large files efficiently
def read_large_file(file_path):
    with open(file_path, "r") as file:
        for line in file:
            yield line.strip()

# Fibonacci generator
def fibonacci():
    a, b = 0, 1
    while True:
        yield a
        a, b = b, a + b

# Get first 10 Fibonacci numbers
fib = fibonacci()
for _ in range(10):
    print(next(fib), end=" ")

# Infinite sequence with limit
def infinite_counter(start=0):
    num = start
    while True:
        yield num
        num += 1

# Use with itertools.islice
from itertools import islice
counter = infinite_counter()
first_10 = list(islice(counter, 10))
print(first_10)  # [0, 1, 2, 3, 4, 5, 6, 7, 8, 9]
```

---

## 1.10 Exception Handling — Complete Guide

### Basic Try-Except
```python
# Basic
try:
    result = 10 / 0
except ZeroDivisionError:
    print("Cannot divide by zero")

# Multiple exceptions
try:
    value = int(input("Enter a number: "))
    result = 100 / value
except ValueError:
    print("Invalid input")
except ZeroDivisionError:
    print("Cannot divide by zero")
except Exception as e:
    print(f"Unexpected error: {e}")
else:
    print(f"Result: {result}")
finally:
    print("This always runs")
```

### Custom Exceptions
```python
class InsufficientFundsError(Exception):
    def __init__(self, balance, amount):
        self.balance = balance
        self.amount = amount
        super().__init__(
            f"Cannot withdraw {amount}, balance is {balance}"
        )

def withdraw(balance, amount):
    if amount > balance:
        raise InsufficientFundsError(balance, amount)
    return balance - amount

# Usage
try:
    new_balance = withdraw(1000, 1500)
except InsufficientFundsError as e:
    print(e)  # "Cannot withdraw 1500, balance is 1000"
```

### Context Managers
```python
# Using context manager
class DatabaseConnection:
    def __enter__(self):
        print("Opening connection")
        return self

    def __exit__(self, exc_type, exc_val, exc_tb):
        print("Closing connection")
        return False

# Usage
with DatabaseConnection() as db:
    print("Using connection")

# Or using contextlib
from contextlib import contextmanager

@contextmanager
def database_connection():
    print("Opening connection")
    yield
    print("Closing connection")

with database_connection():
    print("Using connection")
```

---

# PART 2: NUMPY — COMPLETE COURSE

---

## 2.1 NumPy Arrays

### Creating Arrays
```python
import numpy as np

# From Python list
arr = np.array([1, 2, 3, 4, 5])
print(arr)        # [1 2 3 4 5]
print(type(arr))  # <class 'numpy.ndarray'>

# 2D array (matrix)
matrix = np.array([
    [1, 2, 3],
    [4, 5, 6]
])
print(matrix)
# [[1 2 3]
#  [4 5 6]]

# Special arrays
zeros = np.zeros(5)           # [0. 0. 0. 0. 0.]
zeros_2d = np.zeros((3, 3))  # 3x3 matrix of zeros
ones = np.ones(5)             # [1. 1. 1. 1. 1.]
empty = np.empty(5)           # Uninitialized
full = np.full(5, 10)         # [10 10 10 10 10]
range_arr = np.arange(0, 10, 2)  # [0 2 4 6 8]
linspace = np.linspace(0, 1, 5)  # [0.   0.25 0.5  0.75 1.  ]

# Random
random_arr = np.random.rand(5)     # 5 random 0-1
random_int = np.random.randint(0, 10, 5)  # 5 random integers
normal = np.random.normal(0, 1, 100)  # Normal distribution
```

### Array Properties
```python
arr = np.array([[1, 2, 3], [4, 5, 6]])

print(arr.shape)    # (2, 3) - rows, columns
print(arr.size)     # 6 - total elements
print(arr.ndim)     # 2 - dimensions
print(arr.dtype)    # int64 - data type
print(arr.nbytes)   # Memory usage
```

---

## 2.2 Indexing and Slicing

```python
arr = np.array([10, 20, 30, 40, 50])

# Indexing
print(arr[0])       # 10
print(arr[-1])      # 50

# Slicing
print(arr[1:4])     # [20 30 40]
print(arr[:3])      # [10 20 30]
print(arr[2:])      # [30 40 50]
print(arr[::2])     # [10 30 50]
print(arr[::-1])    # [50 40 30 20 10]

# 2D indexing
matrix = np.array([
    [1, 2, 3],
    [4, 5, 6],
    [7, 8, 9]
])

print(matrix[0, 0])      # 1
print(matrix[1, 2])      # 6
print(matrix[0])          # [1 2 3]
print(matrix[:, 0])       # [1 4 7]
print(matrix[0:2, 1:3])  # [[2 3] [5 6]]
```

---

## 2.3 Array Operations

```python
arr1 = np.array([1, 2, 3, 4, 5])
arr2 = np.array([10, 20, 30, 40, 50])

# Element-wise operations
print(arr1 + arr2)    # [11 22 33 44 55]
print(arr1 - arr2)    # [-9 -18 -27 -36 -45]
print(arr1 * arr2)    # [10 40 90 160 250]
print(arr1 / arr2)    # [0.1 0.1 0.1 0.1 0.1]

# Scalar operations
print(arr1 * 2)       # [2 4 6 8 10]
print(arr1 + 10)      # [11 12 13 14 15]
print(arr1 ** 2)      # [1 4 9 16 25]

# Mathematical functions
print(np.sum(arr1))      # 15
print(np.mean(arr1))     # 3.0
print(np.std(arr1))      # 1.4142...
print(np.min(arr1))      # 1
print(np.max(arr1))      # 5
print(np.sqrt(arr1))     # [1. 1.414 1.732 2. 2.236]
print(np.log(arr1))      # [0. 0.693 1.099 1.386 1.609]
print(np.exp(arr1))      # [2.718 7.389 20.08 54.6 148.4]
```

---

## 2.4 Boolean Indexing

```python
arr = np.array([10, 20, 30, 40, 50, 60])

# Boolean mask
mask = arr > 30
print(mask)  # [False False False  True  True  True]

# Apply mask
print(arr[mask])  # [40 50 60]

# Or directly
print(arr[arr > 30])  # [40 50 60]

# Multiple conditions
print(arr[(arr > 20) & (arr < 50)])  # [30 40]

# With functions
print(arr[arr > np.mean(arr)])  # [40 50 60]

# Filtering
scores = np.array([85, 92, 78, 95, 88, 76, 91, 84])
passed = scores[scores >= 80]
print(passed)  # [85 92 95 88 91 84]
```

---

## 2.5 Reshaping

```python
arr = np.arange(12)
print(arr)  # [ 0  1  2  3  4  5  6  7  8  9 10 11]

# Reshape
reshaped = arr.reshape(3, 4)
print(reshaped)
# [[ 0  1  2  3]
#  [ 4  5  6  7]
#  [ 8  9 10 11]]

# Transpose
print(reshaped.T)
# [[ 0  4  8]
#  [ 1  5  9]
#  [ 2  6 10]
#  [ 3  7 11]]

# Flatten
matrix = np.array([[1, 2, 3], [4, 5, 6]])
print(matrix.flatten())  # [1 2 3 4 5 6]

# Concatenate
a = np.array([1, 2, 3])
b = np.array([4, 5, 6])
print(np.concatenate([a, b]))  # [1 2 3 4 5 6]

# Stack
print(np.stack([a, b]))  # [[1 2 3] [4 5 6]]
```

---

## 2.6 Linear Algebra

```python
import numpy as np

# Dot product
a = np.array([1, 2, 3])
b = np.array([4, 5, 6])
print(np.dot(a, b))  # 32

# Matrix multiplication
A = np.array([[1, 2], [3, 4]])
B = np.array([[5, 6], [7, 8]])
print(A @ B)  # [[19 22] [43 50]]

# Determinant
print(np.linalg.det(A))  # -2.0

# Inverse
print(np.linalg.inv(A))  # [[-2.   1. ]
                          #  [ 1.5 -0.5]]

# Solve linear equations
# 2x + 3y = 8
# 3x + 4y = 11
A = np.array([[2, 3], [3, 4]])
b = np.array([8, 11])
x = np.linalg.solve(A, b)
print(f"x = {x[0]}, y = {x[1]}")  # x = 1.0, y = 2.0

# Eigenvalues
eigenvalues, eigenvectors = np.linalg.eig(A)
print("Eigenvalues:", eigenvalues)
```

---

# PART 3: PANDAS — COMPLETE COURSE

---

## 3.1 Series and DataFrames

### Series (1D)
```python
import pandas as pd

# Create Series
s = pd.Series([10, 20, 30, 40, 50])
print(s)

# With custom index
s = pd.Series([10, 20, 30], index=['a', 'b', 'c'])
print(s['a'])  # 10
```

### DataFrame (2D)
```python
# From dictionary
data = {
    'name': ['Raushan', 'Priya', 'Amit', 'Sara'],
    'age': [25, 23, 28, 22],
    'city': ['Bihar', 'Delhi', 'Mumbai', 'Chennai'],
    'salary': [50000, 45000, 60000, 48000]
}

df = pd.DataFrame(data)
print(df)
#       name  age    city  salary
# 0  Raushan   25   Bihar   50000
# 1    Priya   23   Delhi   45000
# 2     Amit   28  Mumbai   60000
# 3     Sara   22 Chennai   48000
```

---

## 3.2 Reading and Writing Data

```python
# Read CSV
df = pd.read_csv('data.csv')

# Read with options
df = pd.read_csv('data.csv', 
                 sep=',',
                 header=0,
                 index_col='id',
                 usecols=['name', 'age', 'salary'],
                 dtype={'age': int, 'salary': float},
                 parse_dates=['date'])

# Read Excel
df = pd.read_excel('data.xlsx', sheet_name='Sheet1')

# Read JSON
df = pd.read_json('data.json')

# Save
df.to_csv('output.csv', index=False)
df.to_excel('output.xlsx', index=False)
df.to_json('output.json', orient='records')
```

---

## 3.3 Exploring Data

```python
df = pd.read_csv('data.csv')

# First/last rows
print(df.head())      # First 5 rows
print(df.head(10))    # First 10 rows
print(df.tail())      # Last 5 rows

# Shape
print(df.shape)       # (rows, columns)

# Columns
print(df.columns)     # List of columns
print(df.dtypes)      # Data types

# Info
print(df.info())      # Summary

# Statistics
print(df.describe())  # Statistical summary

# Unique values
print(df['city'].unique())
print(df['city'].nunique())  # Count of unique
print(df['city'].value_counts())

# Check missing
print(df.isnull().sum())
```

---

## 3.4 Selection and Indexing

```python
# Select columns
print(df['name'])           # Single column
print(df[['name', 'age']])  # Multiple columns

# Select rows with loc (label-based)
print(df.loc[0])            # Row 0
print(df.loc[0:2])          # Rows 0-2
print(df.loc[0, 'name'])    # Row 0, column 'name'

# Select rows with iloc (integer-based)
print(df.iloc[0])           # Row 0
print(df.iloc[0:2])         # Rows 0-1
print(df.iloc[0, 0])        # Row 0, column 0

# Boolean selection
print(df[df['age'] > 24])
print(df[(df['age'] > 24) & (df['salary'] > 50000)])
print(df[df['city'].isin(['Bihar', 'Delhi'])])
```

---

## 3.5 Data Cleaning

```python
# Check missing values
print(df.isnull().sum())

# Drop missing
df_clean = df.dropna()
df_clean = df.dropna(subset=['age', 'salary'])

# Fill missing
df['salary'] = df['salary'].fillna(0)
df['salary'] = df['salary'].fillna(df['salary'].mean())
df['name'] = df['name'].fillna('Unknown')

# Drop duplicates
df = df.drop_duplicates()
df = df.drop_duplicates(subset=['name'])

# Rename columns
df = df.rename(columns={'name': 'employee_name', 'age': 'employee_age'})

# Replace values
df['city'] = df['city'].replace({'Mumbai': 'MUM', 'Delhi': 'DEL'})

# Convert types
df['age'] = df['age'].astype(int)
df['salary'] = df['salary'].astype(float)
```

---

## 3.6 GroupBy Operations

```python
# Average salary by department
print(df.groupby('department')['salary'].mean())

# Multiple aggregations
print(df.groupby('department')['salary'].agg(['mean', 'max', 'min', 'count']))

# Custom aggregation
def salary_range(x):
    return x.max() - x.min()

print(df.groupby('department')['salary'].agg(salary_range))

# Multiple groupby
print(df.groupby(['department', 'city'])['salary'].mean())

# Pivot table
print(df.pivot_table(
    values='salary',
    index='department',
    columns='city',
    aggfunc='mean'
))
```

---

## 3.7 Merging DataFrames

```python
# Two DataFrames
employees = pd.DataFrame({
    'emp_id': [1, 2, 3],
    'name': ['Amit', 'Rahul', 'Priya'],
    'dept_id': [101, 102, 101]
})

departments = pd.DataFrame({
    'dept_id': [101, 102, 103],
    'dept_name': ['IT', 'HR', 'Sales']
})

# Inner join
merged = pd.merge(employees, departments, on='dept_id')

# Left join
merged = pd.merge(employees, departments, on='dept_id', how='left')

# Right join
merged = pd.merge(employees, departments, on='dept_id', how='right')

# Outer join
merged = pd.merge(employees, departments, on='dept_id', how='outer')

# Concatenate
df1 = pd.DataFrame({'A': [1, 2], 'B': [3, 4]})
df2 = pd.DataFrame({'A': [5, 6], 'B': [7, 8]})
concatenated = pd.concat([df1, df2], ignore_index=True)
```

---

## 3.8 Feature Engineering

```python
# Create new column
df['annual_salary'] = df['salary'] * 12

# Apply function
df['salary_category'] = df['salary'].apply(
    lambda x: 'High' if x > 50000 else 'Low'
)

# One-hot encoding
df_encoded = pd.get_dummies(df, columns=['department', 'city'])

# Label encoding
from sklearn.preprocessing import LabelEncoder
le = LabelEncoder()
df['department_encoded'] = le.fit_transform(df['department'])

# Binning
df['age_group'] = pd.cut(
    df['age'], 
    bins=[0, 25, 35, 100], 
    labels=['Junior', 'Mid', 'Senior']
)

# Date features
df['date'] = pd.to_datetime(df['date'])
df['year'] = df['date'].dt.year
df['month'] = df['date'].dt.month
df['day_name'] = df['date'].dt.day_name()
```

---

# PART 4: MATPLOTLIB — COMPLETE COURSE

---

## 4.1 Basic Plots

```python
import matplotlib.pyplot as plt
import numpy as np

# Line plot
x = np.array([1, 2, 3, 4, 5])
y = np.array([10, 20, 15, 25, 30])

plt.plot(x, y, marker='o', color='blue', label='Sales')
plt.xlabel('Month')
plt.ylabel('Sales')
plt.title('Monthly Sales')
plt.legend()
plt.grid(True)
plt.show()

# Bar chart
departments = ['IT', 'HR', 'Sales', 'Marketing']
salaries = [35000, 40000, 52500, 38000]

plt.bar(departments, salaries, color=['blue', 'green', 'red', 'orange'])
plt.xlabel('Department')
plt.ylabel('Average Salary')
plt.title('Salary by Department')
plt.show()

# Histogram
data = np.random.normal(40000, 10000, 1000)
plt.hist(data, bins=30, edgecolor='black')
plt.xlabel('Salary')
plt.ylabel('Frequency')
plt.title('Salary Distribution')
plt.show()

# Scatter plot
experience = np.array([1, 2, 3, 4, 5, 6, 7, 8])
salary = np.array([20000, 25000, 35000, 45000, 55000, 65000, 75000, 85000])

plt.scatter(experience, salary, color='red', alpha=0.5)
plt.xlabel('Experience (years)')
plt.ylabel('Salary')
plt.title('Experience vs Salary')
plt.show()
```

---

## 4.2 Subplots

```python
# Create subplots
fig, axes = plt.subplots(2, 2, figsize=(12, 10))

# Plot 1
axes[0, 0].plot([1, 2, 3], [10, 20, 30])
axes[0, 0].set_title('Line Plot')

# Plot 2
axes[0, 1].bar(['A', 'B', 'C'], [100, 200, 150])
axes[0, 1].set_title('Bar Chart')

# Plot 3
axes[1, 0].hist(np.random.normal(0, 1, 100))
axes[1, 0].set_title('Histogram')

# Plot 4
axes[1, 1].scatter([1, 2, 3, 4], [10, 20, 15, 25])
axes[1, 1].set_title('Scatter Plot')

plt.tight_layout()
plt.show()
```

---

# PART 5: FASTAPI — COMPLETE COURSE

---

## 5.1 Basic FastAPI App

```python
from fastapi import FastAPI
from pydantic import BaseModel
from typing import Optional

app = FastAPI()

@app.get("/")
def root():
    return {"message": "Hello World"}

@app.get("/items/{item_id}")
def read_item(item_id: int, q: str = None):
    return {"item_id": item_id, "q": q}

@app.post("/items/")
def create_item(item: dict):
    return item
```

---

## 5.2 Pydantic Models

```python
from pydantic import BaseModel, EmailStr, validator
from typing import Optional
from datetime import datetime

class UserCreate(BaseModel):
    name: str
    age: int
    email: EmailStr
    salary: Optional[float] = None

    @validator('age')
    def age_must_be_positive(cls, v):
        if v < 0:
            raise ValueError('Age must be positive')
        return v

class UserResponse(BaseModel):
    id: int
    name: str
    age: int
    email: str
    created_at: datetime

    class Config:
        orm_mode = True

# Usage
@app.post("/users/", response_model=UserResponse)
def create_user(user: UserCreate):
    # Create user in database
    return UserResponse(
        id=1,
        name=user.name,
        age=user.age,
        email=user.email,
        created_at=datetime.now()
    )
```

---

## 5.3 Authentication

```python
from fastapi import FastAPI, Depends, HTTPException, status
from fastapi.security import HTTPBearer, HTTPAuthorizationCredentials
from pydantic import BaseModel
import jwt
from datetime import datetime, timedelta
from passlib.context import CryptContext

app = FastAPI()
security = HTTPBearer()

SECRET_KEY = "your-secret-key"
ALGORITHM = "HS256"

pwd_context = CryptContext(schemes=["bcrypt"], deprecated="auto")

class User(BaseModel):
    username: str
    password: str

def hash_password(password: str):
    return pwd_context.hash(password)

def verify_password(plain: str, hashed: str):
    return pwd_context.verify(plain, hashed)

def create_token(data: dict, expires_delta: timedelta = timedelta(hours=24)):
    to_encode = data.copy()
    expire = datetime.utcnow() + expires_delta
    to_encode.update({"exp": expire})
    return jwt.encode(to_encode, SECRET_KEY, algorithm=ALGORITHM)

def verify_token(credentials: HTTPAuthorizationCredentials = Depends(security)):
    try:
        payload = jwt.decode(
            credentials.credentials, 
            SECRET_KEY, 
            algorithms=[ALGORITHM]
        )
        return payload
    except jwt.ExpiredSignatureError:
        raise HTTPException(
            status_code=status.HTTP_401_UNAUTHORIZED,
            detail="Token expired"
        )
    except jwt.InvalidTokenError:
        raise HTTPException(
            status_code=status.HTTP_401_UNAUTHORIZED,
            detail="Invalid token"
        )

@app.post("/register")
def register(user: User):
    hashed = hash_password(user.password)
    # Save to database
    return {"message": "User registered"}

@app.post("/login")
def login(user: User):
    # Verify credentials
    token = create_token({"sub": user.username})
    return {"access_token": token, "token_type": "bearer"}

@app.get("/protected")
def protected_route(user: dict = Depends(verify_token)):
    return {"message": f"Hello {user['sub']}"}
```

---

# PART 6: MACHINE LEARNING — COMPLETE COURSE

---

## 6.1 Linear Regression

```python
import numpy as np
from sklearn.linear_model import LinearRegression
from sklearn.model_selection import train_test_split
from sklearn.metrics import mean_absolute_error, mean_squared_error, r2_score

# Dataset
X = np.array([[1], [2], [3], [4], [5], [6], [7], [8], [9], [10]])
y = np.array([18000, 25000, 32000, 45000, 60000, 70000, 80000, 95000, 110000, 125000])

# Split
X_train, X_test, y_train, y_test = train_test_split(
    X, y, test_size=0.2, random_state=42
)

# Train
model = LinearRegression()
model.fit(X_train, y_train)

# Predict
predictions = model.predict(X_test)

# Evaluate
print(f"MAE: {mean_absolute_error(y_test, predictions)}")
print(f"MSE: {mean_squared_error(y_test, predictions)}")
print(f"RMSE: {np.sqrt(mean_squared_error(y_test, predictions))}")
print(f"R²: {r2_score(y_test, predictions)}")

# Coefficients
print(f"Coefficient: {model.coef_[0]}")
print(f"Intercept: {model.intercept_}")

# Predict new
new_pred = model.predict([[6]])
print(f"Predicted salary for 6 years: {new_pred[0]}")
```

---

## 6.2 Logistic Regression

```python
from sklearn.linear_model import LogisticRegression
from sklearn.model_selection import train_test_split
from sklearn.metrics import accuracy_score, classification_report, confusion_matrix

# Dataset (pass/fail)
X = np.array([[1], [2], [3], [4], [5], [6], [7], [8], [9], [10]])
y = np.array([0, 0, 0, 0, 0, 1, 1, 1, 1, 1])

# Split
X_train, X_test, y_train, y_test = train_test_split(
    X, y, test_size=0.2, random_state=42
)

# Train
model = LogisticRegression()
model.fit(X_train, y_train)

# Predict
predictions = model.predict(X_test)
probabilities = model.predict_proba(X_test)

# Evaluate
print(f"Accuracy: {accuracy_score(y_test, predictions)}")
print(classification_report(y_test, predictions))
print(confusion_matrix(y_test, predictions))

# Predict new
new_pred = model.predict([[7]])
print(f"Prediction for 7 hours: {'Pass' if new_pred[0] == 1 else 'Fail'}")
```

---

## 6.3 Decision Trees + Random Forest + XGBoost

```python
from sklearn.tree import DecisionTreeClassifier
from sklearn.ensemble import RandomForestClassifier
from xgboost import XGBClassifier
from sklearn.model_selection import train_test_split
from sklearn.metrics import accuracy_score

# Dataset
X = np.array([
    [25, 50000, 3],
    [30, 60000, 5],
    [35, 80000, 7],
    [40, 90000, 10],
    [45, 100000, 12]
])
y = np.array([0, 0, 1, 1, 1])

X_train, X_test, y_train, y_test = train_test_split(
    X, y, test_size=0.2, random_state=42
)

# Decision Tree
dt_model = DecisionTreeClassifier(max_depth=3)
dt_model.fit(X_train, y_train)
dt_pred = dt_model.predict(X_test)
print(f"Decision Tree: {accuracy_score(y_test, dt_pred)}")

# Random Forest
rf_model = RandomForestClassifier(n_estimators=100, max_depth=3)
rf_model.fit(X_train, y_train)
rf_pred = rf_model.predict(X_test)
print(f"Random Forest: {accuracy_score(y_test, rf_pred)}")

# XGBoost
xgb_model = XGBClassifier(n_estimators=100, max_depth=3)
xgb_model.fit(X_train, y_train)
xgb_pred = xgb_model.predict(X_test)
print(f"XGBoost: {accuracy_score(y_test, xgb_pred)}")
```

---

## 6.4 Cross-Validation + Hyperparameter Tuning

```python
from sklearn.model_selection import cross_val_score, GridSearchCV
from sklearn.ensemble import RandomForestClassifier

# Cross-validation
model = RandomForestClassifier(n_estimators=100)
scores = cross_val_score(model, X, y, cv=5, scoring='accuracy')
print(f"CV Accuracy: {scores.mean():.4f} (+/- {scores.std()*2:.4f})")

# Grid Search
param_grid = {
    'n_estimators': [50, 100, 200],
    'max_depth': [3, 5, 10, None],
    'min_samples_split': [2, 5, 10]
}

grid_search = GridSearchCV(
    RandomForestClassifier(),
    param_grid,
    cv=5,
    scoring='accuracy',
    n_jobs=-1
)
grid_search.fit(X, y)

print(f"Best params: {grid_search.best_params_}")
print(f"Best score: {grid_search.best_score_}")
```

---

# PART 7: DEEP LEARNING — COMPLETE COURSE

---

## 7.1 Neural Network in PyTorch

```python
import torch
import torch.nn as nn
import torch.optim as optim
from sklearn.model_selection import train_test_split
import numpy as np

# Dataset
X = np.array([[1], [2], [3], [4], [5], [6], [7], [8], [9], [10]], dtype=np.float32)
y = np.array([18000, 25000, 32000, 45000, 60000, 70000, 80000, 95000, 110000, 125000], dtype=np.float32)

# Convert to tensors
X_tensor = torch.tensor(X)
y_tensor = torch.tensor(y).reshape(-1, 1)

# Normalize y
y_mean = y.mean()
y_std = y.std()
y_tensor = (y_tensor - y_mean) / y_std

# Define model
class SalaryPredictor(nn.Module):
    def __init__(self):
        super(SalaryPredictor, self).__init__()
        self.layer1 = nn.Linear(1, 64)
        self.layer2 = nn.Linear(64, 32)
        self.output = nn.Linear(32, 1)
        self.relu = nn.ReLU()

    def forward(self, x):
        x = self.relu(self.layer1(x))
        x = self.relu(self.layer2(x))
        x = self.output(x)
        return x

# Create model
model = SalaryPredictor()
criterion = nn.MSELoss()
optimizer = optim.Adam(model.parameters(), lr=0.01)

# Train
for epoch in range(1000):
    optimizer.zero_grad()
    outputs = model(X_tensor)
    loss = criterion(outputs, y_tensor)
    loss.backward()
    optimizer.step()

    if (epoch + 1) % 100 == 0:
        print(f"Epoch {epoch+1}, Loss: {loss.item():.6f}")

# Predict
with torch.no_grad():
    prediction = model(torch.tensor([[6.0]]))
    # Denormalize
    prediction = prediction * y_std + y_mean
    print(f"Prediction for 6: ${prediction.item():,.2f}")
```

---

# PART 8: GenAI/LLM — COMPLETE COURSE

---

## 8.1 OpenAI API

```python
from openai import OpenAI
import os

client = OpenAI(api_key=os.getenv("OPENAI_API_KEY"))

# Basic completion
response = client.chat.completions.create(
    model="gpt-3.5-turbo",
    messages=[
        {"role": "system", "content": "You are a helpful assistant."},
        {"role": "user", "content": "What is machine learning?"}
    ],
    temperature=0.7,
    max_tokens=500
)
print(response.choices[0].message.content)

# Streaming
stream = client.chat.completions.create(
    model="gpt-3.5-turbo",
    messages=[{"role": "user", "content": "Explain Python"}],
    stream=True
)
for chunk in stream:
    if chunk.choices[0].delta.content:
        print(chunk.choices[0].delta.content, end="")

# Function calling
tools = [
    {
        "type": "function",
        "function": {
            "name": "get_weather",
            "description": "Get weather for a location",
            "parameters": {
                "type": "object",
                "properties": {
                    "location": {"type": "string"}
                },
                "required": ["location"]
            }
        }
    }
]

response = client.chat.completions.create(
    model="gpt-3.5-turbo",
    messages=[{"role": "user", "content": "Weather in Mumbai?"}],
    tools=tools,
    tool_choice="auto"
)
```

---

# PART 9: RAG — COMPLETE COURSE

---

## 9.1 Complete RAG Pipeline

```python
from langchain.document_loaders import PyPDFLoader, DirectoryLoader
from langchain.text_splitter import RecursiveCharacterTextSplitter
from langchain.embeddings import OpenAIEmbeddings
from langchain.vectorstores import Chroma
from langchain.chat_models import ChatOpenAI
from langchain.chains import RetrievalQA
from langchain.prompts import PromptTemplate

# 1. Load documents
loader = DirectoryLoader("./docs", glob="**/*.pdf", loader_cls=PyPDFLoader)
documents = loader.load()

# 2. Split into chunks
text_splitter = RecursiveCharacterTextSplitter(
    chunk_size=1000,
    chunk_overlap=200,
    length_function=len,
    separators=["\n\n", "\n", " ", ""]
)
chunks = text_splitter.split_documents(documents)
print(f"Created {len(chunks)} chunks")

# 3. Create embeddings
embeddings = OpenAIEmbeddings()

# 4. Store in vector database
vectorstore = Chroma.from_documents(
    chunks,
    embeddings,
    persist_directory="./chroma_db"
)

# 5. Create retriever
retriever = vectorstore.as_retriever(
    search_type="similarity",
    search_kwargs={"k": 3}
)

# 6. Create prompt template
prompt_template = """Use the following context to answer the question.
If you don't know the answer, say "I don't know."

Context: {context}
Question: {question}
Answer:"""

prompt = PromptTemplate(
    template=prompt_template,
    input_variables=["context", "question"]
)

# 7. Create QA chain
llm = ChatOpenAI(model="gpt-3.5-turbo", temperature=0)
qa_chain = RetrievalQA.from_chain_type(
    llm=llm,
    chain_type="stuff",
    retriever=retriever,
    chain_type_kwargs={"prompt": prompt},
    return_source_documents=True
)

# 8. Query
result = qa_chain({"query": "What is this document about?"})
print("Answer:", result["result"])
print("Sources:", [doc.metadata for doc in result["source_documents"]])
```

---

# PART 10: AI AGENTS — COMPLETE COURSE

---

## 10.1 Tool Calling Agent

```python
from langchain.agents import initialize_agent, Tool
from langchain.llms import OpenAI
from langchain.tools import Tool

# Define tools
def search_database(query: str) -> str:
    """Search the product database"""
    # Simulate database search
    return f"Found products matching: {query}"

def calculate(expression: str) -> str:
    """Calculate mathematical expression"""
    try:
        result = eval(expression)
        return str(result)
    except:
        return "Error in calculation"

tools = [
    Tool(
        name="Database Search",
        func=search_database,
        description="Search the product database for items"
    ),
    Tool(
        name="Calculator",
        func=calculate,
        description="Calculate mathematical expressions"
    )
]

# Create agent
llm = OpenAI(temperature=0)
agent = initialize_agent(
    tools,
    llm,
    agent="zero-shot-react-description",
    verbose=True
)

# Run
result = agent.run("What products cost more than 1000?")
print(result)
```

---

## 10.2 LangGraph Agent

```python
from langgraph.graph import StateGraph, END
from typing import TypedDict, Annotated
import operator

# Define state
class AgentState(TypedDict):
    messages: Annotated[list, operator.add]
    next_action: str

# Define nodes
def researcher(state):
    """Research the topic"""
    return {"messages": ["Research complete"], "next_action": "writer"}

def writer(state):
    """Write content"""
    return {"messages": ["Content written"], "next_action": "reviewer"}

def reviewer(state):
    """Review content"""
    return {"messages": ["Review complete"], "next_action": "end"}

# Build graph
workflow = StateGraph(AgentState)

workflow.add_node("researcher", researcher)
workflow.add_node("writer", writer)
workflow.add_node("reviewer", reviewer)

workflow.set_entry_point("researcher")
workflow.add_edge("researcher", "writer")
workflow.add_edge("writer", "reviewer")
workflow.add_conditional_edges(
    "reviewer",
    lambda x: x["next_action"],
    {"end": END}
)

app = workflow.compile()

# Run
result = app.invoke({"messages": [], "next_action": ""})
print(result)
```

---

# INTERVIEW QUESTIONS BY TOPIC

---

## Python
1. What is the difference between a list and a tuple?
2. What are decorators and when would you use them?
3. What is the difference between `*args` and `**kwargs`?
4. What is a generator and why is it memory efficient?
5. What is GIL and how does it affect Python?
6. What is the difference between deep copy and shallow copy?
7. Explain Python's memory management
8. What are lambda functions and when would you use them?

## NumPy/Pandas
1. What is the difference between a NumPy array and a Python list?
2. What is broadcasting in NumPy?
3. How do you handle missing values in Pandas?
4. What is the difference between loc and iloc?
5. Explain groupby operations
6. What is vectorization and why is it faster?

## Machine Learning
1. What is the difference between regression and classification?
2. Explain the bias-variance tradeoff
3. What is overfitting and how do you prevent it?
4. What is cross-validation and why is it important?
5. Explain precision vs recall
6. What is feature engineering?
7. How does Random Forest reduce overfitting?
8. What is the difference between Bagging and Boosting?

## Deep Learning
1. What is backpropagation?
2. What is the vanishing gradient problem?
3. How do transformers differ from RNNs?
4. What is attention mechanism?
5. What is the purpose of activation functions?
6. Explain CNN, RNN, and LSTM
7. What is transfer learning?

## GenAI/LLM
1. What are tokens in LLMs?
2. What is temperature in LLMs?
3. What is the difference between GPT-3.5 and GPT-4?
4. What is prompt engineering?
5. What is function calling?
6. How do you reduce LLM hallucination?
7. What is fine-tuning vs RAG?

## RAG
1. What is RAG and why is it used?
2. What are embeddings?
3. What is the difference between similarity search and keyword search?
4. What is chunking and how do you choose chunk size?
5. How do you evaluate RAG performance?
6. What is hybrid search?
7. What is reranking?

## Agents
1. What is an AI agent?
2. What is the ReAct pattern?
3. What is the difference between LangChain and LangGraph?
4. How do you handle agent errors?
5. What is human-in-the-loop?
6. What is MCP?
7. How do you test AI agents?

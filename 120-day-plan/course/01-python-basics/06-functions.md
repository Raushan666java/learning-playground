# Python Functions

---

## Learning Objectives
- Understand what functions are
- Master function parameters and return values
- Learn variable scope
- Practice with real examples

---

## 1. What is a Function?

A function is a reusable block of code that performs a specific task.

```python
# Function definition
def greet(name):
    print(f"Hello, {name}!")

# Function call
greet("Raushan")  # Hello, Raushan!
```

---

## 2. Function Parameters

### Basic Parameters
```python
def greet(name, message):
    print(f"{message}, {name}!")

greet("Raushan", "Good morning")
```

### Default Parameters
```python
def greet(name, message="Hello"):
    print(f"{message}, {name}!")

greet("Raushan")           # Hello, Raushan!
greet("Raushan", "Hi")     # Hi, Raushan!
```

### Keyword Arguments
```python
def greet(name, message="Hello"):
    print(f"{message}, {name}!")

greet(message="Hi", name="Raushan")  # Order doesn't matter
```

---

## 3. *args and **kwargs

### *args (Variable Positional Arguments)
```python
def add_all(*args):
    return sum(args)

print(add_all(1, 2, 3))      # 6
print(add_all(1, 2, 3, 4, 5))  # 15

# args is a tuple
def show_args(*args):
    print(type(args))  # <class 'tuple'>
    for arg in args:
        print(arg)
```

### **kwargs (Variable Keyword Arguments)
```python
def show_info(**kwargs):
    print(type(kwargs))  # <class 'dict'>
    for key, value in kwargs.items():
        print(f"{key}: {value}")

show_info(name="Raushan", age=25, city="Delhi")
# name: Raushan
# age: 25
# city: Delhi
```

### Combined
```python
def func(required, *args, **kwargs):
    print(f"Required: {required}")
    print(f"Args: {args}")
    print(f"Kwargs: {kwargs}")

func("hello", 1, 2, 3, name="Raushan", age=25)
```

---

## 4. Return Values

### Basic Return
```python
def add(a, b):
    return a + b

result = add(3, 5)
print(result)  # 8
```

### Multiple Returns
```python
def get_stats(numbers):
    return min(numbers), max(numbers), sum(numbers)/len(numbers)

minimum, maximum, average = get_stats([1, 2, 3, 4, 5])
print(f"Min: {minimum}, Max: {maximum}, Avg: {average}")
```

### Return None
```python
def greet(name):
    print(f"Hello, {name}!")
    # No return statement, implicitly returns None

result = greet("Raushan")
print(result)  # None
```

---

## 5. Variable Scope

### Local Scope
```python
def my_function():
    x = 10  # Local variable
    print(x)

my_function()  # 10
# print(x)  # ❌ NameError: x is not defined
```

### Global Scope
```python
x = 10  # Global variable

def my_function():
    print(x)  # Can read global

my_function()  # 10
```

### Modifying Global
```python
x = 10

def my_function():
    global x
    x = 20

my_function()
print(x)  # 20
```

### Nonlocal (Nested Functions)
```python
def outer():
    x = 10
    
    def inner():
        nonlocal x
        x = 20
    
    inner()
    print(x)  # 20

outer()
```

---

## 6. Lambda Functions

### Basic Lambda
```python
# Regular function
def add(a, b):
    return a + b

# Lambda equivalent
add = lambda a, b: a + b
print(add(3, 5))  # 8
```

### Lambda with Filter
```python
numbers = [1, 2, 3, 4, 5, 6, 7, 8, 9, 10]

# Filter even numbers
even = list(filter(lambda x: x % 2 == 0, numbers))
print(even)  # [2, 4, 6, 8, 10]

# Filter odd numbers
odd = list(filter(lambda x: x % 2 != 0, numbers))
print(odd)  # [1, 3, 5, 7, 9]
```

### Lambda with Map
```python
numbers = [1, 2, 3, 4, 5]

# Square each number
squared = list(map(lambda x: x**2, numbers))
print(squared)  # [1, 4, 9, 16, 25]
```

### Lambda with Sort
```python
students = [
    {"name": "Raushan", "age": 25},
    {"name": "John", "age": 30},
    {"name": "Sarah", "age": 20}
]

# Sort by age
sorted_students = sorted(students, key=lambda s: s["age"])
print(sorted_students)
```

---

## 7. Higher-Order Functions

### Functions as Arguments
```python
def apply(func, x):
    return func(x)

def square(x):
    return x ** 2

def cube(x):
    return x ** 3

print(apply(square, 5))  # 25
print(apply(cube, 5))    # 125
```

### Functions Returning Functions
```python
def multiplier(factor):
    def multiply(x):
        return x * factor
    return multiply

double = multiplier(2)
triple = multiplier(3)

print(double(5))  # 10
print(triple(5))  # 15
```

### Decorators
```python
def timer(func):
    import time
    def wrapper(*args, **kwargs):
        start = time.time()
        result = func(*args, **kwargs)
        end = time.time()
        print(f"{func.__name__} took {end - start:.4f} seconds")
        return result
    return wrapper

@timer
def slow_function():
    import time
    time.sleep(1)
    return "Done"

slow_function()
```

---

## 8. Recursion

### Basic Recursion
```python
def factorial(n):
    if n == 0:
        return 1
    return n * factorial(n - 1)

print(factorial(5))  # 120
```

### Fibonacci
```python
def fibonacci(n):
    if n <= 1:
        return n
    return fibonacci(n - 1) + fibonacci(n - 2)

for i in range(10):
    print(fibonacci(i), end=" ")
# 0 1 1 2 3 5 8 13 21 34
```

### Tail Recursion
```python
def factorial_tail(n, acc=1):
    if n == 0:
        return acc
    return factorial_tail(n - 1, acc * n)

print(factorial_tail(5))  # 120
```

---

## 9. Real-World Examples

### Example 1: Calculator
```python
def calculator(a, b, operation):
    if operation == "+":
        return a + b
    elif operation == "-":
        return a - b
    elif operation == "*":
        return a * b
    elif operation == "/":
        return a / b if b != 0 else "Error: Division by zero"
    else:
        return "Error: Invalid operation"

print(calculator(10, 5, "+"))  # 15
print(calculator(10, 5, "/"))  # 2.0
```

### Example 2: Data Processor
```python
def process_data(data, operations):
    result = data.copy()
    for op in operations:
        if op["type"] == "filter":
            result = list(filter(op["func"], result))
        elif op["type"] == "map":
            result = list(map(op["func"], result))
    return result

data = [1, 2, 3, 4, 5, 6, 7, 8, 9, 10]
operations = [
    {"type": "filter", "func": lambda x: x % 2 == 0},
    {"type": "map", "func": lambda x: x ** 2}
]

print(process_data(data, operations))  # [4, 16, 36, 64, 100]
```

### Example 3: Memoization
```python
def memoize(func):
    cache = {}
    def wrapper(*args):
        if args not in cache:
            cache[args] = func(*args)
        return cache[args]
    return wrapper

@memoize
def fibonacci(n):
    if n <= 1:
        return n
    return fibonacci(n - 1) + fibonacci(n - 2)

print(fibonacci(100))  # Fast!
```

---

## 10. Exercises

### Exercise 1: Factorial
```python
# Write a function to calculate factorial
def factorial(n):
    # Write your code here
    pass

print(factorial(5))  # 120
```

### Exercise 2: Fibonacci
```python
# Write a function to return nth Fibonacci number
def fibonacci(n):
    # Write your code here
    pass

print(fibonacci(10))  # 55
```

### Exercise 3: Higher-Order Function
```python
# Write a function that applies a list of functions to a value
def apply_all(value, functions):
    # Write your code here
    pass

print(apply_all(5, [lambda x: x*2, lambda x: x+3, lambda x: x**2]))  # 169
```

---

## 11. Interview Questions

### Q1: What is the difference between *args and **kwargs?
**Answer:**
- `*args`: Variable positional arguments (tuple)
- `**kwargs`: Variable keyword arguments (dict)

```python
def func(*args, **kwargs):
    print(args)   # (1, 2, 3)
    print(kwargs)  # {'a': 1, 'b': 2}

func(1, 2, 3, a=1, b=2)
```

### Q2: What is the difference between return and print?
**Answer:**
- `return`: Send value back to caller, can be used
- `print`: Display value, cannot be used

```python
def add(a, b):
    return a + b

result = add(3, 5)  # result = 8

def add(a, b):
    print(a + b)

result = add(3, 5)  # result = None
```

### Q3: What is a lambda function?
**Answer:**
Anonymous function defined with lambda keyword.

```python
# Regular
def square(x):
    return x ** 2

# Lambda
square = lambda x: x ** 2
```

### Q4: What is variable scope?
**Answer:**
- Local: Inside function
- Global: Outside function
- Nonlocal: In enclosing function

```python
x = 10  # Global

def func():
    x = 20  # Local
    print(x)  # 20

func()
print(x)  # 10
```

### Q5: What is recursion?
**Answer:**
Function calling itself.

```python
def factorial(n):
    if n == 0:
        return 1
    return n * factorial(n - 1)
```

---

## 12. Summary

| Feature | Description | Example |
|---------|-------------|---------|
| def | Define function | def func(): |
| return | Return value | return x |
| *args | Variable positional args | def func(*args): |
| **kwargs | Variable keyword args | def func(**kwargs): |
| lambda | Anonymous function | lambda x: x**2 |
| global | Modify global variable | global x |
| nonlocal | Modify enclosing variable | nonlocal x |

---

## Next: Decorators
We'll cover decorator syntax, use cases, and practical examples.

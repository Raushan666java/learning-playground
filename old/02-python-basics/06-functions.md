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

**Interview tip:** Use lambdas for simple one-line operations, not complex logic.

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
Function calling itself. Must have base case to terminate.

```python
def factorial(n):
    if n == 0:
        return 1
    return n * factorial(n - 1)
```

**Interview tip:** Recursion has O(n) space (call stack). For large n, use iteration or memoization.

### Q6: What is the difference between global and nonlocal?
**Answer:**
- `global`: Modify a variable in global scope
- `nonlocal`: Modify a variable in enclosing (non-global) function

```python
# global
x = 10
def change_global():
    global x
    x = 20

# nonlocal
def outer():
    y = 10
    def inner():
        nonlocal y
        y = 20
    inner()
    print(y)  # 20
```

### Q7: What is the default Python recursion limit?
**Answer:** 1000 by default. Can change with `sys.setrecursionlimit()`.

```python
import sys
print(sys.getrecursionlimit())  # 1000
sys.setrecursionlimit(2000)
```

### Q8: What is a closure?
**Answer:** A function that captures variables from its enclosing scope.

```python
def outer(x):
    def inner(y):
        return x + y
    return inner

add5 = outer(5)
print(add5(3))  # 8 (retains x=5)
```

### Q9: What is the difference between pass, continue, and return?
**Answer:**
- `pass`: Do nothing (placeholder)
- `continue`: Skip current iteration
- `return`: Exit function with value

### Q10: How does Python pass arguments — by value or reference?
**Answer:** "Pass by object reference." Mutable objects can be modified in place, immutable are recreated.

```python
def modify_list(lst):
    lst.append(4)  # Modifies original (mutable)

def modify_num(x):
    x = 10  # Reassigned, original unchanged (immutable)

nums = [1, 2, 3]
modify_list(nums)
print(nums)  # [1, 2, 3, 4]
```

### Q11: What is the difference between a function and a method?
**Answer:** A method is a function defined inside a class, called on an instance.

### Q12: What is type hinting in functions?
**Answer:** Annotating parameter and return types for clarity/type checking.

```python
def greet(name: str) -> str:
    return f"Hello, {name}!"
```

### Q13: What is the difference between iterators and generators?
**Answer:** Both produce sequences lazily. Generators use `yield`, iterators use `__next__()`. (Covered in generators chapter.)

### Q14: What happens if a function has multiple return statements?
**Answer:** Only the first one reached is executed; code after it is unreachable.

### Q15: How to make a function accept any number of arguments gracefully?
**Answer:** Use `*args` and `**kwargs` to handle arbitrary positional and keyword arguments.

---

## 12. 50+ Practice Problems

### Easy (15 Problems)
```python
# 1. Function to add two numbers
def add(a, b):
    return a + b

# 2. Function to check even
def is_even(n):
    return n % 2 == 0

# 3. Function to find max of three
def max_of_three(a, b, c):
    return max(a, b, c)

# 4. Function to convert to uppercase
def to_upper(s):
    return s.upper()

# 5. Function to reverse string
def reverse_str(s):
    return s[::-1]

# 6. Function to check palindrome
def is_palindrome(s):
    return s == s[::-1]

# 7. Function for factorial
def factorial(n):
    result = 1
    for i in range(2, n + 1):
        result *= i
    return result

# 8. Function sum of list
def list_sum(lst):
    return sum(lst)

# 9. Function average
def average(lst):
    return sum(lst) / len(lst) if lst else 0

# 10. Function count vowels
def count_vowels(s):
    return sum(1 for c in s.lower() if c in "aeiou")

# 11. Function to find square
def square(x):
    return x ** 2

# 12. Function to check prime
def is_prime(n):
    return n > 1 and all(n % i != 0 for i in range(2, int(n**0.5) + 1))

# 13. Function to calculate nth fibonacci
def fibonacci(n):
    a, b = 0, 1
    for _ in range(n):
        a, b = b, a + b
    return a

# 14. Function to check leap year
def is_leap_year(y):
    return y % 4 == 0 and (y % 100 != 0 or y % 400 == 0)

# 15. Function to compute GCD
def gcd(a, b):
    while b:
        a, b = b, a % b
    return a
```

### Medium (20 Problems)
```python
# 16. Function with default arguments
def greet(name, greeting="Hello"):
    return f"{greeting}, {name}!"

# 17. Function returning multiple values
def min_max(lst):
    return min(lst), max(lst)

# 18. Function with *args
def sum_all(*args):
    return sum(args)

# 19. Function with **kwargs
def describe(**kwargs):
    return ", ".join(f"{k}={v}" for k, v in kwargs.items())

# 20. Recursive sum of digits
def sum_digits(n):
    if n < 10:
        return n
    return n % 10 + sum_digits(n // 10)

# 21. Function as argument
def apply_twice(func, x):
    return func(func(x))

# 22. Curry-like function
def make_adder(x):
    return lambda y: x + y

add5 = make_adder(5)
print(add5(3))  # 8

# 23. Function to count words
def word_count(text):
    return len(text.split())

# 24. Function to find second largest
def second_largest(lst):
    unique = sorted(set(lst))
    return unique[-2] if len(unique) >= 2 else None

# 25. Function to check anagram
def is_anagram(s1, s2):
    return sorted(s1) == sorted(s2)

# 26. Memoized fibonacci
def memo_fib(n, memo=None):
    if memo is None:
        memo = {}
    if n in memo:
        return memo[n]
    if n <= 1:
        return n
    memo[n] = memo_fib(n - 1, memo) + memo_fib(n - 2, memo)
    return memo[n]

# 27. Function to flatten list
def flatten(lst, result=None):
    if result is None:
        result = []
    for item in lst:
        if isinstance(item, list):
            flatten(item, result)
        else:
            result.append(item)
    return result

# 28. Function returning closure
def counter():
    count = 0
    def increment():
        nonlocal count
        count += 1
        return count
    return increment

# 29. Function with keyword-only
def func(a, b, *, c, d):
    return a + b + c + d

print(func(1, 2, c=3, d=4))  # 10

# 30. Function to check valid email
def valid_email(email):
    return "@" in email and "." in email

# 31. Function to merge dicts
def merge_dicts(*dicts):
    result = {}
    for d in dicts:
        result.update(d)
    return result

# 32. Function to rotate list
def rotate(lst, k):
    k %= len(lst)
    return lst[-k:] + lst[:-k]

# 33. Function to find duplicates
def find_duplicates(lst):
    from collections import Counter
    return [k for k, v in Counter(lst).items() if v > 1]

# 34. Function to implement pow
def my_pow(base, exp):
    if exp == 0:
        return 1
    if exp < 0:
        return 1 / my_pow(base, -exp)
    if exp % 2 == 0:
        half = my_pow(base, exp // 2)
        return half * half
    return base * my_pow(base, exp - 1)

# 35. Function to sort by custom key
def sort_by_length(words):
    return sorted(words, key=len)
```

### Hard (15 Problems)
```python
# 36. Decorator to cache results
def cache(func):
    memo = {}
    def wrapper(*args):
        if args not in memo:
            memo[args] = func(*args)
        return memo[args]
    return wrapper

# 37. Function to check balanced brackets
def is_balanced(s):
    stack = []
    pairs = {")": "(", "}": "{", "]": "["}
    for c in s:
        if c in "({[":
            stack.append(c)
        elif c in ")}]":
            if not stack or stack.pop() != pairs[c]:
                return False
    return not stack

# 38. Function for edit distance (DP)
def edit_distance(s1, s2):
    m, n = len(s1), len(s2)
    dp = [[0] * (n + 1) for _ in range(m + 1)]
    for i in range(m + 1):
        dp[i][0] = i
    for j in range(n + 1):
        dp[0][j] = j
    for i in range(1, m + 1):
        for j in range(1, n + 1):
            if s1[i-1] == s2[j-1]:
                dp[i][j] = dp[i-1][j-1]
            else:
                dp[i][j] = 1 + min(dp[i-1][j], dp[i][j-1], dp[i-1][j-1])
    return dp[m][n]

# 39. Function generator for infinite sequence
def infinite_even():
    n = 0
    while True:
        yield n
        n += 2

# 40. Function implementing map without built-in
def my_map(func, iterable):
    return [func(x) for x in iterable]

# 41. Function implementing filter without built-in
def my_filter(func, iterable):
    return [x for x in iterable if func(x)]

# 42. Function to compute LCS
def lcs(s1, s2):
    m, n = len(s1), len(s2)
    dp = [[0] * (n + 1) for _ in range(m + 1)]
    for i in range(1, m + 1):
        for j in range(1, n + 1):
            if s1[i-1] == s2[j-1]:
                dp[i][j] = dp[i-1][j-1] + 1
            else:
                dp[i][j] = max(dp[i-1][j], dp[i][j-1])
    return dp[m][n]

# 43. Function as decorator factory
def repeat(n):
    def decorator(func):
        def wrapper(*args, **kwargs):
            results = []
            for _ in range(n):
                results.append(func(*args, **kwargs))
            return results
        return wrapper
    return decorator

# 44. Function to solve quadratic
def solve_quadratic(a, b, c):
    import math
    disc = b**2 - 4*a*c
    if disc < 0:
        return None
    sq = math.sqrt(disc)
    return ((-b + sq) / (2*a), (-b - sq) / (2*a))

# 45. Function to check if number is Armstrong
def is_armstrong(n):
    digits = str(n)
    return n == sum(int(d) ** len(digits) for d in digits)

# 46. Function to convert to binary recursively
def to_binary(n):
    if n <= 1:
        return str(n)
    return to_binary(n // 2) + str(n % 2)

# 47. Function to find all subsets
def subsets(lst):
    result = [[]]
    for item in lst:
        result += [sub + [item] for sub in result]
    return result

# 48. Function to compute permutations
def permutations(lst):
    if len(lst) <= 1:
        return [lst]
    result = []
    for i, item in enumerate(lst):
        for perm in permutations(lst[:i] + lst[i+1:]):
            result.append([item] + perm)
    return result

# 49. Function implementing reduce
def my_reduce(func, iterable, initial=None):
    it = iter(iterable)
    if initial is None:
        acc = next(it)
    else:
        acc = initial
    for item in it:
        acc = func(acc, item)
    return acc

# 50. Function for binary search recursively
def binary_search(arr, target, low=0, high=None):
    if high is None:
        high = len(arr) - 1
    if low > high:
        return -1
    mid = (low + high) // 2
    if arr[mid] == target:
        return mid
    elif arr[mid] < target:
        return binary_search(arr, target, mid + 1, high)
    else:
        return binary_search(arr, target, low, mid - 1)
```

---

## 13. Common Mistakes to Avoid

```python
# ❌ Mistake 1: Mutable default argument
def func(lst=[]):  # Bad!
    lst.append(1)
    return lst

# ✅ Correct
def func(lst=None):
    if lst is None:
        lst = []
    lst.append(1)
    return lst

# ❌ Mistake 2: Using global unnecessarily
def func():
    global x  # Avoid unless needed
    x = 10

# ✅ Prefer passing/returning
def func(x):
    return x + 10

# ❌ Mistake 3: Too deep recursion (stack overflow)
# fibonacci naive for n=50 crashes

# ✅ Use memoization

# ❌ Mistake 4: Changing mutable argument unintentionally
def process(data):
    data[0] = 99  # Modifies original!
    
# ✅ Copy first
def process(data):
    data = data.copy()
    data[0] = 99

# ❌ Mistake 5: Not handling exceptions
def divide(a, b):
    return a / b  # Crash if b=0

# ✅ Handle
def divide(a, b):
    return a / b if b != 0 else None
```

---

## 14. Quick Reference Card

```python
# Basic
def func(param, default=0):
    return param + default

# Variadic
def func(*args, **kwargs): ...

# Parameters order
def func(pos, *args, kw=0, **kwargs): ...

# Lambda
f = lambda x: x * 2

# Docs
def func():
    """Function docstring"""
    ...

# Scope
global   # Modify global
nonlocal # Modify enclosing

# Higher-order
map(func, iterable)
filter(func, iterable)
sorted(iterable, key=func)
reduce(func, iterable)
functools.partial(func, arg)
```

---

## 15. Time Complexity Cheat Sheet

```
Operation                     Complexity
──────────────────────────────────────────
Function call                 O(1) overhead
Lambda                        O(1) creation
Recursion (naive)             O(branches^n)
Recursion (memoized)          O(n)
map/filter/filter             O(n)
sorted(key=func)              O(n log n) + O(n*k*func)
```

---

## 16. Summary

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

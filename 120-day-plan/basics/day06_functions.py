# Day 6: Functions - Reusable Code

## What You'll Learn Today
1. Creating functions
2. Parameters and arguments
3. Return values
4. Default parameters
5. *args and **kwargs
6. Lambda functions
7. Scope
8. Practice problems

---

## 1. Creating Functions

Functions are reusable blocks of code.

```python
# Function definition
def greet():
    print("Hello!")
    print("Welcome to Python")

# Call the function
greet()
```

Output:
```
Hello!
Welcome to Python
```

### Function naming:
```python
# Good names (descriptive)
def calculate_average():
def send_email():
def process_payment():

# Bad names (not descriptive)
def calc():
def do_stuff():
def f():
```

---

## 2. Parameters and Arguments

Parameters are variables in function definition.
Arguments are values passed when calling.

```python
# Parameter: name
def greet(name):
    print(f"Hello, {name}!")

# Arguments: "Raushan", "Priya"
greet("Raushan")
greet("Priya")
```

Output:
```
Hello, Raushan!
Hello, Priya!
```

### Multiple parameters:
```python
def add(a, b):
    print(a + b)

add(5, 3)  # 8
add(10, 20)  # 30
```

---

## 3. Return Values

Functions can send back values.

```python
def add(a, b):
    return a + b

result = add(5, 3)
print(result)  # 8
```

### Return multiple values:
```python
def get_info():
    return "Raushan", 25, "Bihar"

name, age, city = get_info()
print(name)  # Raushan
print(age)   # 25
print(city)  # Bihar
```

### Early return:
```python
def check_age(age):
    if age < 0:
        return "Invalid age"
    
    if age < 18:
        return "Minor"
    else:
        return "Adult"

print(check_age(25))  # Adult
print(check_age(-5))  # Invalid age
```

---

## 4. Default Parameters

Give parameters default values.

```python
def greet(name, greeting="Hello"):
    print(f"{greeting}, {name}!")

greet("Raushan")           # Hello, Raushan!
greet("Raushan", "Hi")     # Hi, Raushan!
greet("Raushan", "Good morning")  # Good morning, Raushan!
```

### Default must be at end:
```python
# CORRECT
def greet(name, greeting="Hello"):
    pass

# WRONG
def greet(greeting="Hello", name):
    pass
```

---

## 5. *args and **kwargs

### *args: Variable number of arguments
```python
def add_all(*args):
    total = 0
    for num in args:
        total += num
    return total

print(add_all(1, 2, 3))      # 6
print(add_all(1, 2, 3, 4, 5))  # 15
```

### **kwargs: Variable number of keyword arguments
```python
def print_info(**kwargs):
    for key, value in kwargs.items():
        print(f"{key}: {value}")

print_info(name="Raushan", age=25, city="Bihar")
```

Output:
```
name: Raushan
age: 25
city: Bihar
```

### Both together:
```python
def func(*args, **kwargs):
    print("Args:", args)
    print("Kwargs:", kwargs)

func(1, 2, 3, name="Raushan", age=25)
```

Output:
```
Args: (1, 2, 3)
Kwargs: {'name': 'Raushan', 'age': 25}
```

---

## 6. Lambda Functions

One-line anonymous functions.

### Basic syntax:
```python
function_name = lambda parameters: expression
```

### Example:
```python
# Regular function
def add(a, b):
    return a + b

# Lambda function
add_lambda = lambda a, b: a + b

print(add(5, 3))       # 8
print(add_lambda(5, 3))  # 8
```

### When to use lambdas:
```python
# With map()
numbers = [1, 2, 3, 4, 5]
squared = list(map(lambda x: x**2, numbers))
print(squared)  # [1, 4, 9, 16, 25]

# With filter()
numbers = [1, 2, 3, 4, 5, 6]
evens = list(filter(lambda x: x % 2 == 0, numbers))
print(evens)  # [2, 4, 6]

# With sorted()
students = [("Alice", 85), ("Bob", 92), ("Charlie", 78)]
sorted_students = sorted(students, key=lambda x: x[1], reverse=True)
print(sorted_students)
# [('Bob', 92), ('Alice', 85), ('Charlie', 78)]
```

---

## 7. Scope

Where variables can be accessed.

### Local scope (inside function):
```python
def my_func():
    x = 10  # Local variable
    print(x)

my_func()  # 10
print(x)   # ERROR! x doesn't exist here
```

### Global scope (outside function):
```python
x = 10  # Global variable

def my_func():
    print(x)  # Can access global

my_func()  # 10
print(x)   # 10
```

### Modify global:
```python
x = 10

def my_func():
    global x  # Declare as global
    x = 20

my_func()
print(x)  # 20
```

---

## 8. Practice Problems

### Problem 1: Calculate Average
```python
def calculate_average(numbers):
    if not numbers:
        return 0
    return sum(numbers) / len(numbers)

print(calculate_average([10, 20, 30]))  # 20.0
print(calculate_average([]))  # 0
```

### Problem 2: Check Prime
```python
def is_prime(num):
    if num < 2:
        return False
    for i in range(2, int(num**0.5) + 1):
        if num % i == 0:
            return False
    return True

print(is_prime(7))   # True
print(is_prime(10))  # False
```

### Problem 3: Factorial
```python
def factorial(n):
    if n == 0 or n == 1:
        return 1
    return n * factorial(n - 1)

print(factorial(5))  # 120
print(factorial(10))  # 3628800
```

### Problem 4: Fibonacci
```python
def fibonacci(n):
    if n <= 1:
        return n
    return fibonacci(n-1) + fibonacci(n-2)

for i in range(10):
    print(fibonacci(i), end=" ")
# 0 1 1 2 3 5 8 13 21 34
```

### Problem 5: Password Validator
```python
def validate_password(password):
    if len(password) < 8:
        return False, "Too short"
    if not any(c.isupper() for c in password):
        return False, "No uppercase"
    if not any(c.islower() for c in password):
        return False, "No lowercase"
    if not any(c.isdigit() for c in password):
        return False, "No digit"
    return True, "Valid"

valid, message = validate_password("Password123")
print(f"{valid}: {message}")  # True: Valid
```

### Problem 6: Caesar Cipher
```python
def caesar_cipher(text, shift):
    result = ""
    for char in text:
        if char.isalpha():
            ascii_offset = ord('A') if char.isupper() else ord('a')
            shifted = (ord(char) - ascii_offset + shift) % 26
            result += chr(shifted + ascii_offset)
        else:
            result += char
    return result

print(caesar_cipher("Hello World", 3))  # "Khoor Zruog"
print(caesar_cipher("Khoor Zruog", -3))  # "Hello World"
```

### Problem 7: Debtor Calculator
```python
def calculate_emi(principal, rate, tenure):
    rate = rate / 12 / 100
    emi = principal * rate * (1 + rate)**tenure / ((1 + rate)**tenure - 1)
    return round(emi, 2)

print(calculate_emi(1000000, 8.5, 240))  # 8678.23
```

### Problem 8: Find Common Elements
```python
def find_common(*lists):
    result = set(lists[0])
    for lst in lists[1:]:
        result = result & set(lst)
    return list(result)

print(find_common([1, 2, 3], [2, 3, 4], [3, 4, 5]))
# [3]
```

---

## Summary

| Concept | Syntax | Example |
|---------|--------|---------|
| Function | `def name():` | `def greet():` |
| Parameters | `def name(param):` | `def greet(name):` |
| Return | `return value` | `return a + b` |
| Default | `param=value` | `greeting="Hello"` |
| *args | `*args` | `def add(*args):` |
| **kwargs | `**kwargs` | `def info(**kwargs):` |
| Lambda | `lambda x: x+1` | `square = lambda x: x**2` |
| Scope | Local vs Global | `global x` |

---

## What You Learned Today

1. ✅ Functions are reusable code blocks
2. ✅ Parameters make functions flexible
3. ✅ Return sends values back
4. ✅ Default parameters have fallback values
5. ✅ *args accepts multiple arguments
6. ✅ **kwargs accepts multiple keyword arguments
7. ✅ Lambda is one-line function
8. ✅ Scope determines where variables exist
9. ✅ Practice problems

---

## Tomorrow (Day 7)

**File Handling & Modules**
- Reading files
- Writing files
- Working with JSON
- Importing modules
- Creating modules
- Practice problems

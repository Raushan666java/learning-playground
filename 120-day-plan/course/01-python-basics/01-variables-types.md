# Python Variables & Data Types

---

## Learning Objectives
- Understand what variables are and how to use them
- Know all Python data types
- Master type conversion
- Learn variable naming rules
- Practice with real examples

---

## 1. What is a Variable?

A variable is a named container that stores data in memory.

Think of it like a labeled box:
```
┌─────────────┐
│  name = "Raushan"  │
└─────────────┘
┌─────────────┐
│  age = 25         │
└─────────────┘
```

### Basic Example
```python
name = "Raushan"      # str (string)
age = 25              # int (integer)
height = 5.9          # float (decimal)
is_student = True     # bool (boolean)

print(type(name))     # <class 'str'>
print(type(age))      # <class 'int'>
print(type(height))   # <class 'float'>
print(type(is_student))  # <class 'bool'>
```

---

## 2. Python Data Types

### Primary Types
```python
# String (str) - Text
name = "Raushan"
message = 'Hello World'
multi_line = """This is
a multi-line string"""

# Integer (int) - Whole numbers
age = 25
negative = -10
large = 1_000_000  # Underscore for readability

# Float (decimal) - Decimal numbers
price = 99.99
pi = 3.14159
scientific = 1.5e10  # 1.5 × 10^10

# Boolean (bool) - True/False
is_active = True
is_deleted = False
```

### Special Types
```python
# NoneType - No value
result = None
print(type(result))  # <class 'NoneType'>

# Complex numbers
complex_num = 3 + 4j
print(type(complex_num))  # <class 'complex'>
```

---

## 3. Variable Naming Rules

### Valid Names
```python
# Rules: Letters, numbers, underscore
# Must start with letter or underscore

user_name = "Raushan"      # ✅
user2 = "Raushan"          # ✅
_private = "Raushan"       # ✅
MAX_SIZE = 100             # ✅ (convention for constants)
```

### Invalid Names
```python
# 2user = "Raushan"       # ❌ Cannot start with number
# user-name = "Raushan"   # ❌ Cannot use hyphen
# user name = "Raushan"   # ❌ Cannot use space
# class = "Raushan"       # ❌ Cannot use reserved words
# my-var = "Raushan"      # ❌ Cannot use hyphen
```

### Naming Conventions
```python
# snake_case (Python convention)
user_name = "Raushan"
total_amount = 100

# camelCase (avoid in Python)
userName = "Raushan"  # ❌ Not Pythonic

# PascalCase for classes
class UserManager:
    pass

# UPPER_CASE for constants
MAX_RETRIES = 3
API_KEY = "secret"
```

---

## 4. Type Conversion

### Explicit Conversion
```python
# String to Integer
age_str = "25"
age_int = int(age_str)
print(age_int + 5)  # 30

# Integer to String
age = 25
age_str = str(age)
print(age_str + " years old")  # "25 years old"

# String to Float
price_str = "99.99"
price_float = float(price_str)
print(price_float * 2)  # 199.98

# Float to Integer (truncates decimal)
x = 9.9
x_int = int(x)  # 9 (not 10!)
print(x_int)  # 9

# Integer to Float
y = 10
y_float = float(y)
print(y_float)  # 10.0
```

### Important: Conversion Errors
```python
# This will crash
# int("hello")  # ValueError: invalid literal

# This will crash
# int("25.5")   # ValueError: invalid literal

# Correct way
int(float("25.5"))  # 25

# Check before converting
def safe_int(value):
    try:
        return int(value)
    except ValueError:
        return None
```

---

## 5. Multiple Assignment

```python
# Same value to multiple variables
x = y = z = 0
print(x, y, z)  # 0 0 0

# Different values
a, b, c = 1, 2, 3
print(a, b, c)  # 1 2 3

# Swap variables
a, b = b, a
print(a, b)  # 2 1

# Unpack list
numbers = [1, 2, 3]
x, y, z = numbers
print(x, y, z)  # 1 2 3

# Unpack string
first, second, third = "abc"
print(first, second, third)  # a b c
```

---

## 6. Type Checking

```python
x = 10

# Check type
print(type(x))           # <class 'int'>
print(type(x) == int)    # True

# isinstance (preferred)
print(isinstance(x, int))    # True
print(isinstance(x, (int, float)))  # True (check multiple types)

# Common use case
def process_value(value):
    if isinstance(value, int):
        return value * 2
    elif isinstance(value, str):
        return value.upper()
    else:
        return None
```

---

## 7. Mutable vs Immutable

### Immutable (Cannot change after creation)
```python
# Strings are immutable
name = "Raushan"
# name[0] = "r"  # ❌ TypeError

# Create new string instead
name = "r" + name[1:]  # "raushan"

# Integers, floats, booleans are immutable
x = 10
y = x  # y points to same object
x = 20  # x now points to new object
print(y)  # 10 (unchanged)
```

### Mutable (Can change after creation)
```python
# Lists are mutable
numbers = [1, 2, 3]
numbers[0] = 10  # ✅ Works
print(numbers)  # [10, 2, 3]

# Dictionaries are mutable
person = {"name": "Raushan"}
person["name"] = "John"  # ✅ Works
```

---

## 8. Memory Management

```python
# Python automatically manages memory
a = 1000
b = 1000
print(a is b)  # False (different objects)

# Small integers are cached
a = 256
b = 256
print(a is b)  # True (same object)

# Check memory address
print(id(a))
print(id(b))
```

---

## 9. Real-World Examples

### Example 1: User Profile
```python
# User data
user_name = "Raushan"
user_age = 25
user_height = 5.9
is_premium = True
balance = 1500.75

# Display
print(f"Name: {user_name}")
print(f"Age: {user_age}")
print(f"Height: {user_height} ft")
print(f"Premium: {is_premium}")
print(f"Balance: ${balance:.2f}")
```

### Example 2: Product Information
```python
product_name = "Laptop"
price = 999.99
quantity = 5
is_available = True

total = price * quantity
print(f"{product_name}: ${price} x {quantity} = ${total}")
```

### Example 3: Temperature Converter
```python
celsius = 25
fahrenheit = (celsius * 9/5) + 32
print(f"{celsius}°C = {fahrenheit}°F")
```

---

## 10. Exercises

### Exercise 1: Basic Variables
```python
# Create variables for:
# - Your name (string)
# - Your age (integer)
# - Your height in feet (float)
# - Whether you are a student (boolean)

# Write your code here
```

### Exercise 2: Type Conversion
```python
# Convert "100" to integer and add 50
# Convert 3.14 to string
# Convert "True" to boolean

# Write your code here
```

### Exercise 3: Temperature Converter
```python
# Create a variable for temperature in Celsius
# Convert it to Fahrenheit
# Print the result

# Write your code here
```

### Exercise 4: Swap Variables
```python
# Swap two variables without using a temp variable
a = 10
b = 20

# Write your code here
```

---

## 11. Interview Questions

### Q1: What are mutable and immutable types?
**Answer:**
- **Mutable:** Can be changed after creation (list, dict, set)
- **Immutable:** Cannot be changed after creation (str, int, float, tuple, bool)

```python
# Immutable example
s = "hello"
# s[0] = "H"  # ❌ TypeError

# Mutable example
lst = [1, 2, 3]
lst[0] = 10  # ✅ Works
```

### Q2: What is the difference between `is` and `==`?
**Answer:**
- `==` checks if values are equal
- `is` checks if they are the same object in memory

```python
a = [1, 2, 3]
b = [1, 2, 3]
c = a

print(a == b)  # True (same value)
print(a is b)  # False (different objects)
print(a is c)  # True (same object)
```

### Q3: What are Python's built-in data types?
**Answer:**
- **Numeric:** int, float, complex
- **Sequence:** str, list, tuple, range
- **Mapping:** dict
- **Set:** set, frozenset
- **Boolean:** bool
- **Binary:** bytes, bytearray, memoryview
- **None:** NoneType

### Q4: Why are strings immutable in Python?
**Answer:**
- Strings are used as dictionary keys
- Immutable objects are thread-safe
- Can be hashed
- Memory optimization (string interning)

### Q5: What is type casting?
**Answer:**
Converting one data type to another.

```python
x = "10"
y = int(x)  # Type casting from str to int
```

---

## 12. Summary

| Type | Example | Mutable | Use Case |
|------|---------|---------|----------|
| str | "hello" | ❌ | Text |
| int | 100 | ❌ | Whole numbers |
| float | 3.14 | ❌ | Decimal numbers |
| bool | True | ❌ | True/False |
| list | [1, 2, 3] | ✅ | Ordered collection |
| dict | {"a": 1} | ✅ | Key-value pairs |
| tuple | (1, 2, 3) | ❌ | Ordered, immutable |
| set | {1, 2, 3} | ✅ | Unique values |

---

## Next: Strings
We'll cover string operations, formatting, and methods.

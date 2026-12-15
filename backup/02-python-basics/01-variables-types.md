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

## 11. Interview Questions (15+ Questions)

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

**Real-world analogy:** Immutable = Locked box (can't change contents)
Mutable = Open box (can change contents)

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

**Interview tip:** Always use `==` for value comparison, `is` for None checks.

### Q3: What are Python's built-in data types?
**Answer:**
- **Numeric:** int, float, complex
- **Sequence:** str, list, tuple, range
- **Mapping:** dict
- **Set:** set, frozenset
- **Boolean:** bool
- **Binary:** bytes, bytearray, memoryview
- **None:** NoneType

**Memory diagram:**
```
str → Immutable, hashable
list → Mutable, not hashable
dict → Mutable, keys must be hashable
```

### Q4: Why are strings immutable in Python?
**Answer:**
- Strings are used as dictionary keys
- Immutable objects are thread-safe
- Can be hashed
- Memory optimization (string interning)

**Real-world analogy:** Strings are like numbers - you can't change "5" to "6", you create a new number.

### Q5: What is type casting?
**Answer:**
Converting one data type to another.

```python
x = "10"
y = int(x)  # Type casting from str to int

# Safe type casting
def safe_int(value):
    try:
        return int(value)
    except ValueError:
        return None
```

### Q6: What is variable shadowing?
**Answer:**
When a variable in inner scope has same name as outer scope.

```python
x = 10  # Global

def func():
    x = 20  # Local (shadows global)
    print(x)  # 20

func()
print(x)  # 10 (global unchanged)
```

**Interview tip:** Avoid shadowing - it causes bugs.

### Q7: What is garbage collection in Python?
**Answer:**
Automatic memory management using reference counting and generational GC.

```python
import gc

# Reference counting
a = [1, 2, 3]  # refcount = 1
b = a           # refcount = 2
del b           # refcount = 1
del a           # refcount = 0, collected
```

### Q8: What is the difference between `id()` and `type()`?
**Answer:**
- `id()` returns memory address (unique identifier)
- `type()` returns data type

```python
x = 10
print(id(x))    # Memory address
print(type(x))  # <class 'int'>
```

### Q9: What is type hinting in Python?
**Answer:**
Optional annotations for type checking.

```python
def greet(name: str) -> str:
    return f"Hello, {name}"

# Python 3.9+ syntax
def process(items: list[int]) -> dict[str, int]:
    return {"count": len(items)}
```

### Q10: What is the difference between `list` and `tuple`?
**Answer:**
- `list` is mutable, `tuple` is immutable
- `list` is slower, `tuple` is faster
- `list` can't be dictionary key, `tuple` can

```python
# Tuple as dictionary key
locations = {(40.7128, -74.0060): "New York"}

# List can't be dictionary key
# locations = {[40.7128, -74.0060]: "New York"}  # ❌ TypeError
```

### Q11: What is the difference between `deepcopy` and `copy`?
**Answer:**
- `copy` creates shallow copy (references)
- `deepcopy` creates deep copy (independent)

```python
import copy

original = [[1, 2], [3, 4]]
shallow = copy.copy(original)
deep = copy.deepcopy(original)

original[0][0] = 99
print(shallow)  # [[99, 2], [3, 4]] (affected)
print(deep)     # [[1, 2], [3, 4]] (independent)
```

### Q12: What is interning in Python?
**Answer:**
Caching small integers and strings for performance.

```python
# Small integers are cached (-5 to 256)
a = 256
b = 256
print(a is b)  # True (same object)

a = 257
b = 257
print(a is b)  # False (different objects)
```

### Q13: What is the difference between `range()` and `xrange()`?
**Answer:**
- `range()` returns list in Python 2, iterator in Python 3
- `xrange()` returns iterator in Python 2 (removed in Python 3)

```python
# Python 3
r = range(10)  # Returns range object (lazy)
print(type(r))  # <class 'range'>
```

### Q14: What is the difference between `__str__` and `__repr__`?
**Answer:**
- `__str__` is for user-readable output
- `__repr__` is for developer/debugging output

```python
class Point:
    def __init__(self, x, y):
        self.x = x
        self.y = y
    
    def __str__(self):
        return f"({self.x}, {self.y})"
    
    def __repr__(self):
        return f"Point({self.x}, {self.y})"

p = Point(1, 2)
print(str(p))   # (1, 2)
print(repr(p))  # Point(1, 2)
```

### Q15: What are *args and **kwargs?
**Answer:**
- `*args` passes variable number of positional arguments
- `**kwargs` passes variable number of keyword arguments

```python
def func(*args, **kwargs):
    print(args)   # Tuple of positional arguments
    print(kwargs) # Dictionary of keyword arguments

func(1, 2, 3, name="John", age=25)
# (1, 2, 3)
# {'name': 'John', 'age': 25}
```

### Q16: What is the difference between `raise` and `assert`?
**Answer:**
- `raise` throws exception explicitly
- `assert` checks condition, raises AssertionError if false

```python
# raise
def divide(a, b):
    if b == 0:
        raise ValueError("Cannot divide by zero")
    return a / b

# assert
def set_age(age):
    assert age >= 0, "Age cannot be negative"
    self.age = age
```

### Q17: What is the difference between `isinstance()` and `type()`?
**Answer:**
- `isinstance()` checks inheritance (preferred)
- `type()` checks exact type

```python
class Animal:
    pass

class Dog(Animal):
    pass

d = Dog()

print(isinstance(d, Dog))      # True
print(isinstance(d, Animal))   # True (inheritance)
print(type(d) == Dog)          # True
print(type(d) == Animal)       # False (exact type)
```

---

## 12. 50+ Practice Problems

### Easy (15 Problems)
```python
# 1. Create variables and print them
name = "Raushan"
age = 25
print(f"Name: {name}, Age: {age}")

# 2. Swap two numbers
a, b = 10, 20
a, b = b, a
print(f"a={a}, b={b}")

# 3. Convert temperature
celsius = 25
fahrenheit = (celsius * 9/5) + 32
print(f"{celsius}°C = {fahrenheit}°F")

# 4. Calculate area of circle
import math
radius = 5
area = math.pi * radius ** 2
print(f"Area = {area:.2f}")

# 5. Type checking
x = 10
print(type(x))
print(isinstance(x, int))

# 6. Multiple assignment
a, b, c = 1, 2, 3
print(a + b + c)

# 7. String to int
num_str = "100"
num = int(num_str)
print(num + 50)

# 8. Int to string
num = 100
num_str = str(num)
print(num_str + " is a number")

# 9. Check even/odd
n = 7
print("Even" if n % 2 == 0 else "Odd")

# 10. Simple calculator
x, y = 10, 5
print(f"Add: {x + y}")
print(f"Sub: {x - y}")
print(f"Mul: {x * y}")
print(f"Div: {x / y}")

# 11. Find maximum
a, b, c = 10, 20, 15
print(max(a, b, c))

# 12. Find minimum
print(min(a, b, c))

# 13. Absolute value
x = -10
print(abs(x))

# 14. Power calculation
print(2 ** 10)

# 15. Modulo operation
print(10 % 3)
```

### Medium (20 Problems)
```python
# 16. Check if number is positive/negative/zero
num = -5
if num > 0:
    print("Positive")
elif num < 0:
    print("Negative")
else:
    print("Zero")

# 17. Find largest of three numbers
a, b, c = 10, 20, 15
if a >= b and a >= c:
    print(f"Largest: {a}")
elif b >= a and b >= c:
    print(f"Largest: {b}")
else:
    print(f"Largest: {c}")

# 18. Check if string is empty
s = ""
if not s:
    print("String is empty")

# 19. Count vowels
s = "Hello World"
vowels = sum(1 for c in s.lower() if c in 'aeiou')
print(f"Vowels: {vowels}")

# 20. Reverse a number
num = 12345
reversed_num = int(str(num)[::-1])
print(f"Reversed: {reversed_num}")

# 21. Check palindrome
num = 121
if str(num) == str(num)[::-1]:
    print("Palindrome")

# 22. Factorial
n = 5
factorial = 1
for i in range(1, n + 1):
    factorial *= i
print(f"Factorial of {n} = {factorial}")

# 23. Fibonacci series
n = 10
a, b = 0, 1
for _ in range(n):
    print(a, end=" ")
    a, b = b, a + b
print()

# 24. Check prime
n = 17
is_prime = n > 1 and all(n % i != 0 for i in range(2, int(n**0.5) + 1))
print(f"{n} is prime: {is_prime}")

# 25. GCD of two numbers
import math
a, b = 12, 18
print(f"GCD: {math.gcd(a, b)}")

# 26. LCM of two numbers
a, b = 12, 18
lcm = abs(a * b) // math.gcd(a, b)
print(f"LCM: {lcm}")

# 27. Check if number is power of 2
n = 16
print(f"{n} is power of 2: {n > 0 and (n & (n - 1)) == 0}")

# 28. Sum of digits
n = 12345
digit_sum = sum(int(d) for d in str(n))
print(f"Sum of digits: {digit_sum}")

# 29. Check if string is alphanumeric
s = "Hello123"
print(f"Is alphanumeric: {s.isalnum()}")

# 30. Check if string is digit
s = "12345"
print(f"Is digit: {s.isdigit()}")

# 31. Count words
s = "Hello World Python"
word_count = len(s.split())
print(f"Word count: {word_count}")

# 32. Check if number is Armstrong
n = 153
if n == sum(int(d) ** len(str(n)) for d in str(n)):
    print(f"{n} is Armstrong")

# 33. Convert to binary
n = 10
print(f"Binary: {bin(n)}")

# 34. Convert to octal
print(f"Octal: {oct(n)}")

# 35. Convert to hexadecimal
print(f"Hex: {hex(n)}")
```

### Hard (15 Problems)
```python
# 36. Check if two strings are anagrams
s1, s2 = "listen", "silent"
print(f"Anagrams: {sorted(s1.lower()) == sorted(s2.lower())}")

# 37. Find duplicates in list
lst = [1, 2, 3, 2, 4, 3, 5]
duplicates = [x for x in lst if lst.count(x) > 1]
print(f"Duplicates: {set(duplicates)}")

# 38. Matrix transpose
matrix = [[1, 2, 3], [4, 5, 6]]
transposed = list(zip(*matrix))
print(f"Transposed: {transposed}")

# 39. Flatten nested list
nested = [[1, 2], [3, 4], [5, 6]]
flat = [item for sublist in nested for item in sublist]
print(f"Flattened: {flat}")

# 40. Remove duplicates preserving order
lst = [1, 2, 2, 3, 4, 4, 5]
seen = set()
unique = [x for x in lst if not (x in seen or seen.add(x))]
print(f"Unique: {unique}")

# 41. Find missing number
lst = [1, 2, 4, 5, 6]
n = 6
missing = n * (n + 1) // 2 - sum(lst)
print(f"Missing: {missing}")

# 42. Check if number is perfect
n = 28
divisors = [i for i in range(1, n) if n % i == 0]
print(f"{n} is perfect: {sum(divisors) == n}")

# 43. Find second largest
lst = [10, 20, 4, 45, 99]
unique = sorted(set(lst), reverse=True)
print(f"Second largest: {unique[1]}")

# 44. Merge sorted lists
l1, l2 = [1, 3, 5], [2, 4, 6]
merged = sorted(l1 + l2)
print(f"Merged: {merged}")

# 45. Find intersection
s1, s2 = {1, 2, 3, 4}, {3, 4, 5, 6}
print(f"Intersection: {s1 & s2}")

# 46. Find union
print(f"Union: {s1 | s2}")

# 47. Find difference
print(f"Difference: {s1 - s2}")

# 48. Check if string is rotation
s1, s2 = "abcde", "cdeab"
print(f"Rotation: {len(s1) == len(s2) and s2 in s1 + s1}")

# 49. Find all pairs that sum to target
lst = [1, 2, 3, 4, 5, 6]
target = 7
pairs = [(a, b) for i, a in enumerate(lst) for b in lst[i+1:] if a + b == target]
print(f"Pairs: {pairs}")

# 50. Matrix multiplication
def mat_mult(A, B):
    return [[sum(a * b for a, b in zip(A_row, B_col)) 
             for B_col in zip(*B)] for A_row in A]

A = [[1, 2], [3, 4]]
B = [[5, 6], [7, 8]]
print(f"Product: {mat_mult(A, B)}")
```

---

## 13. Common Mistakes to Avoid

```python
# ❌ Mistake 1: Mutable default argument
def func(lst=[]):  # Bad!
    lst.append(1)
    return lst

# ✅ Correct
def func(lst=None):  # Good!
    if lst is None:
        lst = []
    lst.append(1)
    return lst

# ❌ Mistake 2: Using 'is' for value comparison
x = 257
y = 257
print(x is y)  # False (may vary)

# ✅ Correct
print(x == y)  # True

# ❌ Mistake 3: Not handling exceptions
# int("hello")  # ValueError

# ✅ Correct
try:
    val = int("hello")
except ValueError:
    val = None

# ❌ Mistake 4: Shadowing built-in names
list = [1, 2, 3]  # Bad! Shadows list()

# ✅ Correct
my_list = [1, 2, 3]

# ❌ Mistake 5: Not using context managers
f = open("file.txt")
data = f.read()
f.close()  # May not execute if error occurs

# ✅ Correct
with open("file.txt") as f:
    data = f.read()
```

---

## 14. Time Complexity Cheat Sheet

```
Operation                     Complexity
──────────────────────────────────────────
List append                   O(1)
List insert at index          O(n)
List remove                   O(n)
List access by index          O(1)
List search                   O(n)
Dict access                   O(1)
Dict insert                   O(1)
Dict delete                   O(1)
Set add                       O(1)
Set remove                    O(1)
Set membership                O(1)
String concatenation          O(n)
String join                   O(n)
Sorted()                      O(n log n)
```

---

## 15. Summary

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

## 16. Quick Reference Card

```python
# Type conversion
int(x)      # To integer
float(x)    # To float
str(x)      # To string
bool(x)     # To boolean
list(x)     # To list
tuple(x)    # To tuple
set(x)      # To set

# Type checking
type(x)             # Get type
isinstance(x, int)  # Check type

# Memory
id(x)               # Memory address
sys.getsizeof(x)    # Size in bytes

# Variables
del x               # Delete variable
globals()           # All global variables
locals()            # All local variables
```

---

## Next: Strings
We'll cover string operations, formatting, and methods.

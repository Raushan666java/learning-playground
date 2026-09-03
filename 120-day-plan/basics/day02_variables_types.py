# Day 2: Variables & Data Types - Deep Dive

## What You'll Learn Today
1. Variable assignment
2. Multiple assignment
3. Type conversion
4. String operations
5. Number operations
6. Boolean operations
7. Type checking
8. Practice problems

---

## 1. Variable Assignment

### Basic assignment:
```python
name = "Raushan"
age = 25
height = 5.9
```

### Reassignment:
```python
x = 10
print(x)  # 10

x = 20
print(x)  # 20
```

### Swap variables:
```python
a = 10
b = 20

# Method 1: Using temp variable
temp = a
a = b
b = temp

# Method 2: Python way (easier)
a, b = b, a

print("a:", a)  # 20
print("b:", b)  # 10
```

### Multiple assignment:
```python
# Assign same value to multiple variables
x = y = z = 0

# Assign different values
a, b, c = 1, 2, 3

print(x, y, z)  # 0 0 0
print(a, b, c)  # 1 2 3
```

---

## 2. Type Conversion

### Convert to string:
```python
age = 25
age_str = str(age)
print(type(age_str))  # <class 'str'>
print(age_str)  # "25"
```

### Convert to integer:
```python
age_str = "25"
age_int = int(age_str)
print(type(age_int))  # <class 'int'>
print(age_int)  # 25
```

### Convert to float:
```python
price_str = "99.99"
price_float = float(price_str)
print(type(price_float))  # <class 'float'>
print(price_float)  # 99.99
```

### Convert to boolean:
```python
# Empty string is False
print(bool(""))  # False

# Non-empty string is True
print(bool("hello"))  # True

# Zero is False
print(bool(0))  # False

# Non-zero is True
print(bool(1))  # True
```

### Common mistake:
```python
# WRONG
age = int(input("Age: "))  # This works

# WRONG
age = input("Age: ")
print(age + 5)  # ERROR! Can't add string and number

# RIGHT
age = int(input("Age: "))
print(age + 5)  # Works!
```

---

## 3. String Operations

### String concatenation:
```python
first_name = "Raushan"
last_name = "Kumar"

# Method 1: Using +
full_name = first_name + " " + last_name
print(full_name)  # "Raushan Kumar"

# Method 2: Using f-string (better)
full_name = f"{first_name} {last_name}"
print(full_name)  # "Raushan Kumar"
```

### String repetition:
```python
print("Hello" * 3)  # "HelloHelloHello"
print("-" * 20)     # "--------------------"
```

### String length:
```python
name = "Raushan"
print(len(name))  # 7
```

### String indexing:
```python
name = "Python"
print(name[0])   # "P" (first character)
print(name[1])   # "y" (second character)
print(name[-1])  # "n" (last character)
print(name[-2])  # "o" (second to last)
```

### String slicing:
```python
name = "Python"

print(name[0:3])   # "Pyt" (from 0 to 3, not including 3)
print(name[2:5])   # "tho"
print(name[:3])    # "Pyt" (from start)
print(name[2:])    # "thon" (to end)
print(name[-3:])   # "hon" (last 3 characters)
```

### String methods:
```python
name = "  Raushan Kumar  "

print(name.upper())      # "  RAUSHAN KUMAR  "
print(name.lower())      # "  raushan kumar  "
print(name.strip())      # "Raushan Kumar" (removes spaces)
print(name.title())      # "  Raushan Kumar  "
print(name.replace("Kumar", "Singh"))  # "  Raushan Singh  "
print(name.find("Kumar"))  # 10 (position of Kumar)
```

### Check string content:
```python
name = "Raushan"

print(name.isalpha())   # True (all letters)
print(name.isdigit())   # False (not all numbers)
print(name.isalnum())   # True (letters and/or numbers)
print(name.isspace())   # False (not just spaces)
```

---

## 4. Number Operations

### Basic operations:
```python
a = 10
b = 3

print(a + b)    # 13 (addition)
print(a - b)    # 7 (subtraction)
print(a * b)    # 30 (multiplication)
print(a / b)    # 3.3333... (division)
print(a // b)   # 3 (integer division)
print(a % b)    # 1 (modulus/remainder)
print(a ** b)   # 1000 (power)
```

### Useful functions:
```python
x = -5

print(abs(x))      # 5 (absolute value)
print(round(3.14)) # 3 (round to nearest)
print(round(3.56, 1))  # 3.6 (round to 1 decimal)
print(min(1, 2, 3))    # 1 (minimum)
print(max(1, 2, 3))    # 3 (maximum)
print(sum([1, 2, 3]))  # 6 (sum of list)
```

### Math module:
```python
import math

print(math.pi)        # 3.141592653589793
print(math.sqrt(16))  # 4.0 (square root)
print(math.pow(2, 3)) # 8.0 (power)
print(math.ceil(3.2)) # 4 (round up)
print(math.floor(3.8)) # 3 (round down)
```

---

## 5. Boolean Operations

### Boolean values:
```python
is_student = True
is_rich = False

print(type(is_student))  # <class 'bool'>
```

### Comparison operators:
```python
a = 10
b = 20

print(a == b)   # False (equal)
print(a != b)   # True (not equal)
print(a > b)    # False (greater than)
print(a < b)    # True (less than)
print(a >= 10)  # True (greater or equal)
print(a <= 5)   # False (less or equal)
```

### Logical operators:
```python
x = 10
y = 20

# AND (both must be True)
print(x > 5 and y > 5)   # True
print(x > 5 and y > 25)  # False

# OR (at least one must be True)
print(x > 5 or y > 25)   # True
print(x > 15 or y > 25)  # False

# NOT (reverses True/False)
print(not True)   # False
print(not False)  # True
print(not (x > 5))  # False
```

### Boolean in action:
```python
age = int(input("Enter your age: "))

if age >= 18:
    print("You can vote")
else:
    print("You cannot vote yet")
```

---

## 6. Type Checking

### Check type:
```python
x = 10
print(type(x))  # <class 'int'>

y = "Hello"
print(type(y))  # <class 'str'>

z = 3.14
print(type(z))  # <class 'float'>
```

### Check with if:
```python
value = "Hello"

if type(value) == str:
    print("It's a string")
elif type(value) == int:
    print("It's an integer")
elif type(value) == float:
    print("It's a float")
else:
    print("Unknown type")
```

### Use isinstance() (better):
```python
value = "Hello"

if isinstance(value, str):
    print("It's a string")
elif isinstance(value, int):
    print("It's an integer")
```

---

## 7. f-strings (Formatted Strings)

f-strings are the best way to include variables in strings.

### Basic f-string:
```python
name = "Raushan"
age = 25

print(f"My name is {name} and I am {age} years old")
```

Output:
```
My name is Raushan and I am 25 years old
```

### Math in f-strings:
```python
price = 100
quantity = 3
total = price * quantity

print(f"Total: {total}")  # Total: 300
print(f"Total: {price * quantity}")  # Total: 300
```

### Formatting numbers:
```python
pi = 3.14159265

print(f"Pi is {pi:.2f}")  # Pi is 3.14
print(f"Pi is {pi:.4f}")  # Pi is 3.1416
```

### Padding:
```python
for i in range(1, 11):
    print(f"Number: {i:2d}")  # Right-aligned, width 2
```

Output:
```
Number:  1
Number:  2
...
Number: 10
```

---

## 8. Practice Problems

### Problem 1: Personal Info Card
```python
# Create a program that displays personal information
name = "Raushan Kumar"
age = 25
city = "Bihar"
country = "India"

print("=" * 30)
print(f"Name: {name}")
print(f"Age: {age}")
print(f"City: {city}")
print(f"Country: {country}")
print("=" * 30)
```

### Problem 2: Currency Converter
```python
# Convert USD to INR
usd = float(input("Enter amount in USD: "))
exchange_rate = 83.50
inr = usd * exchange_rate

print(f"${usd} USD = ₹{inr:.2f} INR")
```

### Problem 3: BMI Calculator
```python
# Calculate Body Mass Index
height = float(input("Enter height in meters: "))
weight = float(input("Enter weight in kg: "))

bmi = weight / (height ** 2)
print(f"Your BMI is {bmi:.1f}")

if bmi < 18.5:
    print("Underweight")
elif bmi < 25:
    print("Normal weight")
elif bmi < 30:
    print("Overweight")
else:
    print("Obese")
```

### Problem 4: String Manipulation
```python
text = "Hello World"

print(f"Original: {text}")
print(f"Uppercase: {text.upper()}")
print(f"Lowercase: {text.lower()}")
print(f"Length: {len(text)}")
print(f"Reversed: {text[::-1]}")
```

### Problem 5: Temperature Converter
```python
# Convert between Celsius, Fahrenheit, and Kelvin
celsius = float(input("Enter Celsius: "))

fahrenheit = (celsius * 9/5) + 32
kelvin = celsius + 273.15

print(f"{celsius}°C = {fahrenheit:.1f}°F = {kelvin:.2f}K")
```

---

## Summary

| Concept | Syntax | Example |
|---------|--------|---------|
| Assignment | `x = value` | `x = 10` |
| Swap | `a, b = b, a` | Swap two variables |
| Type convert | `str()`, `int()`, `float()` | `int("25")` |
| String concat | `+` or f-string | `f"Hello {name}"` |
| String length | `len()` | `len("Hello")` |
| String slice | `[start:end]` | `"Hello"[1:3]` |
| Math | `+ - * / // % **` | `10 + 5` |
| Comparison | `== != > < >= <=` | `10 == 10` |
| Logical | `and or not` | `True and False` |
| Type check | `type()` or `isinstance()` | `type(x) == int` |

---

## What You Learned Today

1. ✅ Variables store data
2. ✅ You can reassign variables
3. ✅ Type conversion: str(), int(), float()
4. ✅ String operations: concatenation, slicing, methods
5. ✅ Number operations: math, abs(), round()
6. ✅ Boolean operations: comparisons, and/or/not
7. ✅ f-strings for formatting
8. ✅ Practice problems

---

## Tomorrow (Day 3)

**Control Flow**
- if/elif/else
- for loops
- while loops
- break and continue
- Practice problems

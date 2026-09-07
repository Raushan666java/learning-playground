# Python Strings

---

## Learning Objectives
- Understand what strings are
- Master string operations and methods
- Learn string formatting
- Practice with real examples

---

## 1. What is a String?

A string is a sequence of characters enclosed in quotes.

```python
name = "Raushan"
message = 'Hello World'
multi_line = """This is
a multi-line string"""
```

---

## 2. String Creation

### Single and Double Quotes
```python
# Both are the same
s1 = "Hello"
s2 = 'Hello'

# Quote inside string
s3 = "It's a good day"  # ✅
s4 = 'It\'s a good day'  # ✅ (escape quote)
s5 = "He said \"Hello\""  # ✅
```

### Triple Quotes (Multi-line)
```python
# Multi-line string
text = """This is
a multi-line
string"""

# Also works with triple single quotes
text2 = '''This is
a multi-line
string'''
```

### Escape Characters
```python
# Common escape characters
print("Hello\nWorld")    # New line
print("Hello\tWorld")    # Tab
print("Hello\\World")    # Backslash
print("He said \"Hi\"")  # Quote
print("Line1\rLine2")    # Carriage return
```

---

## 3. String Indexing

```python
name = "Raushan"

# Indexing (0-based)
print(name[0])    # R
print(name[1])    # a
print(name[-1])   # n (last character)
print(name[-2])   # a (second to last)

# Slicing
print(name[0:3])  # Rau (start:end)
print(name[2:])   # ushan (from index 2 to end)
print(name[:5])   # Raush (from start to index 4)
print(name[::2])  # Run (every 2nd character)
print(name[::-1]) # nahsuaR (reversed)
```

### String is Immutable
```python
name = "Raushan"
# name[0] = "r"  # ❌ TypeError

# Create new string instead
name = "r" + name[1:]  # "raushan"
```

---

## 4. String Operations

### Concatenation
```python
first = "Raushan"
last = "Kumar"

# Using +
full_name = first + " " + last
print(full_name)  # Raushan Kumar

# Using join
full_name = " ".join([first, last])
print(full_name)  # Raushan Kumar
```

### Repetition
```python
# Repeat string
print("Ha" * 3)  # HaHaHa
print("-" * 20)  # --------------------
```

### Membership
```python
name = "Raushan"

print("Rau" in name)    # True
print("xyz" in name)    # False
print("xyz" not in name)  # True
```

---

## 5. String Methods

### Case Methods
```python
text = "Hello World"

print(text.upper())       # HELLO WORLD
print(text.lower())       # hello world
print(text.title())       # Hello World
print(text.capitalize())  # Hello world
print(text.swapcase())    # hELLO wORLD
```

### Search Methods
```python
text = "Hello World, Hello Python"

print(text.find("Hello"))     # 0 (first occurrence)
print(text.find("Hello", 1))  # 13 (start from index 1)
print(text.rfind("Hello"))    # 13 (last occurrence)
print(text.count("Hello"))    # 2

print(text.startswith("Hello"))  # True
print(text.endswith("Python"))   # True

print(text.index("Hello"))     # 0 (like find, but raises error if not found)
# print(text.index("xyz"))     # ❌ ValueError
```

### Strip Methods
```python
text = "  Hello World  "

print(text.strip())       # "Hello World" (both sides)
print(text.lstrip())      # "Hello World  " (left side)
print(text.rstrip())      # "  Hello World" (right side)

# Strip specific characters
text2 = "###Hello###"
print(text2.strip("#"))   # "Hello"
```

### Replace Methods
```python
text = "Hello World"

print(text.replace("World", "Python"))  # Hello Python
print(text.replace("l", "L", 2))        # HeLLo World (replace first 2)
```

### Split and Join
```python
# Split string to list
text = "Hello,World,Python"
words = text.split(",")
print(words)  # ['Hello', 'World', 'Python']

# Split with limit
text2 = "one-two-three-four"
print(text2.split("-", 2))  # ['one', 'two', 'three-four']

# Join list to string
words = ['Hello', 'World']
print(" ".join(words))  # "Hello World"
print(",".join(words))  # "Hello,World"
```

### Validation Methods
```python
print("Hello".isalpha())      # True (only letters)
print("123".isdigit())        # True (only digits)
print("Hello123".isalnum())   # True (letters and digits)
print("  ".isspace())         # True (only whitespace)
print("Hello".isupper())      # False
print("HELLO".isupper())      # True
print("hello".islower())      # True
```

---

## 6. String Formatting

### f-strings (Recommended)
```python
name = "Raushan"
age = 25
height = 5.9

# Basic
print(f"Name: {name}")

# Expressions
print(f"Name: {name.upper()}")

# Calculations
print(f"Age in 5 years: {age + 5}")

# Format numbers
pi = 3.14159
print(f"Pi: {pi:.2f}")  # 3.14

# Align
print(f"{'Left':<10}")    # Left      
print(f"{'Right':>10}")   #       Right
print(f"{'Center':^10}")  #   Center  
print(f"{'Fill':*^10}")  # ***Fill***
```

### format() Method
```python
# Positional
print("Hello {}".format("World"))
print("Hello {} {}".format("World", "Python"))

# Named
print("Hello {name}".format(name="Raushan"))

# Index
print("{0} {1} {0}".format("Hello", "World"))
```

### % Formatting (Old Style)
```python
name = "Raushan"
age = 25

print("Name: %s" % name)
print("Age: %d" % age)
print("Pi: %.2f" % 3.14159)
```

---

## 7. String Constants

```python
import string

# ASCII letters and digits
print(string.ascii_letters)   # abcdefghijklmnopqrstuvwxyzABCDEFGHIJKLMNOPQRSTUVWXYZ
print(string.ascii_lowercase) # abcdefghijklmnopqrstuvwxyz
print(string.ascii_uppercase) # ABCDEFGHIJKLMNOPQRSTUVWXYZ
print(string.digits)          # 0123456789
print(string.punctuation)     # !"#$%&'()*+,-./:;<=>?@[\]^_`{|}~

# Whitespace
print(string.whitespace)      # space, tab, newline, etc.
```

---

## 8. Real-World Examples

### Example 1: Email Validator
```python
def is_valid_email(email):
    if "@" not in email:
        return False
    if "." not in email:
        return False
    if email.startswith("@") or email.endswith("@"):
        return False
    return True

print(is_valid_email("raushan@example.com"))  # True
print(is_valid_email("invalid"))              # False
```

### Example 2: Password Strength
```python
def check_password(password):
    if len(password) < 8:
        return "Weak: Too short"
    if not any(c.isupper() for c in password):
        return "Weak: No uppercase"
    if not any(c.islower() for c in password):
        return "Weak: No lowercase"
    if not any(c.isdigit() for c in password):
        return "Weak: No digit"
    return "Strong"

print(check_password("Password123"))  # Strong
print(check_password("weak"))         # Weak: Too short
```

### Example 3: Word Counter
```python
def count_words(text):
    words = text.split()
    return len(words)

text = "Hello World, this is a test"
print(f"Word count: {count_words(text)}")  # 6
```

### Example 4: Name Formatter
```python
def format_name(first, last):
    return f"{first.strip().title()} {last.strip().title()}"

print(format_name("  raushan  ", "kumar"))  # Raushan Kumar
```

---

## 9. Exercises

### Exercise 1: String Reversal
```python
# Reverse a string without using [::-1]
text = "Hello"

# Write your code here
```

### Exercise 2: Character Counter
```python
# Count occurrences of each character
text = "hello world"

# Write your code here
```

### Exercise 3: Palindrome Check
```python
# Check if string is palindrome
word = "racecar"

# Write your code here
```

### Exercise 4: Caesar Cipher
```python
# Encrypt text by shifting letters
text = "Hello"
shift = 3

# Write your code here
```

---

## 10. Interview Questions

### Q1: What is the difference between find() and index()?
**Answer:**
- `find()` returns -1 if not found
- `index()` raises ValueError if not found

```python
text = "Hello"
print(text.find("xyz"))   # -1
# print(text.index("xyz"))  # ❌ ValueError
```

### Q2: How are strings immutable in Python?
**Answer:**
- Cannot change individual characters
- Must create new string for modifications
- Strings can be dictionary keys (hashable)

```python
s = "hello"
# s[0] = "H"  # ❌ TypeError
s = "H" + s[1:]  # ✅ Create new string
```

### Q3: What is string interning?
**Answer:**
Python stores only one copy of identical strings to save memory.

```python
a = "hello"
b = "hello"
print(a is b)  # True (same object)
```

### Q4: Difference between join() and + for concatenation?
**Answer:**
- `join()` is more efficient for multiple concatenations
- `+` creates new string each time

```python
# Efficient
words = ["Hello", "World"]
result = " ".join(words)

# Less efficient for many concatenations
result = ""
for word in words:
    result += word + " "
```

### Q5: What are f-strings?
**Answer:**
Formatted string literals (Python 3.6+). Fast, readable way to embed expressions in strings.

```python
name = "Raushan"
print(f"Hello, {name}!")  # Hello, Raushan!
```

---

## 11. Summary

| Method | Description | Example |
|--------|-------------|---------|
| upper() | Convert to uppercase | "hello".upper() → "HELLO" |
| lower() | Convert to lowercase | "HELLO".lower() → "hello" |
| strip() | Remove whitespace | " hi ".strip() → "hi" |
| split() | Split to list | "a,b".split(",") → ["a","b"] |
| join() | Join list to string | " ".join(["a","b"]) → "a b" |
| find() | Find substring (returns -1) | "hello".find("ll") → 2 |
| replace() | Replace substring | "hello".replace("l","L") → "heLLo" |
| startswith() | Check start | "hello".startswith("he") → True |
| endswith() | Check end | "hello".endswith("lo") → True |

---

## Next: Lists
We'll cover list operations, methods, and list comprehensions.

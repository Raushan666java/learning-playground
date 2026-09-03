# Day 1: Python Basics - Your First Program

## What You'll Learn Today
1. What is Python
2. Why Python for AI
3. How to install Python
4. Your first program
5. Print statement
6. Comments
7. Variables
8. Data types
9. Getting user input
10. Basic math operations

---

## 1. What is Python?

Python is a programming language. Just like English is a language to talk to humans, Python is a language to talk to computers.

**Why Python?**
- Easy to read and write
- Lots of libraries (pre-built code)
- Used by Google, Netflix, Instagram
- #1 language for AI and Machine Learning

**You already know Java. Python is easier.**

Java:
```java
public class Hello {
    public static void main(String[] args) {
        System.out.println("Hello World");
    }
}
```

Python:
```python
print("Hello World")
```

That's it. One line.

---

## 2. Installing Python

### Check if Python is installed

Open Command Prompt (Windows) or Terminal (Mac/Linux):

```bash
python --version
```

If you see `Python 3.x.x`, you're good.

If not, download from: https://www.python.org/downloads/

**Important:** Check "Add Python to PATH" during installation.

### Check pip (package manager)

```bash
pip --version
```

pip installs extra libraries. We'll use it later.

---

## 3. Your First Program

### Option 1: Interactive Mode

Open Command Prompt and type:

```bash
python
```

You'll see:
```
Python 3.x.x (tags/v3.x.x:xxxxxxx, Month Day Year, HH:MM:SS)
>>> 
```

The `>>>` means Python is waiting for you to type something.

Type this:
```python
>>> print("Hello World")
```

Press Enter. You'll see:
```
Hello World
```

To exit interactive mode:
```python
>>> exit()
```

### Option 2: Script Mode (Better)

Create a file called `hello.py`:

```python
print("Hello World")
print("My name is Raushan")
print("I am learning Python for AI")
```

Run it:
```bash
python hello.py
```

Output:
```
Hello World
My name is Raushan
I am learning Python for AI
```

**This is how you'll write most of your code - in files, not interactive mode.**

---

## 4. The print() Function

`print()` displays text on screen.

### Basic usage:
```python
print("Hello")
print("Hello World")
```

### Print numbers:
```python
print(42)
print(3.14)
```

### Print multiple things:
```python
print("My name is", "Raushan")
print("I am", 25, "years old")
```

Output:
```
My name is Raushan
I am 25 years old
```

### Print with variables (we'll learn this next):
```python
name = "Raushan"
age = 25
print("My name is", name, "and I am", age, "years old")
```

### Print on same line:
```python
print("Hello", end=" ")
print("World")
```

Output:
```
Hello World
```

---

## 5. Comments

Comments are notes for yourself. Python ignores them.

### Single line comment:
```python
# This is a comment
print("Hello")  # This is also a comment
```

### Multi-line comment:
```python
"""
This is a
multi-line comment
Python ignores this
"""
print("Hello")
```

**Why use comments?**
- Explain what your code does
- Remind yourself later
- Help others understand your code

**Example:**
```python
# Calculate age in dog years
age = 25
dog_years = age * 7
print(dog_years)
```

---

## 6. Variables

Variables store data. Think of them as labeled boxes.

```python
name = "Raushan"
age = 25
height = 5.9
```

Here:
- `name` stores "Raushan" (text)
- `age` stores 25 (whole number)
- `height` stores 5.9 (decimal number)

### Variable rules:

**Can use:**
- Letters (a-z, A-Z)
- Numbers (0-9)
- Underscore (_)

**Cannot use:**
- Spaces
- Special characters (!@#$%^&*)
- Start with number

**Good variable names:**
```python
user_name = "Raushan"
user_age = 25
is_student = True
```

**Bad variable names:**
```python
name = "Raushan"    # Too short, not descriptive
my name = "Raushan" # Has space - ERROR
2age = 25           # Starts with number - ERROR
```

---

## 7. Data Types

Python has different types of data.

### 1. Strings (text)
```python
name = "Raushan"
city = "Bihar"
```

### 2. Integers (whole numbers)
```python
age = 25
price = 100
```

### 3. Floats (decimal numbers)
```python
height = 5.9
price = 99.99
```

### 4. Booleans (True/False)
```python
is_student = True
is_rich = False
```

### Check the type:
```python
name = "Raushan"
print(type(name))  # <class 'str'>

age = 25
print(type(age))   # <class 'int'>

height = 5.9
print(type(height))  # <class 'float'>
```

---

## 8. Getting User Input

Use `input()` to get data from user.

```python
name = input("What is your name? ")
print("Hello", name)
```

Output:
```
What is your name? Raushan
Hello Raushan
```

**Important:** `input()` always returns text (string).

```python
age = input("How old are you? ")
print(type(age))  # <class 'str'> - it's a string!
```

To get a number:
```python
age = int(input("How old are you? "))
print(type(age))  # <class 'int'> - now it's a number
```

---

## 9. Basic Math Operations

```python
# Addition
print(10 + 5)    # 15

# Subtraction
print(10 - 5)    # 5

# Multiplication
print(10 * 5)    # 50

# Division
print(10 / 5)    # 2.0 (always float)

# Integer Division (no decimal)
print(10 // 3)   # 3

# Modulus (remainder)
print(10 % 3)    # 1

# Power
print(2 ** 3)    # 8 (2 raised to 3)
```

### Math with variables:
```python
price = 100
quantity = 3
total = price * quantity
print("Total:", total)  # Total: 300
```

### User can do math:
```python
num1 = int(input("Enter first number: "))
num2 = int(input("Enter second number: "))
sum_result = num1 + num2
print("Sum is:", sum_result)
```

---

## 10. Putting It All Together

### Program 1: Introduction
```python
# Get user information
name = input("What is your name? ")
age = int(input("How old are you? "))
city = input("Which city are you from? ")

# Display introduction
print("\n--- Introduction ---")
print("Name:", name)
print("Age:", age)
print("City:", city)
print("Welcome to Python learning!")
```

Output:
```
What is your name? Raushan
How old are you? 25
Which city are you from? Bihar

--- Introduction ---
Name: Raushan
Age: 25
City: Bihar
Welcome to Python learning!
```

### Program 2: Simple Calculator
```python
# Simple calculator
print("--- Simple Calculator ---")

num1 = float(input("Enter first number: "))
num2 = float(input("Enter second number: "))

print("\nResults:")
print("Sum:", num1 + num2)
print("Difference:", num1 - num2)
print("Product:", num1 * num2)
print("Division:", num1 / num2)
```

### Program 3: Temperature Converter
```python
# Celsius to Fahrenheit
celsius = float(input("Enter temperature in Celsius: "))
fahrenheit = (celsius * 9/5) + 32
print(celsius, "°C =", fahrenheit, "°F")
```

---

## Practice Exercises

### Exercise 1: Hello Program
Create a program that asks for user's name and prints "Hello [name]!"

### Exercise 2: Age Calculator
Ask user's birth year and calculate their age.

### Exercise 3: Area Calculator
Ask user for length and width, calculate area of rectangle.

### Exercise 4: Tip Calculator
Ask user for bill amount and tip percentage, calculate tip and total.

### Exercise 5: Unit Converter
Convert kilometers to miles.

---

## Summary

| Concept | Syntax | Example |
|---------|--------|---------|
| Print | `print()` | `print("Hello")` |
| Variable | `name = value` | `age = 25` |
| Input | `input("prompt")` | `name = input("Name: ")` |
| String | `"text"` | `name = "Raushan"` |
| Integer | `number` | `age = 25` |
| Float | `decimal` | `height = 5.9` |
| Boolean | `True/False` | `is_student = True` |
| Type check | `type()` | `print(type(name))` |
| Math | `+ - * /` | `print(10 + 5)` |

---

## What You Learned Today

1. ✅ Python is easy and used for AI
2. ✅ `print()` shows text on screen
3. ✅ `#` makes a comment (Python ignores it)
4. ✅ Variables store data
5. ✅ Strings are text, ints are whole numbers, floats are decimals
6. ✅ `input()` gets data from user
7. ✅ Basic math operations (+, -, *, /)
8. ✅ You can write your first Python programs

---

## Tomorrow (Day 2)

**Data Types & Type Conversion**
- Convert between types (str, int, float)
- String operations (concatenation, slicing)
- More practice problems

---

## Quick Reference Card

```python
# Print
print("Hello World")

# Variables
name = "Raushan"
age = 25
height = 5.9
is_student = True

# Input
user_input = input("Enter something: ")
number = int(input("Enter a number: "))

# Math
print(10 + 5)   # Addition
print(10 - 5)   # Subtraction
print(10 * 5)   # Multiplication
print(10 / 5)   # Division
print(10 % 3)   # Modulus
print(2 ** 3)   # Power

# Type
print(type(name))  # Check type
```

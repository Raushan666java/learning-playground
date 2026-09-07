# Python Exceptions

---

## Learning Objectives
- Understand exception handling
- Master try/except/finally
- Learn custom exceptions
- Practice with real examples

---

## 1. What is an Exception?

An exception is an error that occurs during program execution.

```python
# This will cause an error
x = 10 / 0  # ZeroDivisionError

# This will cause an error
print(int("hello"))  # ValueError
```

---

## 2. Basic Try/Except

### Basic Pattern
```python
try:
    # Code that might fail
    x = 10 / 0
except ZeroDivisionError:
    # Handle the error
    print("Cannot divide by zero!")
```

### Multiple Exceptions
```python
try:
    x = int(input("Enter a number: "))
    result = 10 / x
except ValueError:
    print("Invalid input!")
except ZeroDivisionError:
    print("Cannot divide by zero!")
```

### Multiple Exceptions in One Handler
```python
try:
    x = int(input("Enter a number: "))
    result = 10 / x
except (ValueError, ZeroDivisionError) as e:
    print(f"Error: {e}")
```

---

## 3. Try/Except/Else/Finally

```python
try:
    x = int(input("Enter a number: "))
    result = 10 / x
except ValueError:
    print("Invalid input!")
except ZeroDivisionError:
    print("Cannot divide by zero!")
else:
    # Runs if no exception occurred
    print(f"Result: {result}")
finally:
    # Always runs
    print("Done!")
```

---

## 4. Common Exceptions

```python
# ValueError - Wrong value
int("hello")

# TypeError - Wrong type
"hello" + 1

# IndexError - Index out of range
[1, 2, 3][5]

# KeyError - Key not found
{"a": 1}["b"]

# FileNotFoundError - File not found
open("nonexistent.txt")

# ImportError - Module not found
import nonexistent_module

# AttributeError - Attribute doesn't exist
"hello".nonexistent_method()

# ZeroDivisionError - Division by zero
10 / 0

# StopIteration - Iterator exhausted
next(iter([]))
```

---

## 5. Catching All Exceptions

```python
# Catch all exceptions (use sparingly)
try:
    # Some code
    pass
except Exception as e:
    print(f"Error: {e}")

# Catch everything (avoid in production)
try:
    # Some code
    pass
except:
    print("Something went wrong")
```

---

## 6. Raising Exceptions

### Raise Exception
```python
def divide(a, b):
    if b == 0:
        raise ValueError("Cannot divide by zero")
    return a / b

try:
    result = divide(10, 0)
except ValueError as e:
    print(f"Error: {e}")
```

### Re-raise Exception
```python
def process():
    try:
        x = 10 / 0
    except ZeroDivisionError:
        print("Logging error...")
        raise  # Re-raise the exception

try:
    process()
except ZeroDivisionError:
    print("Caught in main")
```

---

## 7. Custom Exceptions

```python
class InsufficientFundsError(Exception):
    def __init__(self, balance, amount):
        self.balance = balance
        self.amount = amount
        super().__init__(
            f"Cannot withdraw ${amount}. Balance: ${balance}"
        )

class BankAccount:
    def __init__(self, balance):
        self.balance = balance
    
    def withdraw(self, amount):
        if amount > self.balance:
            raise InsufficientFundsError(self.balance, amount)
        self.balance -= amount
        return self.balance

account = BankAccount(100)
try:
    account.withdraw(150)
except InsufficientFundsError as e:
    print(f"Error: {e}")
# Error: Cannot withdraw $150. Balance: $100
```

---

## 8. Context Manager (with)

```python
# File handling
with open("file.txt", "w") as f:
    f.write("Hello")

# Database connection
with sqlite3.connect("db.sqlite") as conn:
    cursor = conn.cursor()

# Custom context manager
class MyContext:
    def __enter__(self):
        print("Entering")
        return self
    
    def __exit__(self, exc_type, exc_val, exc_tb):
        print("Exiting")
        return False  # Don't suppress exceptions

with MyContext():
    print("Inside")
```

---

## 9. Real-World Examples

### Example 1: Input Validation
```python
def get_positive_number(prompt):
    while True:
        try:
            value = float(input(prompt))
            if value <= 0:
                print("Please enter a positive number")
                continue
            return value
        except ValueError:
            print("Invalid input. Please enter a number")

age = get_positive_number("Enter your age: ")
```

### Example 2: File Processing
```python
def process_file(filename):
    try:
        with open(filename, 'r') as f:
            content = f.read()
            return content.splitlines()
    except FileNotFoundError:
        print(f"File {filename} not found")
        return []
    except PermissionError:
        print(f"Permission denied for {filename}")
        return []

lines = process_file("data.txt")
```

### Example 3: API Error Handling
```python
import requests

def api_call(url):
    try:
        response = requests.get(url, timeout=5)
        response.raise_for_status()
        return response.json()
    except requests.exceptions.Timeout:
        print("Request timed out")
    except requests.exceptions.HTTPError as e:
        print(f"HTTP error: {e}")
    except requests.exceptions.RequestException as e:
        print(f"Request failed: {e}")
    return None
```

---

## 10. Exercises

### Exercise 1: Safe Division
```python
# Create a safe division function
def safe_divide(a, b):
    # Write your code here
    pass
```

### Exercise 2: File Reader
```python
# Create a safe file reader
def safe_read_file(filename):
    # Write your code here
    pass
```

### Exercise 3: Custom Exception
```python
# Create a custom exception for invalid email
class InvalidEmailError(Exception):
    # Write your code here
    pass
```

---

## 11. Interview Questions

### Q1: What is the difference between Exception and Error?
**Answer:**
- Error: System-level (MemoryError, SyntaxError)
- Exception: Program-level (ValueError, TypeError)

### Q2: What does finally do?
**Answer:**
Always executes, whether exception occurs or not.

```python
try:
    x = 10 / 0
except ZeroDivisionError:
    print("Error")
finally:
    print("Always runs")
```

### Q3: What is the with statement?
**Answer:**
Context manager for resource management.

```python
with open("file.txt") as f:
    content = f.read()
# File automatically closed
```

### Q4: How to create custom exceptions?
**Answer:**
Inherit from Exception class.

```python
class MyError(Exception):
    pass
```

### Q5: What is exception chaining?
**Answer:**
Using `raise from` to preserve original exception.

```python
try:
    x = int("hello")
except ValueError as e:
    raise RuntimeError("Failed") from e
```

---

## 12. Summary

| Statement | Description |
|-----------|-------------|
| try | Code that might fail |
| except | Handle the error |
| else | Runs if no exception |
| finally | Always runs |
| raise | Throw an exception |
| with | Context manager |

---

## Next: Complete Python Course
We'll cover all Python basics in a comprehensive way.

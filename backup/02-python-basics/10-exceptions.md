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

### Q1: What is the difference between Exception and Error (BaseException)?
**Answer:**
- `BaseException`: Top of hierarchy (SystemExit, KeyboardInterrupt)
- `Exception`: Subclass of BaseException — all normal errors (ValueError, TypeError)
- `Error` is not a separate thing in Python; Error classes like `MemoryError` subclass Exception

```python
# Catch-all should catch Exception, not BaseException
try:
    ...
except Exception:  # correct
    ...
```

### Q2: What does finally do?
**Answer:**
Always executes, whether exception occurs or not. Use for cleanup (close files, release locks).

```python
try:
    x = 10 / 0
except ZeroDivisionError:
    print("Error")
finally:
    print("Always runs")
```

### Q3: What is the with statement / context manager?
**Answer:**
Manages resources with `__enter__` / `__exit__`. Guarantees cleanup (e.g., file closes) even on exceptions.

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
Using `raise from` to preserve the original exception context.

```python
try:
    x = int("hello")
except ValueError as e:
    raise RuntimeError("Failed") from e
```

### Q6: What is the difference between else and finally in try/except?
**Answer:** `else` runs only if NO exception occurred (good for code that shouldn't run on failure). `finally` always runs regardless.

### Q7: What happens if an exception is not caught?
**Answer:** It propagates up the call stack until caught; if never caught, the program terminates with a traceback.

### Q8: Can you have multiple except blocks? Order matters?
**Answer:** Yes. Order matters — catch specific exceptions before general ones (e.g., `except ZeroDivisionError` before `except Exception`).

### Q9: What is `raise` vs `assert`?
**Answer:** `raise` explicitly throws an exception. `assert` is for debugging — raises AssertionError if condition is false; can be disabled with `-O` flag.

### Q10: What is a custom exception best practice in production?
**Answer:** Define domain-specific exceptions inheriting from Exception, use them for input validation / business logic errors, and catch them at the API layer to return proper HTTP status codes.

```python
class UserNotFoundError(Exception):
    pass

# API layer
try:
    user = get_user(user_id)
except UserNotFoundError:
    return 404
```

### Q11: Difference between catching `Exception` and using `except:`?
**Answer:** Bare `except:` catches everything including KeyboardInterrupt/SystemExit — dangerous. Use `except Exception` to catch normal errors. Always re-raise or handle meaningfully.

### Q12: How do you log an exception with its traceback?
**Answer:** `logging.exception("msg")` inside the except block logs with full traceback.

---

## Common Mistakes to Avoid

```python
# ❌ Mistake 1: Bare except (catches KeyboardInterrupt, SystemExit)
try:
    ...
except:  # BAD
    ...
# ✅ Use except Exception

# ❌ Mistake 2: Swallowing exceptions silently
except Exception:
    pass  # hides bugs
# ✅ Log it or handle meaningfully

# ❌ Mistake 3: Catching Exception too broadly, hiding programming errors
# Let genuine bugs propagate

# ❌ Mistake 4: Returning in finally overrides return in try
def f():
    try:
        return 1
    finally:
        return 2  # ❌ returns 2!
# ✅ Don't return in finally

# ❌ Mistake 5: Not handling KeyboardInterrupt from a bare except in a loop
```

---

## 15+ Practice Problems

```python
# 1. Catching multiple exception types
def safe_divide(a, b):
    try:
        return a / b
    except ZeroDivisionError:
        return "Cannot divide by zero"
    except TypeError:
        return "Wrong type"

# 2. try/except/else/finally order
def read_number():
    try:
        x = int(input("number: "))
    except ValueError:
        print("invalid")
    else:
        print(f"you entered {x}")  # runs if no error
    finally:
        print("done")

# 3. Custom exception for invalid email
class InvalidEmailError(Exception):
    pass

def validate(email):
    if "@" not in email:
        raise InvalidEmailError(f"invalid: {email}")

# 4. Retry on transient failure
import time
def retry(func, attempts=3):
    for i in range(attempts):
        try:
            return func()
        except Exception:
            if i == attempts - 1:
                raise
            time.sleep(1)

# 5. with statement context manager
class OpenFile:
    def __init__(self, name):
        self.name = name
    def __enter__(self):
        self.f = open(self.name)
        return self.f
    def __exit__(self, exc_type, exc, tb):
        self.f.close()

# 6. Extract stack trace
import traceback
try:
    x = 1 / 0
except Exception:
    traceback.print_exc()

# 7. Exception group (3.11+)
try:
    raise ExceptionGroup("group", [ValueError("a"), TypeError("b")])
except* ValueError:
    print("handled value")

# 8-15. More: validate age, safe JSON load, rate-limit guard,
#       ensure-only-once init, DB connection wrapper, etc.
```

---

## Quick Reference Card

```python
# Basic
try:
    risky()
except ValueError as e:
    handle(e)
except (TypeError, KeyError):
    handle_multi()
else:
    no_error()
finally:
    cleanup()

# Raise
raise ValueError("message")
raise MyError("msg") from e   # chaining

# Custom
class MyError(Exception): ...

# Context manager
with open("f") as f: ...

# Logging
except Exception:
    logging.exception("boom")

# Catch ordering: specific → generic
```

---

## Summary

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

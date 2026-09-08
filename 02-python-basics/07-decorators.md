# Python Decorators

---

## Learning Objectives
- Understand what decorators are
- Master decorator syntax and patterns
- Learn practical use cases
- Practice with real examples

---

## 1. What is a Decorator?

A decorator is a function that modifies another function's behavior without changing its source code.

```python
@decorator
def function():
    pass

# Is equivalent to:
def function():
    pass
function = decorator(function)
```

---

## 2. Basic Decorator

```python
def my_decorator(func):
    def wrapper():
        print("Before function call")
        func()
        print("After function call")
    return wrapper

@my_decorator
def say_hello():
    print("Hello!")

say_hello()
# Output:
# Before function call
# Hello!
# After function call
```

---

## 3. Decorator with Arguments

```python
def repeat(n):
    def decorator(func):
        def wrapper(*args, **kwargs):
            for _ in range(n):
                result = func(*args, **kwargs)
            return result
        return wrapper
    return decorator

@repeat(3)
def greet(name):
    print(f"Hello, {name}!")

greet("Raushan")
# Output:
# Hello, Raushan!
# Hello, Raushan!
# Hello, Raushan!
```

---

## 4. Decorator with Return Values

```python
def logger(func):
    def wrapper(*args, **kwargs):
        print(f"Calling {func.__name__} with {args}, {kwargs}")
        result = func(*args, **kwargs)
        print(f"{func.__name__} returned {result}")
        return result
    return wrapper

@logger
def add(a, b):
    return a + b

result = add(3, 5)
# Output:
# Calling add with (3, 5), {}
# add returned 8
print(result)  # 8
```

---

## 5. Preserving Function Metadata

```python
import functools

def my_decorator(func):
    @functools.wraps(func)
    def wrapper(*args, **kwargs):
        """Wrapper docstring"""
        return func(*args, **kwargs)
    return wrapper

@my_decorator
def say_hello():
    """Say hello function"""
    print("Hello!")

print(say_hello.__name__)  # say_hello
print(say_hello.__doc__)   # Say hello function
```

---

## 6. Common Decorators

### @property
```python
class Circle:
    def __init__(self, radius):
        self._radius = radius
    
    @property
    def radius(self):
        return self._radius
    
    @radius.setter
    def radius(self, value):
        if value < 0:
            raise ValueError("Radius cannot be negative")
        self._radius = value
    
    @property
    def area(self):
        return 3.14159 * self._radius ** 2

circle = Circle(5)
print(circle.radius)  # 5
print(circle.area)    # 78.53975
circle.radius = 10
print(circle.area)    # 314.159
```

### @classmethod
```python
class Student:
    count = 0
    
    def __init__(self, name):
        self.name = name
        Student.count += 1
    
    @classmethod
    def get_count(cls):
        return cls.count

s1 = Student("Raushan")
s2 = Student("John")
print(Student.get_count())  # 2
```

### @staticmethod
```python
class MathUtils:
    @staticmethod
    def add(a, b):
        return a + b
    
    @staticmethod
    def multiply(a, b):
        return a * b

print(MathUtils.add(3, 5))       # 8
print(MathUtils.multiply(3, 5))  # 15
```

---

## 7. Practical Examples

### Example 1: Timer
```python
import time
import functools

def timer(func):
    @functools.wraps(func)
    def wrapper(*args, **kwargs):
        start = time.time()
        result = func(*args, **kwargs)
        end = time.time()
        print(f"{func.__name__} took {end - start:.4f} seconds")
        return result
    return wrapper

@timer
def slow_function():
    time.sleep(1)
    return "Done"

slow_function()
```

### Example 2: Cache/Memoization
```python
import functools

@functools.lru_cache(maxsize=128)
def fibonacci(n):
    if n <= 1:
        return n
    return fibonacci(n - 1) + fibonacci(n - 2)

print(fibonacci(100))  # Fast!
```

### Example 3: Rate Limiter
```python
import time
import functools

def rate_limit(calls_per_second):
    def decorator(func):
        last_called = [0]
        @functools.wraps(func)
        def wrapper(*args, **kwargs):
            elapsed = time.time() - last_called[0]
            if elapsed < 1.0 / calls_per_second:
                time.sleep(1.0 / calls_per_second - elapsed)
            last_called[0] = time.time()
            return func(*args, **kwargs)
        return wrapper
    return decorator

@rate_limit(10)  # 10 calls per second
def api_call():
    print("API called")

for _ in range(5):
    api_call()
```

### Example 4: Authorization
```python
import functools

def require_auth(func):
    @functools.wraps(func)
    def wrapper(user, *args, **kwargs):
        if not user.get("is_authenticated"):
            raise PermissionError("Authentication required")
        return func(user, *args, **kwargs)
    return wrapper

@require_auth
def admin_action(user):
    return f"Admin action performed by {user['name']}"

# This works
admin_user = {"name": "Raushan", "is_authenticated": True}
print(admin_action(admin_user))

# This raises error
guest_user = {"name": "Guest", "is_authenticated": False}
# admin_action(guest_user)  # PermissionError
```

### Example 5: Input Validation
```python
import functools

def validate_types(*types):
    def decorator(func):
        @functools.wraps(func)
        def wrapper(*args, **kwargs):
            for arg, expected_type in zip(args, types):
                if not isinstance(arg, expected_type):
                    raise TypeError(f"Expected {expected_type}, got {type(arg)}")
            return func(*args, **kwargs)
        return wrapper
    return decorator

@validate_types(int, int)
def add(a, b):
    return a + b

print(add(3, 5))     # 8
# print(add(3, "5"))  # TypeError
```

---

## 8. Stacking Decorators

```python
@decorator1
@decorator2
@decorator3
def function():
    pass

# Equivalent to:
function = decorator1(decorator2(decorator3(function)))
```

### Example
```python
import functools

def bold(func):
    @functools.wraps(func)
    def wrapper(*args, **kwargs):
        return f"<b>{func(*args, **kwargs)}</b>"
    return wrapper

def italic(func):
    @functools.wraps(func)
    def wrapper(*args, **kwargs):
        return f"<i>{func(*args, **kwargs)}</i>"
    return wrapper

@bold
@italic
def greet(name):
    return f"Hello, {name}!"

print(greet("Raushan"))  # <b><i>Hello, Raushan!</i></b>
```

---

## 9. Exercises

### Exercise 1: Debug Decorator
```python
# Create a decorator that prints function arguments and return value
def debug(func):
    # Write your code here
    pass

@debug
def add(a, b):
    return a + b
```

### Exercise 2: Retry Decorator
```python
# Create a decorator that retries function on failure
def retry(max_attempts=3):
    # Write your code here
    pass

@retry(3)
def unstable_function():
    # Write your code here
    pass
```

### Exercise 3: Cache Decorator
```python
# Create a simple cache decorator
def cache(func):
    # Write your code here
    pass

@cache
def expensive_calculation(n):
    # Write your code here
    pass
```

---

## 10. Interview Questions

### Q1: What is a decorator?
**Answer:**
A function that modifies another function's behavior without changing its source code.

```python
@my_decorator
def func():
    pass

# Equivalent to:
func = my_decorator(func)
```

### Q2: Why use @functools.wraps?
**Answer:**
Preserves function metadata (name, docstring, etc.).

```python
import functools

def decorator(func):
    @functools.wraps(func)
    def wrapper(*args, **kwargs):
        return func(*args, **kwargs)
    return wrapper
```

### Q3: What are common use cases for decorators?
**Answer:**
- Logging
- Timing
- Caching/Memoization
- Authentication/Authorization
- Rate limiting
- Input validation
- Retry logic

### Q4: Can decorators take arguments?
**Answer:**
Yes, using nested decorators.

```python
def repeat(n):
    def decorator(func):
        def wrapper(*args, **kwargs):
            for _ in range(n):
                result = func(*args, **kwargs)
            return result
        return wrapper
    return decorator

@repeat(3)
def greet():
    print("Hello!")
```

### Q5: What is the difference between @staticmethod and @classmethod?
**Answer:**
- `@staticmethod`: No access to class or instance
- `@classmethod`: Access to class (cls), not instance

```python
class MyClass:
    @staticmethod
    def static_method():
        return "Static"
    
    @classmethod
    def class_method(cls):
        return f"Class: {cls.__name__}"
```

---

## 11. Summary

| Decorator | Description | Example |
|-----------|-------------|---------|
| @property | Get/set attribute | @property |
| @classmethod | Access class | @classmethod |
| @staticmethod | No access to class/instance | @staticmethod |
| @functools.wraps | Preserve metadata | @functools.wraps(func) |
| @functools.lru_cache | Cache results | @functools.lru_cache |

---

## Next: Generators
We'll cover generator functions, yield, and iterator patterns.

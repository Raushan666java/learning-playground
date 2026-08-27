"""
Day 4: Functions - def, args, kwargs, return, scope, lambda
Scientific Method: Observe -> Hypothesize -> Experiment -> Analyze -> Conclude
"""

print("=" * 60)
print("EXPERIMENT 1: Basic function")
print("=" * 60)

# Define a function
def greet(name):
    return f"Hello, {name}!"

# Call the function
message = greet("Raushan")
print(message)

# QUESTION: What happens if we don't return anything?
def greet_no_return(name):
    print(f"Hello, {name}!")

result = greet_no_return("AI Engineer")
print(f"Return value: {result}")  # None
print()

print("=" * 60)
print("EXPERIMENT 2: Multiple parameters")
print("=" * 60)

def calculate_area(length, width):
    area = length * width
    return area

# Positional arguments
area1 = calculate_area(10, 5)
print(f"Area (positional): {area1}")

# Keyword arguments
area2 = calculate_area(width=5, length=10)
print(f"Area (keyword): {area2}")

# QUESTION: What happens with wrong number of arguments?
# calculate_area(10)  # This would raise TypeError!
print()

print("=" * 60)
print("EXPERIMENT 3: Default parameters")
print("=" * 60)

def greet_with_title(name, title="Mr."):
    return f"Hello, {title} {name}!"

print(greet_with_title("Smith"))  # Uses default title
print(greet_with_title("Smith", "Dr."))
print(greet_with_title("Smith", title="Prof."))
print()

print("=" * 60)
print("EXPERIMENT 4: *args - variable positional arguments")
print("=" * 60)

def sum_all(*args):
    print(f"args type: {type(args)}")
    print(f"args value: {args}")
    return sum(args)

total = sum_all(1, 2, 3, 4, 5)
print(f"Sum: {total}")
print()

# QUESTION: What if we pass a list?
numbers = [1, 2, 3, 4, 5]
# sum_all(numbers)  # This would treat the list as one argument!
sum_all(*numbers)  # Unpack the list
print()

print("=" * 60)
print("EXPERIMENT 5: **kwargs - variable keyword arguments")
print("=" * 60)

def print_info(**kwargs):
    print(f"kwargs type: {type(kwargs)}")
    for key, value in kwargs.items():
        print(f"  {key}: {value}")

print_info(name="Raushan", age=25, role="AI Engineer")
print()

# Combine *args and **kwargs
def flexible_func(*args, **kwargs):
    print(f"Args: {args}")
    print(f"Kwargs: {kwargs}")

flexible_func(1, 2, 3, name="Raushan", city="Dubai")
print()

print("=" * 60)
print("EXPERIMENT 6: Scope - local vs global")
print("=" * 60)

x = 100  # Global variable

def modify_local():
    x = 50  # Local variable
    print(f"Inside function: x = {x}")

def modify_global():
    global x
    x = 50  # Modifies global x

print(f"Global x: {x}")
modify_local()
print(f"After modify_local: x = {x}")  # Still 100
modify_global()
print(f"After modify_global: x = {x}")  # Changed to 50
print()

print("=" * 60)
print("EXPERIMENT 7: Lambda functions")
print("=" * 60)

# Regular function
def square(x):
    return x ** 2

# Lambda function
square_lambda = lambda x: x ** 2

print(f"Regular: {square(5)}")
print(f"Lambda: {square_lambda(5)}")

# Lambda with multiple arguments
add = lambda x, y: x + y
print(f"Add: {add(3, 4)}")

# Lambda used in sort
students = [("Alice", 95), ("Bob", 87), ("Charlie", 92)]
students_sorted = sorted(students, key=lambda x: x[1], reverse=True)
print(f"Sorted by grade: {students_sorted}")
print()

print("=" * 60)
print("EXPERIMENT 8: Higher-order functions")
print("=" * 60)

numbers = [1, 2, 3, 4, 5, 6, 7, 8, 9, 10]

# map() - apply function to each element
squared = list(map(lambda x: x ** 2, numbers))
print(f"map (squared): {squared}")

# filter() - keep elements where function returns True
evens = list(filter(lambda x: x % 2 == 0, numbers))
print(f"filter (evens): {evens}")

# reduce() - combine elements into single value
from functools import reduce
total = reduce(lambda x, y: x + y, numbers)
print(f"reduce (sum): {total}")

# List comprehension alternative
squared_comp = [x ** 2 for x in numbers]
evens_comp = [x for x in numbers if x % 2 == 0]
print(f"Comprehension (squared): {squared_comp}")
print(f"Comprehension (evens): {evens_comp}")
print()

print("=" * 60)
print("EXPERIMENT 9: Functions as arguments")
print("=" * 60)

def apply_operation(func, x, y):
    return func(x, y)

def add(x, y):
    return x + y

def multiply(x, y):
    return x * y

print(f"Apply add: {apply_operation(add, 5, 3)}")
print(f"Apply multiply: {apply_operation(multiply, 5, 3)}")

# Functions can return functions
def create_multiplier(factor):
    def multiplier(x):
        return x * factor
    return multiplier

double = create_multiplier(2)
triple = create_multiplier(3)
print(f"Double 5: {double(5)}")
print(f"Triple 5: {triple(5)}")
print()

print("=" * 60)
print("EXPERIMENT 10: Decorators (introduction)")
print("=" * 60)

import time

# Simple decorator
def timer(func):
    def wrapper(*args, **kwargs):
        start = time.time()
        result = func(*args, **kwargs)
        end = time.time()
        print(f"{func.__name__} took {end - start:.4f} seconds")
        return result
    return wrapper

@timer
def slow_function():
    time.sleep(0.1)
    return "Done!"

result = slow_function()
print(f"Result: {result}")
print()

# Practical decorator example
def require_args(*arg_names):
    def decorator(func):
        def wrapper(*args, **kwargs):
            for name in arg_names:
                if name not in kwargs:
                    raise ValueError(f"Missing required argument: {name}")
            return func(*args, **kwargs)
        return wrapper
    return decorator

@require_args("name", "email")
def create_user(name, email, age=None):
    return {"name": name, "email": email, "age": age}

user = create_user(name="Raushan", email="raushan@example.com")
print(f"User: {user}")
print()

print("=" * 60)
print("SUMMARY: Function Rules")
print("=" * 60)
print("""
1. def keyword defines a function
2. Parameters have types: positional, keyword, default, *args, **kwargs
3. return sends value back, None if no return
4. Scope: local (inside function) vs global (outside)
5. Lambda: anonymous function for simple operations
6. Higher-order functions: map, filter, reduce
7. Functions are first-class: can pass as arguments, return from functions
8. Decorators: modify function behavior with @syntax

Interview Tips:
- Know *args vs **kwargs
- Understand scope rules
- Practice lambda with sort/map/filter
- Be ready to write a simple decorator
""")

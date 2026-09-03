"""
Day 8: Decorators & Generators - COMPLETE CRASH COURSE
======================================================

DECORATORS: Wrapping functions to add behavior
GENERATORS: Functions that yield values one at a time (memory efficient)
"""

import functools
import time
from collections import Counter

print("=" * 70)
print("PART 1: DECORATORS")
print("=" * 70)

# ─────────────────────────────────────────────────────────────
# 1.1 FUNCTIONS ARE OBJECTS
# ─────────────────────────────────────────────────────────────
print("\n--- 1.1 Functions are Objects ---")

def greet(name):
    return f"Hello, {name}!"

# Assign function to variable
say_hello = greet
print(f"greet('Raushan') = {greet('Raushan')}")
print(f"say_hello('Raushan') = {say_hello('Raushan')}")
print(f"Same function? {greet is say_hello}")

# Functions can be stored in data structures
functions = [greet, str.upper, str.lower]
print(f"Functions list: {functions}")

# ─────────────────────────────────────────────────────────────
# 1.2 PASSING FUNCTIONS AS ARGUMENTS
# ─────────────────────────────────────────────────────────────
print("\n--- 1.2 Functions as Arguments ---")

def apply_func(func, value):
    """Apply a function to a value"""
    return func(value)

print(f"apply_func(str.upper, 'hello') = {apply_func(str.upper, 'hello')}")
print(f"apply_func(len, 'python') = {apply_func(len, 'python')}")
print(f"apply_func(abs, -42) = {apply_func(abs, -42)}")

# ─────────────────────────────────────────────────────────────
# 1.3 CLOSURES (functions that remember)
# ─────────────────────────────────────────────────────────────
print("\n--- 1.3 Closures ---")

def make_multiplier(n):
    """Returns a function that multiplies by n"""
    def multiplier(x):
        return x * n  # 'n' is remembered from outer function
    return multiplier

double = make_multiplier(2)
triple = make_multiplier(3)

print(f"double(5) = {double(5)}")
print(f"triple(5) = {triple(5)}")

# ─────────────────────────────────────────────────────────────
# 1.4 BASIC DECORATOR
# ─────────────────────────────────────────────────────────────
print("\n--- 1.4 Basic Decorator ---")

def log_calls(func):
    """Decorator that logs function calls"""
    def wrapper(*args, **kwargs):
        print(f"  -> Calling {func.__name__}{args}")
        result = func(*args, **kwargs)
        print(f"  -> {func.__name__} returned {result}")
        return result
    return wrapper

@log_calls
def add(a, b):
    return a + b

@log_calls
def multiply(a, b):
    return a * b

result1 = add(3, 5)
result2 = multiply(4, 6)

# ─────────────────────────────────────────────────────────────
# 1.5 @functools.wraps - Preserving metadata
# ─────────────────────────────────────────────────────────────
print("\n--- 1.5 @functools.wraps ---")

def smart_decorator(func):
    @functools.wraps(func)  # Preserves func.__name__, __doc__, etc.
    def wrapper(*args, **kwargs):
        """Wrapper docstring"""
        return func(*args, **kwargs)
    return wrapper

@smart_decorator
def documented_function():
    """This is the real docstring"""
    pass

print(f"Without @wraps: wrapper.__name__ = 'wrapper'")
print(f"With @wraps: documented_function.__name__ = '{documented_function.__name__}'")
print(f"Docstring preserved: '{documented_function.__doc__}'")

# ─────────────────────────────────────────────────────────────
# 1.6 DECORATOR WITH ARGUMENTS
# ─────────────────────────────────────────────────────────────
print("\n--- 1.6 Decorator with Arguments ---")

def repeat(n):
    """Decorator that repeats function call n times"""
    def decorator(func):
        @functools.wraps(func)
        def wrapper(*args, **kwargs):
            results = []
            for i in range(n):
                result = func(*args, **kwargs)
                results.append(result)
            return results
        return wrapper
    return decorator

@repeat(3)
def say_hello(name):
    return f"Hello, {name}!"

results = say_hello("World")
print(f"say_hello('World') called 3 times: {results}")

# ─────────────────────────────────────────────────────────────
# 1.7 PRACTICAL DECORATORS
# ─────────────────────────────────────────────────────────────
print("\n--- 1.7 Practical Decorators ---")

# Timer decorator
def timer(func):
    @functools.wraps(func)
    def wrapper(*args, **kwargs):
        start = time.time()
        result = func(*args, **kwargs)
        end = time.time()
        print(f"  [TIMER] {func.__name__} took {end - start:.4f} seconds")
        return result
    return wrapper

# Cache/Memoize decorator
def cache(func):
    memo = {}
    @functools.wraps(func)
    def wrapper(*args):
        if args not in memo:
            memo[args] = func(*args)
        return memo[args]
    return wrapper

@timer
def slow_add(a, b):
    time.sleep(0.01)  # Simulate slow operation
    return a + b

@cache
def fibonacci(n):
    if n < 2:
        return n
    return fibonacci(n - 1) + fibonacci(n - 2)

print("Timer decorator:")
result = slow_add(10, 20)

print("\nCache decorator (fibonacci):")
print(f"fibonacci(30) = {fibonacci(30)}")

print("\n" + "=" * 70)
print("PART 2: GENERATORS")
print("=" * 70)

# ─────────────────────────────────────────────────────────────
# 2.1 BASIC GENERATOR
# ─────────────────────────────────────────────────────────────
print("\n--- 2.1 Basic Generator ---")

def countdown(n):
    """Generator that counts down from n to 1"""
    print("Starting countdown!")
    while n > 0:
        yield n  # yield pauses the function
        n -= 1
    print("Done!")

# Using the generator
print("Creating countdown generator...")
for num in countdown(5):
    print(f"  {num}")

# ─────────────────────────────────────────────────────────────
# 2.2 GENERATOR EXPRESSIONS
# ─────────────────────────────────────────────────────────────
print("\n--- 2.2 Generator Expressions ---")

# List comprehension (creates whole list in memory)
squares_list = [x**2 for x in range(1000000)]
print(f"List: {type(squares_list)}, size in memory: large")

# Generator expression (creates values one at a time)
squares_gen = (x**2 for x in range(1000000))
print(f"Generator: {type(squares_gen)}, size in memory: tiny")

# They look the same when iterating
print(f"First 5 squares (list): {squares_list[:5]}")
print(f"First 5 squares (gen): {[next(squares_gen) for _ in range(5)]}")

# ─────────────────────────────────────────────────────────────
# 2.3 GENERATOR PIPELINE
# ─────────────────────────────────────────────────────────────
print("\n--- 2.3 Generator Pipeline ---")

def numbers():
    """Generate numbers 1-10"""
    for i in range(1, 11):
        yield i

def doubles(iterable):
    """Double each number"""
    for num in iterable:
        yield num * 2

def evens(iterable):
    """Filter only even numbers"""
    for num in iterable:
        if num % 2 == 0:
            yield num

# Chain generators together (lazy evaluation!)
pipeline = evens(doubles(numbers()))
print("Pipeline: numbers() -> doubles() -> evens()")
print(f"Result: {list(pipeline)}")

# ─────────────────────────────────────────────────────────────
# 2.4 YIELD FROM (delegating to sub-generators)
# ─────────────────────────────────────────────────────────────
print("\n--- 2.4 yield from ---")

def flatten(nested_list):
    """Flatten a nested list using yield from"""
    for sublist in nested_list:
        yield from sublist  # Delegates to the sub-iterator

nested = [[1, 2, 3], [4, 5], [6, 7, 8, 9]]
print(f"Nested: {nested}")
print(f"Flattened: {list(flatten(nested))}")

# ─────────────────────────────────────────────────────────────
# 2.5 INFINITE GENERATORS
# ─────────────────────────────────────────────────────────────
print("\n--- 2.5 Infinite Generators ---")

def fibonacci_infinite():
    """Infinite Fibonacci sequence"""
    a, b = 0, 1
    while True:
        yield a
        a, b = b, a + b

# Take only what you need
fib = fibonacci_infinite()
first_10 = [next(fib) for _ in range(10)]
print(f"First 10 Fibonacci: {first_10}")

# ─────────────────────────────────────────────────────────────
# 2.6 GENERATOR USE CASES
# ─────────────────────────────────────────────────────────────
print("\n--- 2.6 Real-World Generator Use Cases ---")

# Reading large files line by line
def read_large_file(filepath):
    """Memory-efficient file reading"""
    with open(filepath, 'r') as f:
        for line in f:
            yield line.strip()

# Processing streaming data
def process_stream(data_stream):
    """Process data as it arrives"""
    for data in data_stream:
        yield data.upper().strip()

# Example with simulated stream
simulated_stream = ["  hello ", " WORLD ", " python "]
processed = list(process_stream(simulated_stream))
print(f"Stream processing: {processed}")

print("\n" + "=" * 70)
print("PART 3: EXERCISES")
print("=" * 70)

# ─────────────────────────────────────────────────────────────
# EXERCISE 1: Create a @debug decorator
# ─────────────────────────────────────────────────────────────
print("\n--- EXERCISE 1: @debug decorator ---")

def debug(func):
    """Decorator that shows function name and arguments"""
    @functools.wraps(func)
    def wrapper(*args, **kwargs):
        args_repr = [repr(a) for a in args]
        kwargs_repr = [f"{k}={v!r}" for k, v in kwargs.items()]
        signature = ", ".join(args_repr + kwargs_repr)
        print(f"  [DEBUG] {func.__name__}({signature})")
        result = func(*args, **kwargs)
        print(f"  [DEBUG] {func.__name__} returned {result!r}")
        return result
    return wrapper

@debug
def calculate(x, y, operation="add"):
    if operation == "add":
        return x + y
    elif operation == "multiply":
        return x * y

calculate(5, 3)
calculate(5, 3, operation="multiply")

# ─────────────────────────────────────────────────────────────
# EXERCISE 2: Create a generator for prime numbers
# ─────────────────────────────────────────────────────────────
print("\n--- EXERCISE 2: Prime number generator ---")

def primes():
    """Generate infinite prime numbers"""
    yield 2  # First prime
    candidate = 3
    while True:
        is_prime = True
        for i in range(2, int(candidate**0.5) + 1):
            if candidate % i == 0:
                is_prime = False
                break
        if is_prime:
            yield candidate
        candidate += 2  # Check only odd numbers

# Get first 10 primes
prime_gen = primes()
first_10_primes = [next(prime_gen) for _ in range(10)]
print(f"First 10 primes: {first_10_primes}")

# ─────────────────────────────────────────────────────────────
# EXERCISE 3: Generator pipeline for data processing
# ─────────────────────────────────────────────────────────────
print("\n--- EXERCISE 3: Data processing pipeline ---")

def read_data():
    """Simulate reading raw data"""
    raw_data = [
        "  John Smith, 25, Engineer ",
        "  Jane Doe, 30, Designer ",
        "  Bob Johnson, 35, Manager ",
    ]
    for line in raw_data:
        yield line

def clean_data(stream):
    """Strip whitespace"""
    for line in stream:
        yield line.strip()

def parse_data(stream):
    """Parse CSV-like data"""
    for line in stream:
        name, age, role = line.split(", ")
        yield {"name": name, "age": int(age), "role": role}

def filter_by_age(stream, min_age):
    """Filter by minimum age"""
    for record in stream:
        if record["age"] >= min_age:
            yield record

# Build the pipeline
pipeline = filter_by_age(
    parse_data(
        clean_data(
            read_data()
        )
    ),
    min_age=30
)

print("Pipeline: read -> clean -> parse -> filter(age >= 30)")
for person in pipeline:
    print(f"  {person}")

print("\n" + "=" * 70)
print("COMPLETE! You now know Decorators & Generators!")
print("=" * 70)

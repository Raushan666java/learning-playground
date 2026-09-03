"""
Day 8 Exercises: Decorators & Generators
Practice these to solidify your understanding.
Scientific Method: Predict -> Run -> Analyze
"""

print("=" * 60)
print("EXERCISE 1: Basic decorator")
print("=" * 60)

# TODO: Create a decorator @log_calls that prints
# "Calling function_name..." before and "Done with function_name." after

import functools

def log_calls(func):
    # Your code here:
    # 1. Use @functools.wraps(func) on the wrapper
    # 2. Print "Calling {func.__name__}..."
    # 3. Call the function
    # 4. Print "Done with {func.__name__}."
    pass

# Uncomment to test:
# @log_calls
# def greet(name):
#     print(f"Hello, {name}!")
#
# greet("Raushan")

print()

print("=" * 60)
print("EXERCISE 2: Decorator with arguments")
print("=" * 60)

# TODO: Create @repeat(n) that calls a function n times
# Usage: @repeat(3) -> calls function 3 times

def repeat(n):
    # Your code here:
    # 1. Define a decorator that wraps the function
    # 2. Call the function n times in a loop
    # 3. Return the wrapper
    pass

# Uncomment to test:
# @repeat(3)
# def say_hello():
#     print("Hello!")
#
# say_hello()

print()

print("=" * 60)
print("EXERCISE 3: Generator with yield")
print("=" * 60)

# TODO: Create a generator that yields Fibonacci numbers
# fibonacci(5) should yield: 0, 1, 1, 2, 3

def fibonacci(n):
    # Your code here:
    # 1. Start with a, b = 0, 1
    # 2. Loop n times
    # 3. yield a
    # 4. a, b = b, a + b
    pass

# Uncomment to test:
# for num in fibonacci(5):
#     print(num, end=" ")
# print()

print()

print("=" * 60)
print("EXERCISE 4: Generator pipeline")
print("=" * 60)

# TODO: Create generators that chain together:
# 1. numbers() -> yields 1, 2, 3, 4, 5
# 2. doubles(n) -> yields n*2 for each input
# 3. evens(n) -> yields only even numbers
# Chain: numbers() -> doubles() -> evens()

def numbers():
    # Your code here: yield 1, 2, 3, 4, 5
    pass

def doubles(iterable):
    # Your code here: yield x*2 for each x
    pass

def evens(iterable):
    # Your code here: yield x if x is even
    pass

# Uncomment to test:
# pipeline = evens(doubles(numbers()))
# for num in pipeline:
#     print(num, end=" ")
# print()

print()

print("=" * 60)
print("EXERCISE 5: yield from")
print("=" * 60)

# TODO: Create a generator that flattens a nested list
# flatten([[1,2], [3,4], [5]]) -> yields 1,2,3,4,5

def flatten(nested_list):
    # Your code here:
    # 1. Loop through each sublist
    # 2. yield from sublist (delegates to sub-generator)
    pass

# Uncomment to test:
# for num in flatten([[1, 2], [3, 4], [5]]):
#     print(num, end=" ")
# print()

print()

print("=" * 60)
print("EXERCISE 6: Real-world decorator (timing)")
print("=" * 60)

# TODO: Create @timer decorator that measures execution time
# Usage:
# @timer
# def slow_function():
#     time.sleep(0.1)

import time

def timer(func):
    # Your code here:
    # 1. Wrap the function
    # 2. Record start time
    # 3. Call function
    # 4. Record end time
    # 5. Print "{func.__name__} took {end - start:.4f} seconds"
    # 6. Return the result
    pass

# Uncomment to test:
# @timer
# def slow_function():
#     time.sleep(0.1)
#
# slow_function()

print()
print("=" * 60)
print("COMPLETE! Uncomment the test code and run.")
print("=" * 60)

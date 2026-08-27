"""
Day 4 Exercises: Functions
Practice these to solidify your understanding.
Scientific Method: Predict -> Run -> Analyze
"""

print("=" * 60)
print("EXERCISE 1: Basic function")
print("=" * 60)

# TODO: Write a function that takes a list of numbers and returns the average
# Example: [1, 2, 3, 4, 5] -> 3.0

def calculate_average(numbers):
    # Your code here:
    return sum(numbers) / len(numbers)

print(f"Average of [1,2,3,4,5]: {calculate_average([1, 2, 3, 4, 5])}")
print(f"Average of [10, 20, 30]: {calculate_average([10, 20, 30])}")
print()

print("=" * 60)
print("EXERCISE 2: Default parameters")
print("=" * 60)

# TODO: Write a function that greets a person
# Default greeting is "Hello", but can be customized
# Example: greet("Raushan") -> "Hello, Raushan!"
#          greet("Raushan", "Good morning") -> "Good morning, Raushan!"

def greet(name, greeting="Hello"):
    # Your code here:
    return f"{greeting}, {name}!"

print(greet("Raushan"))
print(greet("Alice", "Good morning"))
print(greet("Bob", "Hey"))
print()

print("=" * 60)
print("EXERCISE 3: *args")
print("=" * 60)

# TODO: Write a function that takes any number of numbers and returns the largest
# Example: find_max(5, 3, 8, 1, 9) -> 9

def find_max(*args):
    # Your code here:
    return max(args)

print(f"Max of 5,3,8,1,9: {find_max(5, 3, 8, 1, 9)}")
print(f"Max of 10,20: {find_max(10, 20)}")
print()

print("=" * 60)
print("EXERCISE 4: **kwargs")
print("=" * 60)

# TODO: Write a function that creates a profile dictionary
# Should accept name, age, and any other optional info
# Example: create_profile("Raushan", 25, city="Dubai", job="AI Engineer")
#          -> {"name": "Raushan", "age": 25, "city": "Dubai", "job": "AI Engineer"}

def create_profile(name, age, **kwargs):
    # Your code here:
    return {"name": name, "age": age, **kwargs}

profile = create_profile("Raushan", 25, city="Dubai", job="AI Engineer")
print(f"Profile: {profile}")
print()

print("=" * 60)
print("EXERCISE 5: Scope")
print("=" * 60)

# TODO: Write code that demonstrates global vs local scope
# Create a global counter, then write functions to increment and get it

counter = 0  # Global

def increment():
    # Your code here:
    global counter
    counter += 1

def get_counter():
    # Your code here:
    global counter
    return counter

increment()
increment()
increment()
print(f"Counter after 3 increments: {get_counter()}")
print()

print("=" * 60)
print("EXERCISE 6: Lambda + sort")
print("=" * 60)

# TODO: Sort this list of dictionaries by grade (highest first)
students = [
    {"name": "Alice", "grade": 85},
    {"name": "Bob", "grade": 92},
    {"name": "Charlie", "grade": 88},
    {"name": "Diana", "grade": 95}
]

# Your code here:
sorted_students = sorted(students, key=lambda s: s["grade"], reverse=True)
# sorted_students = []  # Sort using lambda

print("Sorted by grade (highest first):")
for s in sorted_students:
    print(f"  {s['name']}: {s['grade']}")
print()

print("=" * 60)
print("EXERCISE 7: Higher-order functions")
print("=" * 60)

# TODO: Use map, filter, reduce to process this list
from functools import reduce

numbers = [1, 2, 3, 4, 5, 6, 7, 8, 9, 10]

# 1. Use map to get squares of all numbers
squares = list(map(lambda x: x ** 2, numbers))  # Your code here

# 2. Use filter to get only odd numbers
odds = list(filter(lambda x: x % 2 != 0, numbers))  # Your code here

# 3. Use reduce to get product of all numbers
product = reduce(lambda x, y: x * y, numbers)  # Your code here

print(f"Numbers: {numbers}")
print(f"Squares: {squares}")
print(f"Odds: {odds}")
print(f"Product: {product}")
print()

print("=" * 60)
print("EXERCISE 8: Functions as arguments")
print("=" * 60)

# TODO: Write a function that applies a list of operations to a number
# Example: apply_operations(5, [lambda x: x+1, lambda x: x*2, lambda x: x**2])
#          -> 5+1=6, 6*2=12, 12**2=144 -> 144

def apply_operations(value, operations):
    # Your code here:
    result = value
    for op in operations:
        result = op(result)
    return result

result = apply_operations(5, [
    lambda x: x + 1,
    lambda x: x * 2,
    lambda x: x ** 2
])
print(f"5 -> +1 -> *2 -> ^2 = {result}")
print()

print("=" * 60)
print("EXERCISE 9: Decorator")
print("=" * 60)

# TODO: Write a decorator that logs function calls
# Should print "Calling function_name with args=(...) kwargs={...}"
# and "function_name returned result"

def log_calls(func):
    # Your code here:
    def wrapper(*args, **kwargs):
        print(f"Calling {func.__name__} with args={args} kwargs={kwargs}")
        result = func(*args, **kwargs)
        print(f"{func.__name__} returned {result}")
        return result
    return wrapper

@log_calls
def add(a, b):
    return a + b

result = add(3, 5)
print(f"Result: {result}")
print()

print("=" * 60)
print("EXERCISE 10: Recursive function (Interview Classic!)")
print("=" * 60)

# TODO: Write a recursive function to calculate factorial
# Factorial of n = n * (n-1) * (n-2) * ... * 1
# Example: factorial(5) = 5 * 4 * 3 * 2 * 1 = 120

def factorial(n):
    # Your code here:
    if n == 0:
        return 1
    else:
        return n * factorial(n - 1)
    # Base case: factorial(0) = 1
    # Recursive case: factorial(n) = n * factorial(n-1)

print(f"factorial(0) = {factorial(0)}")
print(f"factorial(1) = {factorial(1)}")
print(f"factorial(5) = {factorial(5)}")
print(f"factorial(10) = {factorial(10)}")
print()

print("=" * 60)
print("COMPLETE! Run your code and check outputs.")
print("=" * 60)

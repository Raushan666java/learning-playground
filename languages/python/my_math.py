"""
my_math.py - Custom module for Day 5 exercise
This module can be imported by other files.
"""


def add(a, b):
    """Add two numbers and return the result."""
    return a + b


def subtract(a, b):
    """Subtract b from a and return the result."""
    return a - b


def multiply(a, b):
    """Multiply two numbers and return the result."""
    return a * b


def divide(a, b):
    """Divide a by b and return the result."""
    if b == 0:
        raise ValueError("Cannot divide by zero!")
    return a / b


def power(base, exponent):
    """Raise base to the power of exponent."""
    return base ** exponent


def factorial(n):
    """Calculate factorial of n (recursive)."""
    if n <= 1:
        return 1
    return n * factorial(n - 1)


if __name__ == "__main__":
    # This code only runs when my_math.py is executed directly
    print("Testing my_math module...")
    print(f"add(3, 4) = {add(3, 4)}")
    print(f"multiply(3, 4) = {multiply(3, 4)}")
    print(f"factorial(5) = {factorial(5)}")
# calc/advanced.py
import math

def power(base, exp):
    return base ** exp

def sqrt(n):
    if n < 0:
        raise ValueError("Cannot sqrt negative number")
    return math.sqrt(n)

def factorial(n):
    return math.factorial(n)

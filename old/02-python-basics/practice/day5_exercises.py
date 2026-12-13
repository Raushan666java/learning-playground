"""
Day 5 Exercises: Modules and Packages
Practice these to solidify your understanding.
Scientific Method: Predict -> Run -> Analyze
"""

print("=" * 60)
print("EXERCISE 1: Import my_math module")
print("=" * 60)

# TODO: Import the my_math module and use its functions
# my_math.py should be in the same directory

# Your code here:
import my_math

print(f"add(5, 3) = {my_math.add(5, 3)}")
print(f"divide(10, 2) = {my_math.divide(10, 2)}")

print()

print("=" * 60)
print("EXERCISE 2: from-import subset")
print("=" * 60)

# TODO: Import only sqrt and pow from math module
# Then use them directly without math. prefix

# Your code here:

from math import sqrt, pow
print(f"sqrt(81) = {sqrt(81)}")
print(f"pow(2, 10) = {pow(2, 10)}")

print()

print("=" * 60)
print("EXERCISE 3: Random password generator")
print("=" * 60)

# TODO: Generate a random 8-character password
# Use: random.choice, string module
# Should contain letters and digits

import random
import string

def generate_password(length=8):
    # Your code here:
    # Hint: string.ascii_letters + string.digits

    characters = string.ascii_letters + string.digits
    password = ''.join(random.choice(characters) for _ in range(length))
    return password

password = generate_password(8)
print(f"Generated password: {password}")
print(f"Length: {len(password)}")
print()

print("=" * 60)
print("EXERCISE 4: Date arithmetic")
print("=" * 60)

# TODO: Calculate days until your next birthday
# Use datetime module

from datetime import date

def days_until_birthday(month, day):
    # Your code here:
    # 1. Get today's date
    today = date.today()
    
    # 2. Create birthday this year
    birthday = date(today.year, month, day)
    
    # 3. If past, use next year
    if birthday < today:
        birthday = date(today.year + 1, month, day)
    
    # 4. Return difference in days
    return (birthday - today).days

print(f"Days until birthday (7/25): {days_until_birthday(7, 25)}")
print()

print("=" * 60)
print("EXERCISE 5: Word frequency counter")
print("=" * 60)

# TODO: Count word frequencies in a sentence using Counter
# Find the most common word

from collections import Counter

sentence = "the quick brown fox jumps over the lazy dog and the quick cat"

# Your code here:
# 1. Split sentence into words
# 2. Use Counter
# 3. Show the most common word

print()

print("=" * 60)
print("EXERCISE 6: JSON serialization")
print("=" * 60)

# TODO: Convert this nested dictionary to JSON string and back
# Show that data is preserved

import json

data = {
    "name": "AI Engineer",
    "projects": [
        {"name": "RAG System", "stack": ["Python", "LangChain"]},
        {"name": "Chatbot", "stack": ["FastAPI", "React"]}
    ],
    "salary_range": [20000, 45000]
}

# Your code here:
# 1. json.dumps(data) -> json_str
# 2. json.loads(json_str) -> back
# 3. Print both, print type of each

print()

print("=" * 60)
print("EXERCISE 7: File counter with os")
print("=" * 60)

# TODO: Count how many .py files are in the current directory
# Use os module

import os

# Your code here:
# 1. os.listdir('.') to get all files
# 2. Filter by endswith('.py')
# 3. Return the count

print()

print("=" * 60)
print("EXERCISE 8: Math statistics with statistics module")
print("=" * 60)

# TODO: Use statistics module to analyze this data
# Find mean, median, and standard deviation

import statistics

scores = [85, 92, 78, 88, 95, 90, 84, 91]

# Your code here:
# mean = statistics.mean(scores)
# median = ...
# stdev = ...

print()

print("=" * 60)
print("EXERCISE 9: Module documentation (interview style)")
print("=" * 60)

# TODO: Use dir() and help() to explore modules
# Answer: What are 3 functions in the collections module?
# What does collections.deque do?

# Your code here (uncomment to run):
# import collections
# print("collections functions:", [x for x in dir(collections) if not x.startswith('_')])

# ANSWER THESE QUESTIONS:
print("1. What are 3 data structures in collections?")
print("   Answer: ")
print()
print("2. What is a deque and when would you use it?")
print("   Answer: ")
print()
print("3. What is the difference between a tuple and namedtuple?")
print("   Answer: ")
print()

print("=" * 60)
print("EXERCISE 10: Build a mini calculator package")
print("=" * 60)

# TODO: Create two files in a 'calc' package:
# calc/__init__.py - empty file (marks it as package)
# calc/basic.py - has add, subtract functions
# calc/advanced.py - has power, sqrt functions
#
# Then import from it here

# Your code here:
# from calc.basic import add, subtract
# from calc.advanced import power

# print(f"add(5, 3) = {add(5, 3)}")
# print(f"subtract(5, 3) = {subtract(5, 3)}")

print("\n(Create the calc/ package files and uncomment the imports)")

print()
print("=" * 60)
print("COMPLETE! Run your code and check outputs.")
print("=" * 60)
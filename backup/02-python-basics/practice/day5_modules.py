"""
Day 5: Modules and Packages - import, from, __name__, creating modules
Scientific Method: Observe -> Hypothesize -> Experiment -> Analyze -> Conclude
"""

print("=" * 60)
print("EXPERIMENT 1: Import built-in modules")
print("=" * 60)

import math
import random
import datetime

# math module
print(f"math.pi = {math.pi}")
print(f"math.sqrt(16) = {math.sqrt(16)}")
print(f"math.floor(3.7) = {math.floor(3.7)}")
print(f"math.ceil(3.2) = {math.ceil(3.2)}")
print()

# random module
print(f"random.random() = {random.random()}")  # 0 to 1
print(f"random.randint(1, 10) = {random.randint(1, 10)}")
print(f"random.choice(['a', 'b', 'c']) = {random.choice(['a', 'b', 'c'])}")
print()

# datetime module
now = datetime.datetime.now()
print(f"Now: {now}")
print(f"Year: {now.year}, Month: {now.month}, Day: {now.day}")
print()

print("=" * 60)
print("EXPERIMENT 2: from-import")
print("=" * 60)

from math import sqrt, pi
from datetime import date, timedelta

print(f"sqrt(25) = {sqrt(25)}")
print(f"pi = {pi}")
print()

today = date.today()
tomorrow = today + timedelta(days=1)
print(f"Today: {today}")
print(f"Tomorrow: {tomorrow}")
print()

# QUESTION: What's the difference between import math vs from math import sqrt?
# import math -> use math.sqrt()
# from math import sqrt -> use sqrt() directly
print()

print("=" * 60)
print("EXPERIMENT 3: import as (alias)")
print("=" * 60)

import numpy as np
import pandas as pd

# Common aliases in AI
# numpy -> np
# pandas -> pd
# matplotlib.pyplot -> plt
# tensorflow -> tf
# torch -> 

print("In AI projects, you'll see:")
print("  import numpy as np")
print("  import pandas as pd")
print("  import matplotlib.pyplot as plt")
print("  import tensorflow as tf")
print()

print("=" * 60)
print("EXPERIMENT 4: Create your own module")
print("=" * 60)
print("""
Create a file called my_math.py with:

def add(a, b):
    return a + b

def multiply(a, b):
    return a * b

Then import it:
import my_math
result = my_math.add(3, 4)
""")

# Try importing the module we'll create
try:
    import my_math
    print(f"my_math.add(3, 4) = {my_math.add(3, 4)}")
    print(f"my_math.multiply(3, 4) = {my_math.multiply(3, 4)}")
except ImportError:
    print("my_math.py doesn't exist yet. We'll create it in experiments!")
print()

print("=" * 60)
print("EXPERIMENT 5: __name__ == __main__")
print("=" * 60)

print(f"__name__ for this file: '{__name__}'")
print("""
When you run a file directly:  __name__ = '__main__'
When you import a file:        __name__ = 'filename'

This lets you write code that only runs when the file is executed directly:
if __name__ == '__main__':
    main()
""")
print()

print("=" * 60)
print("EXPERIMENT 6: dir() and help()")
print("=" * 60)

import math
print("Functions in math module:")
math_functions = [x for x in dir(math) if not x.startswith('_')]
print(math_functions[:10], "...")  # First 10
print(f"Total: {len(math_functions)} functions")
print()

# Help on a specific function
import random
print("help(random.randint):")
help(random.randint)
print()

print("=" * 60)
print("EXPERIMENT 7: os module - file operations")
print("=" * 60)

import os

print(f"Current directory: {os.getcwd()}")
print(f"List files: {os.listdir('.')[:5]}...")

# Get environment variables
print(f"PATH contains: {os.environ.get('PATH', '')[:80]}...")
print()

print("=" * 60)
print("EXPERIMENT 8: sys module")
print("=" * 60)

import sys

print(f"Python version: {sys.version}")
print(f"Executable: {sys.executable}")
print(f"Command line args: {sys.argv}")
print()

print("=" * 60)
print("EXPERIMENT 9: collections module")
print("=" * 60)

from collections import Counter, defaultdict, namedtuple

# Counter - count occurrences
words = ["apple", "banana", "apple", "cherry", "banana", "apple"]
counts = Counter(words)
print(f"Counter: {counts}")
print(f"Most common: {counts.most_common(2)}")
print()

# defaultdict - default value for missing keys
person = defaultdict(list)
person["skills"].append("Python")
person["skills"].append("ML")
print(f"defaultdict: {dict(person)}")
print()

# namedtuple - tuple with named fields
Point = namedtuple("Point", ["x", "y"])
p = Point(10, 20)
print(f"namedtuple: ({p.x}, {p.y})")
print()

print("=" * 60)
print("EXPERIMENT 10: json module")
print("=" * 60)

import json

# Dictionary to JSON
person = {"name": "Raushan", "age": 25, "skills": ["Python", "ML"]}
json_str = json.dumps(person)
print(f"Dict -> JSON: {json_str}")
print(f"Type: {type(json_str)}")
print()

# JSON to dictionary
parsed = json.loads(json_str)
print(f"JSON -> Dict: {parsed}")
print(f"Type: {type(parsed)}")
print()

print("=" * 60)
print("SUMMARY: Module Rules")
print("=" * 60)
print("""
1. import <module> - brings entire module
   use: module.function()
2. from <module> import <item> - brings specific items
   use: function() directly
3. import <module> as <alias> - custom name
   use: np.array()
4. Built-in modules: math, random, datetime, os, sys, json, collections
5. __name__ == '__main__' - run code only when file executed directly
6. dir(module) - list everything in module
7. help(module) - show documentation

Common AI imports:
- numpy as np
- pandas as pd
- matplotlib.pyplot as plt
- sklearn, tensorflow, torch
- from fastapi import FastAPI
""")
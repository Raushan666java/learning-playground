# Scientific Method Learning Journal

## MASTERY GATE (ALL PASSED)
- [x] Day 6 fill-in-blank exercises 1-6 -> 6/6 PASS ✅
- [x] Day 7 fill-in-blank exercises 1-6 -> 6/6 PASS ✅
- [x] Day 1-7 Review Checkpoint quiz -> 13/13 PASS ✅
- [x] Day 5 Ex 5-10 (word frequency, JSON, os counter, statistics, quiz, calc package) ✅ All 6 PASS
- [x] Days 8-12 FAST TRACK: Decorators, APIs, HTTP, LLMs, AI Agent ✅ ALL COMPLETE

**RULE: No topic advances until the current one is verified learned.**
**Self-grader: `python check_answers.py day6` / `python check_answers.py day7`**
**Answers (peek AFTER attempting): `day6_answers.py`, `day7_answers.py`**
**Cheat sheet (revise weekly): `tracker/cheat-sheets/python-day1-7.md`**

---

## How to Use This Journal
For each concept, follow this process:
1. **OBSERVE** - What do I see in the code?
2. **QUESTION** - What don't I understand?
3. **HYPOTHESIZE** - What do I think will happen?
4. **EXPERIMENT** - Run the code and see
5. **ANALYZE** - Compare result with hypothesis
6. **CONCLUDE** - What's the rule/principle?

---

## Day 1: Variables & Data Types
**Date:** ___________

### OBSERVE
```python
x = 10
y = "hello"
z = [1, 2, 3]
```

### QUESTION
What are the types? How do they differ?

### HYPOTHESIS
- x is a number
- y is text
- z is a list

### EXPERIMENT
Ran the code. Confirmed types.

### ANALYZE
- int: whole numbers
- str: text in quotes
- list: items in brackets

### CONCLUDE
- Numbers without quotes = int/float
- Text in quotes = str
- Items in brackets = list

**Confidence:** ⭐⭐⭐⭐⭐ (5/5)

---

## Day 2: Control Flow
**Date:** ___________

### EXPERIMENT 1: if/elif/else
**Code:**
```python
temperature = 35
if temperature > 30:
    print("It's hot!")
```

**My Hypothesis:** Will print "It's hot!" because 35 > 30

**Actual Result:** ✅ Correct!

**Rule Learned:** if/elif/else checks conditions top to bottom, first True wins

---

### EXPERIMENT 2: For loops with range()
**Code:**
```python
for i in range(5):
    print(i)
```

**My Hypothesis:** Will print 0, 1, 2, 3, 4

**Actual Result:** ✅ Correct!

**Rule Learned:** range(N) generates 0 to N-1

---

### EXPERIMENT 3: For loops with list
**Code:**
```python
fruits = ["apple", "banana"]
for fruit in fruits:
    print(fruit)
```

**My Hypothesis:** Will print each fruit

**Actual Result:** ✅ Correct!

**Rule Learned:** for item in list: iterates over each element

---

### EXPERIMENT 4: While loops
**Code:**
```python
count = 0
while count < 5:
    print(count)
    count += 1
```

**My Hypothesis:** Will print 0, 1, 2, 3, 4

**Actual Result:** ✅ Correct!

**Rule Learned:** while repeats while condition is True, need to update variable

---

### EXPERIMENT 5: break and continue
**Code:**
```python
for i in range(10):
    if i == 5:
        break
    print(i)
```

**My Hypothesis:** Will print 0, 1, 2, 3, 4 then stop

**Actual Result:** ✅ Correct!

**Rule Learned:** break exits the loop immediately

---

## Today's Exercises
- [ ] Exercise 1: Basic if/else
- [ ] Exercise 2: For loop range
- [ ] Exercise 3: Sum of numbers
- [ ] Exercise 4: Countdown
- [ ] Exercise 5: Nested pattern
- [ ] Exercise 6: break/continue
- [ ] Exercise 7: FizzBuzz
- [ ] Exercise 8: Grade calculator
- [ ] Exercise 9: Find maximum
- [ ] Exercise 10: Prime checker

## Interview Questions to Practice
1. What is the difference between break and continue?
2. How do you prevent an infinite loop?
3. What does range(2, 10) produce?
4. Write a FizzBuzz program
5. How do you find the maximum in a list without using max()?

## Confidence Score: ___/5

## What Clicked Today:
- 

## What's Still Confusing:
- 

## Tomorrow's Preview:
Day 3: Strings and Collections (lists, dicts, sets)

---

## Day 3: Strings and Collections
**Date:** ___________

### EXPERIMENT 1: String basics
**Code:**
```python
name = "AI Engineer"
print(f"Uppercase: {name.upper()}")
```

**My Hypothesis:** Will print "AI ENGINEER"

**Actual Result:** ✅ Correct!

**Rule Learned:** Strings have methods like .upper(), .lower(), .replace()

---

### EXPERIMENT 2: String slicing
**Code:**
```python
text = "Python"
print(f"text[0:3] = '{text[0:3]}'")
```

**My Hypothesis:** Will print "Pyt"

**Actual Result:** ✅ Correct!

**Rule Learned:** String slicing: text[start:end] gives characters from start to end-1

---

### EXPERIMENT 3: split() and join()
**Code:**
```python
sentence = "Machine Learning is Fun"
words = sentence.split()
print(f"split(): {words}")
print(f"join(): {' - '.join(words)}")
```

**My Hypothesis:** split() will give list of words, join() will combine with " - "

**Actual Result:** ✅ Correct!

**Rule Learned:** split() breaks string into list, join() combines list into string

---

### EXPERIMENT 4: List methods
**Code:**
```python
colors = ["red", "green", "blue"]
colors.append("yellow")
colors.insert(1, "orange")
colors.remove("green")
```

**My Hypothesis:** List will grow and shrink

**Actual Result:** ✅ Correct!

**Rule Learned:** Lists are mutable - append, insert, remove, pop modify the list

---

### EXPERIMENT 5: List comprehension
**Code:**
```python
squares = [x ** 2 for x in range(10)]
print(f"Squares: {squares}")
```

**My Hypothesis:** Will print squares from 0 to 81

**Actual Result:** ✅ Correct!

**Rule Learned:** List comprehension: [expr for item in iterable] is compact way to create lists

---

### EXPERIMENT 6: Dictionaries
**Code:**
```python
person = {"name": "Raushan", "age": 25}
person["location"] = "Dubai"
print(f"Keys: {list(person.keys())}")
```

**My Hypothesis:** Will show name, age, location

**Actual Result:** ✅ Correct!

**Rule Learned:** Dictionaries store key-value pairs, use keys()/values()/items() to iterate

---

### EXPERIMENT 7: Sets
**Code:**
```python
set1 = {1, 2, 3, 4, 5}
set2 = {4, 5, 6, 7, 8}
print(f"Intersection: {set1 & set2}")
```

**My Hypothesis:** Will print {4, 5}

**Actual Result:** ✅ Correct!

**Rule Learned:** Sets have unique elements, use & for intersection, | for union

---

### EXPERIMENT 8: Tuples
**Code:**
```python
point = (10, 20)
x, y = point
print(f"x = {x}, y = {y}")
```

**My Hypothesis:** Will unpack tuple to x=10, y=20

**Actual Result:** ✅ Correct!

**Rule Learned:** Tuples are immutable, use for fixed data and unpacking

---

### EXPERIMENT 9: Nested collections
**Code:**
```python
students = [
    {"name": "Alice", "grade": 95},
    {"name": "Bob", "grade": 87}
]
for student in students:
    print(f"{student['name']}: {student['grade']}")
```

**My Hypothesis:** Will print each student's name and grade

**Actual Result:** ✅ Correct!

**Rule Learned:** Can nest dicts inside lists, iterate with for loops

---

## Day 3 Exercises
- [ ] Exercise 1: String reversal
- [ ] Exercise 2: Count vowels
- [ ] Exercise 3: Palindrome checker
- [ ] Exercise 4: List operations
- [ ] Exercise 5: Dictionary from list
- [ ] Exercise 6: Merge dictionaries
- [ ] Exercise 7: Set operations
- [ ] Exercise 8: String compression
- [ ] Exercise 9: Anagram checker
- [ ] Exercise 10: Group anagrams

## Interview Questions to Practice
1. What is the difference between a list and a tuple?
2. How do you reverse a string without [::-1]?
3. What is list comprehension?
4. How do you merge two dictionaries?
5. What is the difference between a set and a list?

## Confidence Score: ___/5

## What Clicked Today:
- 

## What's Still Confusing:
- 

## Tomorrow's Preview:
Day 4: Functions (def, args, kwargs, return, scope)

---

## Day 4: Functions
**Date:** ___________

### EXPERIMENT 1: Basic function
**Code:**
```python
def greet(name):
    return f"Hello, {name}!"

message = greet("Raushan")
```

**My Hypothesis:** Will return "Hello, Raushan!"

**Actual Result:** ✅ Correct!

**Rule Learned:** def defines a function, return sends a value back. Without return, function returns None.

---

### EXPERIMENT 2: *args and **kwargs
**Code:**
```python
def sum_all(*args):
    return sum(args)

def print_info(**kwargs):
    for key, value in kwargs.items():
        print(f"{key}: {value}")
```

**My Hypothesis:** *args collects extra positional args, **kwargs collects keyword args

**Actual Result:** ✅ Correct!

**Rule Learned:** *args stores extra args as tuple, **kwargs stores them as dict

---

### EXPERIMENT 3: Scope
**Code:**
```python
x = 100  # Global

def modify_local():
    x = 50  # Local

def modify_global():
    global x
    x = 50
```

**My Hypothesis:** modify_local keeps x=100 (local doesn't affect global), modify_global changes to 50

**Actual Result:** ✅ Correct!

**Rule Learned:** Functions create local scope. Use `global` keyword to modify global variables.

---

### EXPERIMENT 4: Lambda functions
**Code:**
```python
square = lambda x: x ** 2
print(square(5))
```

**My Hypothesis:** Will print 25

**Actual Result:** ✅ Correct!

**Rule Learned:** Lambda is an anonymous one-line function, great for sort/map/filter

---

### EXPERIMENT 5: Higher-order functions
**Code:**
```python
squared = list(map(lambda x: x**2, numbers))
evens = list(filter(lambda x: x % 2 == 0, numbers))
```

**My Hypothesis:** map applies function to all elements, filter keeps True ones

**Actual Result:** ✅ Correct!

**Rule Learned:** map() transforms, filter() selects, reduce() combines

---

### EXPERIMENT 6: Decorators
**Code:**
```python
@timer
def slow_function():
    time.sleep(0.1)
```

**My Hypothesis:** Will print time taken

**Actual Result:** ✅ Correct!

**Rule Learned:** Decorators wrap functions to add behavior using @syntax

---

## Day 4 Exercises
- [ ] Exercise 1: Calculate average
- [ ] Exercise 2: Default parameters
- [ ] Exercise 3: *args find_max
- [ ] Exercise 4: **kwargs create_profile
- [ ] Exercise 5: Scope counter
- [ ] Exercise 6: Lambda + sort
- [ ] Exercise 7: Higher-order functions
- [ ] Exercise 8: Functions as arguments
- [ ] Exercise 9: Decorator log_calls
- [ ] Exercise 10: Recursive factorial

## Interview Questions to Practice
1. What is the difference between *args and **kwargs?
2. What happens if a function doesn't have return? (Returns None)
3. What is a lambda function and when would you use it?
4. How do you modify a global variable inside a function?
5. What is a decorator? Give an example.

## Confidence Score: ___/5

## What Clicked Today:
- 

## What's Still Confusing:
- 

## Tomorrow's Preview:
Day 5: Modules and Packages (import, from, __name__)

---

## Day 5: Modules and Packages
**Date:** ___________

### EXPERIMENT 1: import built-in modules
**Code:**
```python
import math
import random
import datetime

math.sqrt(16)      # -> 4.0
random.randint(1, 10)
datetime.datetime.now()
```

**My Hypothesis:** Modules provide ready-made functions

**Actual Result:** ✅ Correct!

**Rule Learned:** Use `import <module>` then `module.function()`

---

### EXPERIMENT 2: from-import
**Code:**
```python
from math import sqrt, pi
sqrt(25)  # use directly
```

**My Hypothesis:** Can use function without module prefix

**Actual Result:** ✅ Correct!

**Rule Learned:** `from X import Y` brings Y directly. `import X` needs `X.Y()`

---

### EXPERIMENT 3: import as (alias)
**Code:**
```python
import numpy as np
import pandas as pd
```

**My Hypothesis:** Shorter names for common AI libraries

**Actual Result:** ✅ Correct!

**Rule Learned:** AI convention: np, pd, plt, tf, torch

---

### EXPERIMENT 4: Custom module
**Code:**
```python
import my_math
my_math.add(3, 4)  # -> 7
```

**My Hypothesis:** Can import my own .py file

**Actual Result:** ✅ Correct!

**Rule Learned:** Any .py file in the same directory can be imported

---

### EXPERIMENT 5: __name__ == __main__
**Code:**
```python
if __name__ == '__main__':
    main()
```

**My Hypothesis:** Code inside only runs when file is executed directly

**Actual Result:** ✅ Correct!

**Rule Learned:** When imported, __name__ = filename. When run directly, __name__ = '__main__'

---

### EXPERIMENT 6: json module
**Code:**
```python
import json
json_str = json.dumps(person)
parsed = json.loads(json_str)
```

**My Hypothesis:** dumps converts dict->string, loads converts string->dict

**Actual Result:** ✅ Correct!

**Rule Learned:** JSON is how APIs exchange data - critical for AI backend work

---

## Day 5 Exercises
- [x] Exercise 1: Import my_math module ✅
- [x] Exercise 2: from-import sqrt, pow ✅
- [x] Exercise 3: Random password generator ✅
- [x] Exercise 4: Days until birthday ✅
- [x] Exercise 5: Word frequency counter ✅
- [x] Exercise 6: JSON serialization ✅
- [x] Exercise 7: File counter with os ✅
- [x] Exercise 8: statistics module ✅
- [x] Exercise 9: Module documentation ✅
- [x] Exercise 10: Mini calculator package ✅

## Interview Questions to Practice
1. What is the difference between import X and from X import Y?
2. What does if __name__ == '__main__' do?
3. What is a package vs a module?
4. How do you get help on a function in Python?
5. What is json.dumps and json.loads used for?

## Confidence Score: ___/5

## What Clicked Today:
- 

## What's Still Confusing:
- 

## Tomorrow's Preview:
Day 6: File I/O and Exceptions (open, read, write, try/except)

---

## Day 6: File I/O and Exceptions
**Date:** ___________

### EXPERIMENT 1: Write mode 'w' truncates
**Code:**
```python
with open("sample_data.txt", "w", encoding="utf-8") as f:
    f.write("hello")
```
**Rule Learned:** Mode 'w' OVERWRITES everything. Use 'a' to append.

---

### EXPERIMENT 2: Read methods
**Code:**
```python
f.read()        # whole file as string
f.readline()    # one line
f.readlines()   # list of lines
for line in f:  # iterate directly
```
**Rule Learned:** 4 ways to read. Iterate directly for large files (memory-safe).

---

### EXPERIMENT 3: try/except/else/finally
**Code:**
```python
try: result = a / b
except ZeroDivisionError: ...
else: ...      # only if NO error
finally: ...   # ALWAYS runs
```
**Rule Learned:** else runs only on success, finally always runs (for cleanup).

---

### EXPERIMENT 4: JSON file I/O
**Code:**
```python
json.dump(data, f)  # dict -> JSON file
json.load(f)        # JSON file -> dict
```
**Rule Learned:** This is exactly how APIs and AI services exchange data.

---

### EXPERIMENT 5: pathlib
**Code:**
```python
from pathlib import Path
p = Path("file.txt")
p.exists() / p.name / p.suffix / p.write_text() / p.read_text()
```
**Rule Learned:** Modern way to handle file paths, replaces os.path.

---

### EXPERIMENT 6: pickle binary
**Code:**
```python
pickle.dump(obj, f)  # Python object -> binary
pickle.load(f)       # binary -> Python object
```
**Rule Learned:** Used to save ML models. sklearn uses joblib instead.

---

## Day 6 Exercises
- [ ] Exercise 1: Write and read a file
- [ ] Exercise 2: Word count from file
- [ ] Exercise 3: Safe divide with try/except
- [ ] Exercise 4: Catch multiple errors
- [ ] Exercise 5: Custom exception
- [ ] Exercise 6: JSON config file
- [ ] Exercise 7: Log file with timestamps
- [ ] Exercise 8: File exists check (pathlib)
- [ ] Exercise 9: Copy file line by line
- [ ] Exercise 10: Student grade report

## Interview Questions to Practice
1. What is the difference between file modes r, w, a, r+?
2. Why use 'with' instead of open()/close()?
3. What is the order of try/except/else/finally execution?
4. How do you read a file safely if it might not exist?
5. How does json.dump differ from json.dumps?

## Confidence Score: ___/5

## What Clicked Today:
- 

## What's Still Confusing:
- 

## Tomorrow's Preview:
Day 7: OOP in Python (classes, __init__, inheritance, dunder methods)

---

## Day 7: OOP in Python
**Date:** ___________

### EXPERIMENT 1: Class vs Instance attributes
**Code:**
```python
class Student:
    university = "AI University"   # class attr (shared)
    def __init__(self, name, grade):
        self.name = name           # instance attr (unique)
```
**Rule Learned:** Changing `Student.university` affects ALL instances.

---

### EXPERIMENT 2: Inheritance + super()
**Code:**
```python
class Car(Vehicle):
    def __init__(self, ...):
        super().__init__(brand, wheels)   # call parent ctor
    def info(self):
        return super().info() + "..."     # extend parent method
```
**Rule Learned:** `super()` = call the parent version. Override to change behavior.

---

### EXPERIMENT 3: Polymorphism & duck typing
**Code:**
```python
for animal in [Dog(), Cat()]:
    print(animal.speak())   # same call, different output
```
**Rule Learned:** Works on any object with `.speak()`. "If it quacks, it's a duck".

---

### EXPERIMENT 4: Encapsulation with @property
**Code:**
```python
@property
def balance(self): return self._balance

@balance.setter
def balance(self, amount):
    if amount < 0: raise ValueError
    self._balance = amount
```
**Rule Learned:** Getter for read, setter for validation. `_name` = private by convention.

---

### EXPERIMENT 5: Dunder methods
**Code:**
```python
__str__  -> print() & f-string      # human readable
__repr__ -> debug, !r               # developer readable
__eq__   -> ==
__add__  -> +   __lt__ -> <   __len__ -> len()   __getitem__ -> obj[i]
```
**Rule Learned:** Overload operators by defining these.

---

### EXPERIMENT 6: classmethod vs staticmethod
**Code:**
```python
@classmethod
def from_string(cls, data): return cls(...)   # alternative constructor

@staticmethod
def is_valid_name(name): ...                   # no self/cls needed
```
**Rule Learned:** classmethod uses `cls` (can build instances), staticmethod is a pure utility.

---

### EXPERIMENT 7: @dataclass
**Code:**
```python
@dataclass
class Product:
    name: str
    price: float
    quantity: int = 0
```
**Rule Learned:** Free `__init__`, `__repr__`, `__eq__`. Standard in modern Python / Pydantic-like.

---

### EXPERIMENT 8: MRO (multiple inheritance)
**Code:**
```python
class D(B, C): pass
print(D.__mro__)  # D -> B -> C -> A -> object
```
**Rule Learned:** Method resolution = depth-first, left-to-right. "C3 linearization".

---

### EXPERIMENT 9: ABC (abstract base class)
**Code:**
```python
class Model(ABC):
    @abstractmethod
    def train(self, X, y): pass
```
**Rule Learned:** Defines a CONTRACT. Can't instantiate the abstract class itself.
Used everywhere in AI (sklearn, LangChain BaseTool).

---

## Day 7 Exercises
- [ ] Exercise 1: Bank account class
- [ ] Exercise 2: Rectangle area with property
- [ ] Exercise 3: Inheritance - shape hierarchy
- [ ] Exercise 4: super() - job hierarchy
- [ ] Exercise 5: Dunder methods - Temperature
- [ ] Exercise 6: Classmethod alternative constructor
- [ ] Exercise 7: Dataclass - Book
- [ ] Exercise 8: Polymorphism - animal sounds
- [ ] Exercise 9: __len__ / __getitem__ - SimpleStack
- [ ] Exercise 10: Mini RAG Document + Corpus (AI project!)

## Interview Questions to Practice
1. What is the difference between a class attribute and instance attribute?
2. Why use super() and what is MRO?
3. What is duck typing? Give an example.
4. Explain @property and why encapsulation matters.
5. What is the difference between __str__ and __repr__?
6. What is a dataclass and what does it auto-generate?
7. How does ABC help in real AI code?
8. Why does a class need to override __eq__ to compare with ==?

## Confidence Score: ___/5

## What Clicked Today:
- 

## What's Still Confusing:
- 

## Tomorrow's Preview:
Day 8: Decorators & Generators (with @wraps, custom decorators, yield vs return) **UNLOCKED** 🔓

---

## Progress Tracker: Python Module 01
- [x] 01 Python Basics (Day 1)
- [x] 02 Control Flow (Day 2)
- [x] 03 Strings & Formatting (Day 3)
- [x] 04 Collections (Day 3)
- [x] 05 Functions (Day 4)
- [x] 06 Modules & Packages (Day 5)
- [x] 07 File I/O & Exceptions (Day 6)
- [x] 08 OOP in Python (Day 7)
- [x] 09 Decorators & Generators (Day 8) ✅ FAST TRACK COMPLETE
- [x] 10 APIs & FastAPI (Day 9) ✅ FAST TRACK COMPLETE
- [x] 11 HTTP & REST (Day 10) ✅ FAST TRACK COMPLETE
- [x] 12 LLMs & OpenAI API (Day 11) ✅ FAST TRACK COMPLETE
- [x] 13 AI Agent Portfolio Project (Day 12) ✅ FAST TRACK COMPLETE

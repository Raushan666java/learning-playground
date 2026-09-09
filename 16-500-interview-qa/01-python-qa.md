# Python Interview Q&A (50 Questions)

---

## Basics (15 Questions)

### Q1: What is Python?
**Answer:** Python is a high-level, interpreted, general-purpose programming language. It's known for its simplicity and readability.

### Q2: What are Python's key features?
**Answer:**
- Easy to learn and read
- Interpreted (no compilation needed)
- Dynamically typed
- Object-oriented
- Extensive standard library
- Cross-platform

### Q3: Difference between list and tuple?
**Answer:**
- List: Mutable, can modify elements
- Tuple: Immutable, cannot modify after creation
- Tuple is faster and uses less memory

### Q4: What is a dictionary?
**Answer:** Key-value pair data structure. Fast lookup by key. Uses hash table internally.

### Q5: What is a set?
**Answer:** Unordered collection of unique elements. Fast membership testing. Used for mathematical operations.

### Q6: What is a lambda function?
**Answer:** Anonymous function with single expression. Used for short, throwaway functions.
```python
square = lambda x: x ** 2
```

### Q7: What is list comprehension?
**Answer:** Concise way to create lists.
```python
squares = [x**2 for x in range(10)]
```

### Q8: What is the difference between `==` and `is`?
**Answer:**
- `==`: Checks value equality
- `is`: Checks identity (same object in memory)

### Q9: What is `*args` and `**kwargs`?
**Answer:**
- `*args`: Variable positional arguments (tuple)
- `**kwargs`: Variable keyword arguments (dict)

### Q10: What is a decorator?
**Answer:** Function that modifies another function's behavior. Used for logging, authentication, caching.
```python
def my_decorator(func):
    def wrapper():
        print("Before")
        func()
        print("After")
    return wrapper
```

### Q11: What is a generator?
**Answer:** Function that yields values lazily. Memory efficient for large datasets.
```python
def my_generator():
    yield 1
    yield 2
    yield 3
```

### Q12: What is the difference between `yield` and `return`?
**Answer:**
- `return`: Ends function, returns value
- `yield`: Pauses function, returns value, resumes later

### Q13: What is a context manager?
**Answer:** Object that manages resources (files, connections). Uses `with` statement.
```python
with open('file.txt') as f:
    content = f.read()
```

### Q14: What is `__init__`?
**Answer:** Constructor method. Called when object is created. Initializes attributes.

### Q15: What is inheritance?
**Answer:** Mechanism to create new class from existing class. Promotes code reuse.

---

## Advanced (20 Questions)

### Q16: What is GIL?
**Answer:** Global Interpreter Lock. Prevents multiple threads from executing Python bytecodes simultaneously. Limits CPU-bound parallelism.

### Q17: How to overcome GIL?
**Answer:**
- Use multiprocessing (multiple processes)
- Use C extensions
- Use async/await for I/O-bound tasks
- Use other languages (Rust, Go) for CPU-bound tasks

### Q18: What is the difference between deep copy and shallow copy?
**Answer:**
- Shallow copy: Copies object references, not nested objects
- Deep copy: Copies everything recursively

### Q19: What is a metaclass?
**Answer:** Class of a class. Defines how classes behave. Default metaclass is `type`.

### Q20: What is `__slots__`?
**Answer:** Restricts attributes to save memory. Prevents dynamic attribute creation.

### Q21: What is the difference between `map`, `filter`, and `reduce`?
**Answer:**
- `map`: Apply function to all elements
- `filter`: Keep elements where function returns True
- `reduce`: Combine elements into single value

### Q22: What is a closure?
**Answer:** Function that remembers variables from enclosing scope, even after scope ends.

### Q23: What is memoization?
**Answer:** Caching function results. Used for recursive functions with overlapping subproblems.

### Q24: What is the difference between `@staticmethod` and `@classmethod`?
**Answer:**
- `@staticmethod`: No access to class or instance
- `@classmethod`: Access to class, not instance

### Q25: What is monkey patching?
**Answer:** Modifying classes or modules at runtime. Generally discouraged.

### Q26: What is the difference between `iterable`, `iterator`, and `generator`?
**Answer:**
- Iterable: Has `__iter__()` method
- Iterator: Has `__iter__()` and `__next__()` methods
- Generator: Iterator created with `yield` keyword

### Q27: What is the difference between `async` and `await`?
**Answer:**
- `async`: Defines coroutine function
- `await`: Pauses coroutine until result is ready

### Q28: What is the difference between `threading` and `multiprocessing`?
**Answer:**
- Threading: Shared memory, GIL limits parallelism
- Multiprocessing: Separate memory, true parallelism

### Q29: What is pickling?
**Answer:** Serializing Python objects to binary format. Used for saving models, data.

### Q30: What is the difference between `isinstance()` and `type()`?
**Answer:**
- `isinstance()`: Checks object type, respects inheritance
- `type()`: Checks exact type, ignores inheritance

---

## Data Science (15 Questions)

### Q31: What is NumPy?
**Answer:** Library for numerical computing. Provides fast array operations, linear algebra, random number generation.

### Q32: What is Pandas?
**Answer:** Library for data manipulation. Provides DataFrames for structured data operations.

### Q33: What is a DataFrame?
**Answer:** 2D labeled data structure with columns of different types. Similar to SQL table or Excel spreadsheet.

### Q34: How to handle missing data?
**Answer:**
- Drop: `df.dropna()`
- Fill: `df.fillna(value)`
- Interpolate: `df.interpolate()`

### Q35: What is the difference between `loc` and `iloc`?
**Answer:**
- `loc`: Label-based indexing
- `iloc`: Integer-based indexing

### Q36: What is a groupby operation?
**Answer:** Split-apply-combine. Groups data by column, applies function, combines results.

### Q37: What is a pivot table?
**Answer:** Summarizes data by grouping one or more columns. Similar to Excel pivot tables.

### Q38: What is the difference between `merge` and `join`?
**Answer:**
- `merge`: SQL-style joins on columns
- `join`: Index-based joins

### Q39: What is vectorization?
**Answer:** Applying operations to entire arrays without loops. Much faster than loops.

### Q40: What is broadcasting?
**Answer:** NumPy's ability to operate on arrays of different shapes.

---

## ML/AI (10 Questions)

### Q41: What is the difference between supervised and unsupervised learning?
**Answer:**
- Supervised: Labeled data, predict target
- Unsupervised: No labels, find patterns

### Q42: What is overfitting?
**Answer:** Model performs well on training data but poorly on test data. High variance.

### Q43: How to prevent overfitting?
**Answer:**
- Cross-validation
- Regularization (L1, L2)
- Dropout
- Early stopping
- More data

### Q44: What is the bias-variance tradeoff?
**Answer:**
- Bias: Error from wrong assumptions (underfitting)
- Variance: Error from sensitivity to training data (overfitting)
- Goal: Minimize total error

### Q45: What is cross-validation?
**Answer:** Split data into k folds, train on k-1, test on 1. Repeat k times. Average results.

### Q46: What is feature scaling?
**Answer:** Normalizing features to same scale. Types: MinMax, Standard, Robust.

### Q47: What is the difference between L1 and L2 regularization?
**Answer:**
- L1 (Lasso): Adds absolute value of weights. Promotes sparsity.
- L2 (Ridge): Adds squared weights. Prevents large weights.

### Q48: What is a confusion matrix?
**Answer:** Table showing TP, FP, TN, FN. Used to calculate accuracy, precision, recall, F1.

### Q49: What is precision vs recall?
**Answer:**
- Precision: Of predicted positives, how many are actually positive
- Recall: Of actual positives, how many are predicted positive

### Q50: What is the ROC-AUC score?
**Answer:** Area Under ROC Curve. Measures model's ability to distinguish between classes. 1.0 = perfect, 0.5 = random.

---

## Data Structures in Depth

### Q101: How is a Python list implemented internally?
**Answer:** A list is a dynamic array: a contiguous block of pointers with amortized O(1) append
(when space grows, it is reallocated and copied, giving amortized O(1)). Access by index is O(1),
insert/delete in the middle is O(n) because elements shift.

### Q102: How is a dict implemented and what is the lookup cost?
**Answer:** A dict is a hash table. Lookup, insert, and delete are O(1) average and O(n) worst
case (collisions). Python dicts preserve insertion order (since 3.7). Keys must be hashable
(immutable). The `hash()` value and the equality check determine the bucket.

### Q103: What makes an object hashable?
**Answer:** It implements `__hash__` and `__eq__`. Immutable built-ins (int, str, tuple, frozenset)
are hashable; lists and dicts are not. Defining `__eq__` without `__hash__` makes a class
unhashable, because mutable objects that are equal must have equal hashes.

### Q104: What is the difference between `del`, `remove()`, and `pop()` on a list?
```python
nums = [1, 2, 3, 4]
nums.pop()      # removes last, returns it → 4
nums.remove(2)  # removes first occurrence of value 2, no return
del nums[0]     # removes by index, no return
```
`pop` needs an index (default -1), `remove` needs a value, `del` works on indices or slices.

### Q105: How do you make a copy of a list safely?
```python
a = [1, 2, 3]
b = a[:]          # shallow copy (new list)
c = a.copy()      # same
import copy
d = copy.deepcopy(a)  # deep copy for nested lists
```
`a = b` only copies the reference, so mutating `b` changes `a`.

---

## OOP, Functions & Concurrency — More Q&As

### Q106: What is polymorphism and where is it used in Python?
**Answer:** Polymorphism lets objects of different classes be used through a common interface. In
Python it is duck typing: if an object has the method, it can be used, without inheritance.
```python
class Dog:
    def speak(self): return "Woof"
class Cat:
    def speak(self): return "Meow"
def make_speak(animal):
    print(animal.speak())
make_speak(Dog()); make_speak(Cat())
```

### Q107: What is the difference between composition and inheritance?
**Answer:** Inheritance expresses an "is-a" relationship; composition expresses "has-a". Prefer
composition to avoid brittle, deep hierarchies.
```python
class Engine:
    def start(self): ...

class Car:
    def __init__(self):
        self.engine = Engine()   # composition
    def start(self):
        self.engine.start()
```

### Q108: How does `@property` work and why use it?
**Answer:** `@property` turns a method into an attribute-like accessor, so you can compute values
and add validation without exposing mutable fields.
```python
class Temperature:
    def __init__(self, celsius):
        self._celsius = celsius
    @property
    def fahrenheit(self):
        return self._celsius * 9 / 5 + 32
```

### Q109: What is the difference between `threading` and `asyncio`?
**Answer:** `threading` uses OS threads with preemptive scheduling, limited by the GIL for CPU
work. `asyncio` uses a single thread with cooperative multitasking via an event loop and `await`;
best for high-concurrency I/O-bound tasks (network, file) without thread overhead.

### Q110: What is a coroutine and how does it differ from a generator?
**Answer:** A generator yields values iteratively. A coroutine can receive values into itself via
`.send()` and `await` other coroutines. Async functions return coroutine objects that drive
cooperative concurrency on an event loop.

---

## Common Libraries — More Q&As

### Q111: What can you do with NumPy that a plain list cannot?
**Answer:** NumPy arrays support element-wise vectorized math, are stored as compact contiguous C
arrays (less memory, faster), and offer linear algebra, broadcasting, and fancy indexing. Loops
over Python lists are far slower because of per-element Python overhead.
```python
import numpy as np
a = np.array([1, 2, 3])
print(a * 2)          # [2 4 6] vectorized
print(a.mean())       # 2.0
mat = np.array([[1,2],[3,4]])
print(mat @ mat)      # matrix multiply
```

### Q112: What does `df.groupby("col").agg(...)` do?
**Answer:** It groups rows by `col`, applies an aggregation such as `sum`, `mean`, `count`, or a
dict of per-column functions, and returns a summary DataFrame — the split-apply-combine pattern.
```python
import pandas as pd
df = pd.DataFrame({"dept": ["IT","IT","HR"], "salary": [10, 20, 15]})
print(df.groupby("dept")["salary"].mean())
# IT 15.0, HR 15.0
```

### Q113: When would you use `Decimal` instead of `float`?
**Answer:** For money or other base-10-exact calculations, because floats are binary and cannot
represent many decimals exactly (e.g. `0.1 + 0.2 != 0.3`). `Decimal` controls rounding and
precision explicitly.

### Q114: What is `@lru_cache` and when is it useful?
**Answer:** `@functools.lru_cache` memoizes function results based on arguments. It speeds up
recursive functions with overlapping subproblems, such as Fibonacci or DP. It stores results with
a bounded size (maxsize) and thrashes out old entries.
```python
from functools import lru_cache
@lru_cache(maxsize=None)
def fib(n):
    return n if n < 2 else fib(n-1) + fib(n-2)
```

---

## Typing, Modules & Packaging

### Q51: What are type hints and why use them?
**Answer:** Type hints annotate the expected types of arguments and returns. They improve
readability and let type checkers (mypy, pyright) and IDEs catch bugs without affecting runtime
(they are ignored at runtime).
```python
from typing import Optional

def greet(name: str, age: Optional[int] = None) -> str:
    suffix = f" ({age})" if age is not None else ""
    return f"Hello {name}{suffix}"
```

### Q52: What is the difference between `__init__.py` and `__main__.py`?
**Answer:** `__init__.py` marks a directory as a package and runs when the package is imported
(often empty or package init code). `__main__.py` is the entry point that runs when a package is
executed with `python -m packagename`, so packages can be run as scripts.

### Q53: What is a virtual environment and why use one?
**Answer:** A venv is an isolated directory with its own Python interpreter and installed packages.
It prevents dependency conflicts between projects. Create with `python -m venv .venv` and activate
with `source .venv/bin/activate` (or `Scripts\activate` on Windows).

### Q54: What is `if __name__ == "__main__":`?
**Answer:** It lets a module run code only when executed directly, not when imported. This keeps
imported modules from executing test/driver code and is the idiomatic way to make scripts
import-safe.
```python
def main():
    print("Running directly")

if __name__ == "__main__":
    main()
```

### Q55: What is Pydantic and how is it used?
**Answer:** Pydantic provides runtime data validation using type hints. It parses and validates
data (e.g. JSON) into typed objects and is widely used in FastAPI and config management.
```python
from pydantic import BaseModel, ValidationError

class User(BaseModel):
    id: int
    email: str
    active: bool = True

u = User(id=1, email="a@b.com")          # valid
try:
    User(id="oops", email="x")            # type mismatch → ValidationError
except ValidationError as e:
    print(e)
```

---

## Common Python Interview Mistakes

- **Confusing `==` with `is`**: `==` compares values, `is` compares object identity. For small
  integers and interned strings `is` may appear to "work", but it fails for large/new objects.
- **Using a mutable default argument** — the classic trap:
  ```python
  def add(item, lst=[]):    # BAD: shared across calls
      lst.append(item)
      return lst
  # Always use None sentinel:
  def add(item, lst=None):
      if lst is None:
          lst = []
      lst.append(item)
      return lst
  ```
- **Ignoring the GIL** and expecting multiple threads to speed up CPU-bound work — they won't;
  use processes.
- **`except:` bare handler** that swallows every exception including KeyboardInterrupt.
- **Not closing resources** — use a context manager (`with`) file/connection.
- **Mutating a list while iterating over it**, causing skipped elements.
- **Assuming `range` returns a list** in Python 3 — it returns a lazy range object.
- **Using `*` on floats for money** → floating point errors; use `Decimal`.

---

## 5-MCQ Quiz

1. Which is immutable? (a) list (b) dict (c) tuple (d) set — **c**
2. What does `is` compare? (a) value (b) identity (c) length (d) type — **b**
3. Which keyword creates a generator? (a) `return` (b) `yield` (c) `await` (d) `lambda` — **b**
4. What limits CPU parallelism in threads? (a) PEP (b) GIL (c) GC (d) VM — **b**
5. `zip(*matrix)` does what? (a) sorts (b) transposes (c) flattens (d) pads — **b**

---

## Skills Self-Check

Rate yourself 1-5 on each; a "3+" is expected before an interview.

```
Skill                              Rating (1-5)
──────────────────────────────────────────────
Basics & data structures
Functions, decorators, closures
Generators & lazy evaluation
OOP: inheritance, polymorphism
Concurrency: GIL, threading vs multiprocessing
Memory: deep/shallow copy, __slots__
Modules, packaging, virtualenv
Typing: hints, mypy, Pydantic
NumPy / Pandas fundamentals
Debugging: pdb, tracebacks
```

## Summary

```
Category              Questions
──────────────────────────────────
Basics                15 questions
Advanced              20 questions
Data Science          15 questions
ML/AI                 10 questions
Data Structures       5 questions
OOP/Functions/Async   5 questions
Common Libraries      4 questions
Typing/Packaging      5 questions
Total                 79 questions
```

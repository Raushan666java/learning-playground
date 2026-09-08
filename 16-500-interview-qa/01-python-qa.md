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

## Summary

```
Category        Questions
──────────────────────────────
Basics          15 questions
Advanced        20 questions
Data Science    15 questions
ML/AI           10 questions
Total           60 questions
```

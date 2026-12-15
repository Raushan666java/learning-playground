# NumPy Arrays

---

## Learning Objectives
- Understand what NumPy is
- Master array creation and operations
- Learn indexing and slicing
- Practice with real examples

---

## 1. What is NumPy?

NumPy is a Python library for numerical computing. It provides fast, efficient array operations.

```python
import numpy as np
```

---

## 2. Array Creation

### From Python Lists
```python
import numpy as np

# 1D array
arr = np.array([1, 2, 3, 4, 5])
print(arr)        # [1 2 3 4 5]
print(type(arr))  # <class 'numpy.ndarray'>

# 2D array
arr_2d = np.array([[1, 2, 3], [4, 5, 6]])
print(arr_2d)
# [[1 2 3]
#  [4 5 6]]
```

### Common Array Functions
```python
# Array of zeros
zeros = np.zeros(5)
print(zeros)  # [0. 0. 0. 0. 0.]

# Array of ones
ones = np.ones(5)
print(ones)  # [1. 1. 1. 1. 1.]

# Array with range
range_arr = np.arange(0, 10, 2)
print(range_arr)  # [0 2 4 6 8]

# Evenly spaced
linspace = np.linspace(0, 1, 5)
print(linspace)  # [0.   0.25 0.5  0.75 1.  ]

# Random array
random_arr = np.random.rand(5)
print(random_arr)  # [0.548 0.715 0.602 0.544 0.423]
```

---

## 3. Array Properties

```python
arr = np.array([[1, 2, 3], [4, 5, 6]])

print(arr.shape)      # (2, 3) - rows, columns
print(arr.size)       # 6 - total elements
print(arr.ndim)       # 2 - number of dimensions
print(arr.dtype)      # int64 - data type
print(arr.itemsize)   # 8 - bytes per element
print(arr.nbytes)     # 48 - total bytes
```

---

## 4. Indexing and Slicing

### 1D Arrays
```python
arr = np.array([10, 20, 30, 40, 50])

# Indexing
print(arr[0])     # 10
print(arr[-1])    # 50

# Slicing
print(arr[1:4])   # [20 30 40]
print(arr[:3])    # [10 20 30]
print(arr[::2])   # [10 30 50]
```

### 2D Arrays
```python
arr_2d = np.array([[1, 2, 3], [4, 5, 6], [7, 8, 9]])

# Indexing
print(arr_2d[0, 0])    # 1
print(arr_2d[1, 2])    # 6
print(arr_2d[-1, -1])  # 9

# Slicing
print(arr_2d[0, :])    # [1 2 3] - first row
print(arr_2d[:, 0])    # [1 4 7] - first column
print(arr_2d[0:2, 1:3])  # [[2 3] [5 6]]
```

---

## 5. Array Operations

### Element-wise Operations
```python
a = np.array([1, 2, 3, 4])
b = np.array([5, 6, 7, 8])

# Addition
print(a + b)     # [6 8 10 12]

# Subtraction
print(a - b)     # [-4 -4 -4 -4]

# Multiplication
print(a * b)     # [5 12 21 32]

# Division
print(a / b)     # [0.2 0.333 0.428 0.5]

# Power
print(a ** 2)    # [1 4 9 16]
```

### Mathematical Functions
```python
arr = np.array([1, 2, 3, 4, 5])

print(np.sqrt(arr))    # [1.    1.414 1.732 2.    2.236]
print(np.exp(arr))     # [2.718 7.389 20.08 54.6  148.4]
print(np.log(arr))     # [0.    0.693 1.099 1.386 1.609]
print(np.sin(arr))     # [0.841 0.909 0.141 -0.756 -0.958]
print(np.cos(arr))     # [0.540 -0.416 -0.990 -0.653 0.283]
```

### Aggregation Functions
```python
arr = np.array([1, 2, 3, 4, 5])

print(np.sum(arr))      # 15
print(np.mean(arr))     # 3.0
print(np.std(arr))      # 1.414
print(np.var(arr))      # 2.0
print(np.min(arr))      # 1
print(np.max(arr))      # 5
print(np.argmin(arr))   # 0 (index of min)
print(np.argmax(arr))   # 4 (index of max)
```

---

## 6. Broadcasting

```python
# Broadcasting allows operations on arrays of different shapes
arr = np.array([[1, 2, 3], [4, 5, 6]])
row = np.array([10, 20, 30])

# Add row to each row of arr
result = arr + row
print(result)
# [[11 22 33]
#  [14 25 36]]
```

---

## 7. Reshaping Arrays

```python
arr = np.arange(12)
print(arr)  # [0 1 2 3 4 5 6 7 8 9 10 11]

# Reshape to 3x4
reshaped = arr.reshape(3, 4)
print(reshaped)
# [[ 0  1  2  3]
#  [ 4  5  6  7]
#  [ 8  9 10 11]]

# Reshape to 4x3
reshaped2 = arr.reshape(4, 3)
print(reshaped2)

# Flatten
flattened = reshaped.flatten()
print(flattened)  # [0 1 2 3 4 5 6 7 8 9 10 11]
```

---

## 8. Real-World Examples

### Example 1: Data Analysis
```python
import numpy as np

# Sales data
sales = np.array([1000, 1500, 2000, 1200, 1800, 2200, 1900])

print(f"Total sales: ${np.sum(sales):,}")
print(f"Average sales: ${np.mean(sales):,.2f}")
print(f"Max sales: ${np.max(sales):,}")
print(f"Min sales: ${np.min(sales):,}")
print(f"Std deviation: ${np.std(sales):,.2f}")
```

### Example 2: Image Processing
```python
import numpy as np

# Create a simple image (5x5 grayscale)
image = np.random.randint(0, 256, (5, 5))
print("Original image:")
print(image)

# Normalize (0-1)
normalized = image / 255.0

# Resize (simple example)
resized = image.reshape(25)
```

### Example 3: Linear Algebra
```python
import numpy as np

# Matrix multiplication
A = np.array([[1, 2], [3, 4]])
B = np.array([[5, 6], [7, 8]])

# Matrix multiplication
C = np.dot(A, B)
print(C)
# [[19 22]
#  [43 50]]

# Transpose
print(A.T)
# [[1 3]
#  [2 4]]

# Determinant
print(np.linalg.det(A))  # -2.0

# Inverse
print(np.linalg.inv(A))
# [[-2.   1. ]
#  [ 1.5 -0.5]]
```

---

## 9. Exercises

### Exercise 1: Array Operations
```python
# Create array of first 20 squares
# Calculate mean, std, min, max

# Write your code here
```

### Exercise 2: Matrix Operations
```python
# Create two 3x3 matrices
# Perform addition, subtraction, multiplication

# Write your code here
```

### Exercise 3: Data Analysis
```python
# Analyze student scores
scores = np.array([85, 92, 78, 95, 88, 76, 91, 83])

# Calculate statistics
# Find students above average

# Write your code here
```

---

## 10. Interview Questions

### Q1: What is NumPy?
**Answer:**
Python library for numerical computing with fast array operations.

### Q2: Why use NumPy over Python lists?
**Answer:**
- Faster operations (vectorization)
- Memory efficient
- Built-in mathematical functions
- Broadcasting support

### Q3: What is broadcasting?
**Answer:**
Operations on arrays of different shapes.

```python
arr = np.array([[1, 2], [3, 4]])
row = np.array([10, 20])
result = arr + row  # Broadcasting
```

### Q4: What is the difference between reshape and flatten?
**Answer:**
- `reshape`: Change array shape
- `flatten`: Convert to 1D array

### Q5: What is vectorization?
**Answer:**
Applying operations to entire arrays without loops.

```python
# Slow (loop)
result = []
for x in arr:
    result.append(x * 2)

# Fast (vectorization)
result = arr * 2
```

### Q6: What is the difference between `view` and `copy` (and `flatten` vs `ravel`)?
**Answer:**
A view shares memory with the original (fast, but changes affect original); a copy is independent. `flatten()` returns a copy; `ravel()` returns a view when possible. Use `.copy()` when you need safety.

### Q7: What is a universal function (ufunc)?
**Answer:**
A vectorized, element-wise function like `np.add`, `np.exp`, `np.sqrt`. They operate on the whole array in compiled C, bypassing Python's slow loop overhead.

### Q8: How does NumPy achieve speed over pure Python lists?
**Answer:**
Homogeneous contiguous memory (fixed dtype) + C-implemented operations + cache-friendly access. Python lists store object pointers and iterate via the interpreter.

### Q9: What is the difference between `np.dot`, `@`, and `*` for arrays?
**Answer:**
`*` is element-wise (Hadamard). `np.dot` / `@` is matrix multiplication (sum of products across the contracted axis).

### Q10: How do you handle NaN values in computation?
**Answer:**
Use `np.nanmean`, `np.nansum`, etc., or filter them with `arr[np.isnan(arr) == False]` / boolean masking.

### Q11: What are boolean masks and where are they useful?
**Answer:**
A mask is a boolean array of the same shape that filters/selects elements.

```python
arr = np.array([1, 2, 3, 4, 5])
print(arr[arr > 3])   # [4 5]
```

---

## 10. Common Mistakes to Avoid

```python
# ❌ Mistake 1: Mutating a view thinking it's a copy (or vice versa)
b = a.view()
b[0] = 99   # also changes a! Use .copy() if you need independence

# ❌ Mistake 2: Using Python loops instead of vectorized ops (slow)
for i in range(n): arr[i] = arr[i] * 2   # ❌
arr = arr * 2                            # ✅ vectorized

# ❌ Mistake 3: Confusing `*` (element-wise) with `@`/`dot` (matmul)
# For neural nets / linear algebra you need @, not *

# ❌ Mistake 4: Modifying an array that is a view of training data
# Cache-friendly but dangerous — use .copy() at data split boundaries

# ❌ Mistake 5: Ignoring dtype — int arrays truncate division
# np.array([1,2]) / ... — ensure float dtype for probabilities

# ❌ Mistake 6: Forgetting shapes mismatch before broadcasting
```

---

## 11. More Exercises (with solutions)

### Exercise 4: Normalize a feature column
```python
data = np.array([10, 20, 30, 40, 50])
mean = data.mean()
std = data.std()
normalized = (data - mean) / std
print(normalized)  # z-score normalized
```

### Exercise 5: Compute one-hot encoding without loops
```python
labels = np.array([0, 1, 2, 1, 2, 0])
n_classes = 3
one_hot = np.eye(n_classes)[labels]
print(one_hot)  # (6, 3) matrix
```

### Exercise 6: Matrix-vector product (manual)
```python
W = np.array([[1, 2], [3, 4]])
x = np.array([1, 1])
y = W @ x
print(y)  # [3 7]
```

### Exercise 7: Find indices where condition is True
```python
arr = np.array([5, 12, 8, 15, 3])
print(np.where(arr > 8))  # (array([1, 3]),) indices
```

### Exercise 8: Compute softmax
```python
def softmax(z):
    e = np.exp(z - np.max(z))  # numerical stability
    return e / np.sum(e)
print(softmax(np.array([1.0, 2.0, 3.0])))
```

---

## 12. Summary

| Function | Description | Example |
|----------|-------------|---------|
| array() | Create array | np.array([1,2,3]) |
| zeros() | Array of zeros | np.zeros(5) |
| ones() | Array of ones | np.ones(5) |
| arange() | Range of values | np.arange(0,10,2) |
| linspace() | Evenly spaced | np.linspace(0,1,5) |
| reshape() | Change shape | arr.reshape(3,4) |
| flatten() | 1D array | arr.flatten() |
| sum() | Sum elements | np.sum(arr) |
| mean() | Average | np.mean(arr) |
| std() | Standard deviation | np.std(arr) |
| where() | Conditional indices | np.where(cond) |
| eye() | Identity matrix | np.eye(3) |

## Practical Takeaways
- Use vectorized ops (`arr * 2`, `np.exp`) instead of Python loops for speed.
- Know view vs copy; use `.copy()` at data boundaries.
- Use `@`/`np.dot` for matrix multiplication, `*` only for element-wise.
- Use boolean masks and `np.where` for filtering/selection.
- Prefer NumPy arrays as the base tensor type for all ML.

## Chapter Quiz (5 MCQ)

1. What does `np.arange(0, 10, 2)` produce?
   a) `[0 1 2 ... 9]`  b) `[0 2 4 6 8]`  c) `[2 4 6 8]`  d) `[0 2 4 6 8 10]`
   **Answer: b**

2. `a * b` for two NumPy arrays performs:
   a) matrix multiplication  b) element-wise multiplication  c) dot product  d) cross product
   **Answer: b**

3. Which returns a copy (not a view)?
   a) `ravel()`  b) `flatten()`  c) both  d) neither
   **Answer: b**

4. `arr[arr > 10]` is an example of:
   a) broadcasting  b) boolean masking  c) reshaping  d) vectorization only (no filtering)
   **Answer: b**

5. `@` operator in NumPy performs:
   a) element-wise multiply  b) matrix multiplication  c) addition  d) transpose
   **Answer: b**

## Next: Pandas
We'll cover DataFrames, data cleaning, and analysis.

# Day 8: NumPy Foundations

## What is NumPy?

NumPy = Numerical Python

**Why use NumPy?**
- Python lists are slow for math
- NumPy is 10-100x faster
- Used by all AI/ML libraries
- Required for Pandas, Matplotlib, Scikit-learn

**Install NumPy:**
```bash
pip install numpy
```

---

## 1. Creating Arrays

```python
import numpy as np

# From Python list
arr = np.array([1, 2, 3, 4, 5])
print(arr)        # [1 2 3 4 5]
print(type(arr))  # <class 'numpy.ndarray'>

# 2D array (matrix)
matrix = np.array([[1, 2, 3], [4, 5, 6]])
print(matrix)
# [[1 2 3]
#  [4 5 6]]
```

### Special Arrays
```python
# Zeros
zeros = np.zeros(5)        # [0. 0. 0. 0. 0.]
zeros_2d = np.zeros((3, 3))  # 3x3 matrix of zeros

# Ones
ones = np.ones(5)          # [1. 1. 1. 1. 1.]

# Empty (uninitialized)
empty = np.empty(5)

# Full (same value)
full = np.full(5, 10)      # [10 10 10 10 10]

# Range
range_arr = np.arange(0, 10, 2)  # [0 2 4 6 8]

# Linspace (evenly spaced)
linspace = np.linspace(0, 1, 5)  # [0.   0.25 0.5  0.75 1.  ]

# Random
random_arr = np.random.rand(5)   # 5 random numbers 0-1
random_int = np.random.randint(0, 10, 5)  # 5 random integers 0-10
```

---

## 2. Array Properties

```python
arr = np.array([[1, 2, 3], [4, 5, 6]])

print(arr.shape)    # (2, 3) - 2 rows, 3 columns
print(arr.size)     # 6 - total elements
print(arr.ndim)     # 2 - number of dimensions
print(arr.dtype)    # int64 - data type
```

---

## 3. Indexing & Slicing

```python
arr = np.array([10, 20, 30, 40, 50])

# Indexing
print(arr[0])       # 10
print(arr[-1])      # 50

# Slicing
print(arr[1:4])     # [20 30 40]
print(arr[:3])      # [10 20 30]
print(arr[2:])      # [30 40 50]
```

### 2D Indexing
```python
matrix = np.array([[1, 2, 3], [4, 5, 6], [7, 8, 9]])

print(matrix[0, 0])    # 1 (row 0, col 0)
print(matrix[1, 2])    # 6 (row 1, col 2)
print(matrix[0])       # [1 2 3] (first row)
print(matrix[:, 0])    # [1 4 7] (first column)
print(matrix[0:2, 1:3])  # [[2 3] [5 6]]
```

---

## 4. Array Operations (Vectorized)

**No loops needed!**

```python
arr1 = np.array([1, 2, 3, 4, 5])
arr2 = np.array([10, 20, 30, 40, 50])

# Element-wise operations
print(arr1 + arr2)    # [11 22 33 44 55]
print(arr1 - arr2)    # [-9 -18 -27 -36 -45]
print(arr1 * arr2)    # [10 40 90 160 250]
print(arr1 / arr2)    # [0.1 0.1 0.1 0.1 0.1]

# Scalar operations
print(arr1 * 2)       # [2 4 6 8 10]
print(arr1 + 10)      # [11 12 13 14 15]
print(arr1 ** 2)      # [1 4 9 16 25]
```

### Mathematical Functions
```python
arr = np.array([1, 2, 3, 4, 5])

print(np.sum(arr))      # 15
print(np.mean(arr))     # 3.0
print(np.std(arr))      # 1.4142...
print(np.min(arr))      # 1
print(np.max(arr))      # 5
print(np.sqrt(arr))     # [1. 1.414 1.732 2. 2.236]
print(np.log(arr))      # [0. 0.693 1.099 1.386 1.609]
```

---

## 5. Reshaping Arrays

```python
arr = np.arange(12)
print(arr)  # [ 0  1  2  3  4  5  6  7  8  9 10 11]

# Reshape to 3x4
reshaped = arr.reshape(3, 4)
print(reshaped)
# [[ 0  1  2  3]
#  [ 4  5  6  7]
#  [ 8  9 10 11]]

# Reshape to 4x3
reshaped2 = arr.reshape(4, 3)
print(reshaped2)
# [[ 0  1  2]
#  [ 3  4  5]
#  [ 6  7  8]
#  [ 9 10 11]]

# Flatten (2D to 1D)
matrix = np.array([[1, 2, 3], [4, 5, 6]])
print(matrix.flatten())  # [1 2 3 4 5 6]

# Transpose (swap rows and columns)
print(matrix.T)
# [[1 4]
#  [2 5]
#  [3 6]]
```

---

## 6. Boolean Indexing

Filter arrays with conditions.

```python
arr = np.array([10, 20, 30, 40, 50, 60])

# Create boolean mask
mask = arr > 30
print(mask)  # [False False False  True  True  True]

# Apply mask
print(arr[mask])  # [40 50 60]

# Or directly
print(arr[arr > 30])  # [40 50 60]

# Multiple conditions
print(arr[(arr > 20) & (arr < 50)])  # [30 40]

# With functions
print(arr[arr > np.mean(arr)])  # [40 50 60]
```

---

## 7. Useful Functions

### Array Manipulation
```python
arr = np.array([1, 2, 3, 4, 5])

# Concatenate
arr2 = np.array([6, 7, 8])
combined = np.concatenate([arr, arr2])
print(combined)  # [1 2 3 4 5 6 7 8]

# Stack
a = np.array([1, 2, 3])
b = np.array([4, 5, 6])
print(np.stack([a, b]))  # [[1 2 3] [4 5 6]]

# Split
arr = np.array([1, 2, 3, 4, 5, 6])
print(np.split(arr, 3))  # [array([1, 2]), array([3, 4]), array([5, 6])]

# Where (conditional)
arr = np.array([10, 20, 30, 40, 50])
result = np.where(arr > 30, 1, 0)
print(result)  # [0 0 0 1 1]
```

### Sorting
```python
arr = np.array([30, 10, 50, 20, 40])

print(np.sort(arr))  # [10 20 30 40 50]
print(arr)           # [30 10 50 20 40] (unchanged)

# Sort in place
arr.sort()
print(arr)  # [10 20 30 40 50]

# Argsort (indices of sorted array)
arr = np.array([30, 10, 50, 20, 40])
print(np.argsort(arr))  # [1 3 0 4 2]
```

---

## 8. Practice Problems

### Problem 1: Create Arrays
```python
# Create array from 0 to 20
arr = np.arange(0, 21)
print(arr)

# Create 5x5 matrix of ones
ones = np.ones((5, 5))
print(ones)

# Create array of 10 random integers between 1 and 100
random_arr = np.random.randint(1, 101, 10)
print(random_arr)
```

### Problem 2: Array Operations
```python
arr = np.array([1, 2, 3, 4, 5, 6, 7, 8, 9, 10])

# Sum of all elements
print(np.sum(arr))  # 55

# Mean
print(np.mean(arr))  # 5.5

# Standard deviation
print(np.std(arr))  # 2.872...

# Square each element
print(arr ** 2)  # [1 4 9 16 25 36 49 64 81 100]
```

### Problem 3: Filtering
```python
arr = np.array([15, 22, 8, 42, 17, 33, 29, 11])

# Get numbers greater than 20
print(arr[arr > 20])  # [22 42 33 29]

# Get even numbers
print(arr[arr % 2 == 0])  # [22 8 42]

# Get numbers between 15 and 35
print(arr[(arr > 15) & (arr < 35)])  # [22 17 33 29]
```

### Problem 4: Reshaping
```python
# Reshape 1-12 into 3x4
arr = np.arange(1, 13)
matrix = arr.reshape(3, 4)
print(matrix)

# Transpose
print(matrix.T)

# Flatten
print(matrix.flatten())
```

### Problem 5: Matrix Operations
```python
A = np.array([[1, 2], [3, 4]])
B = np.array([[5, 6], [7, 8]])

# Matrix multiplication
print(A @ B)  # [[19 22] [43 50]]

# Or use dot
print(np.dot(A, B))  # [[19 22] [43 50]]

# Element-wise multiplication
print(A * B)  # [[5 12] [21 32]]

# Sum of all elements
print(np.sum(A))  # 10
```

### Problem 6: Statistics
```python
scores = np.array([85, 92, 78, 95, 88, 76, 91, 84])

# Mean score
print(np.mean(scores))  # 86.125

# Median score
print(np.median(scores))  # 86.5

# Standard deviation
print(np.std(scores))  # 6.787...

# Min and Max
print(np.min(scores))  # 76
print(np.max(scores))  # 95

# Percentage above 80
above_80 = np.sum(scores > 80) / len(scores) * 100
print(f"{above_80}% scored above 80")  # 75.0%
```

### Problem 7: Linear Algebra
```python
# Solve system of equations
# 2x + 3y = 8
# 3x + 4y = 11

A = np.array([[2, 3], [3, 4]])
b = np.array([8, 11])

x = np.linalg.solve(A, b)
print(f"x = {x[0]}, y = {x[1]}")  # x = 1.0, y = 2.0

# Verify
print(A @ x)  # [ 8. 11.]
```

### Problem 8: Real-World Example
```python
# Sales data analysis
sales = np.array([1200, 1500, 1800, 900, 2100, 1600, 1400])

# Daily average
print(f"Average daily sales: ${np.mean(sales):.2f}")

# Best day
best_day = np.argmax(sales) + 1
print(f"Best day: Day {best_day} with ${sales[best_day-1]}")

# Worst day
worst_day = np.argmin(sales) + 1
print(f"Worst day: Day {worst_day} with ${sales[worst_day-1]}")

# Total sales
print(f"Total sales: ${np.sum(sales)}")

# Days above average
above_avg = np.sum(sales > np.mean(sales))
print(f"Days above average: {above_avg}")
```

---

## Summary

| Concept | Syntax | Example |
|---------|--------|---------|
| Create array | `np.array()` | `np.array([1,2,3])` |
| Zeros | `np.zeros()` | `np.zeros(5)` |
| Ones | `np.ones()` | `np.ones((3,3))` |
| Range | `np.arange()` | `np.arange(0,10,2)` |
| Random | `np.random.rand()` | `np.random.rand(5)` |
| Index | `arr[0]` | First element |
| Slice | `arr[1:4]` | Elements 1-3 |
| Add | `arr1 + arr2` | Element-wise add |
| Sum | `np.sum()` | Sum of array |
| Mean | `np.mean()` | Average |
| Reshape | `arr.reshape()` | Change shape |
| Filter | `arr[arr > 5]` | Boolean index |

---

## What You Learned Today

1. ✅ NumPy is faster than Python lists
2. ✅ Create arrays with np.array(), zeros(), ones(), arange()
3. ✅ Index and slice arrays
4. ✅ Do math without loops
5. ✅ Reshape arrays
6. ✅ Filter with boolean indexing
7. ✅ Linear algebra with np.linalg

---

## Tomorrow (Day 9)

**NumPy Advanced**
- Broadcasting deep dive
- Advanced array manipulation
- Linear algebra for ML
- Practice problems

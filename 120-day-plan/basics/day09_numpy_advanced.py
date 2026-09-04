# Day 9: NumPy Advanced

## What You'll Learn Today
1. Broadcasting deep dive
2. Advanced array manipulation
3. Linear algebra for ML
4. Array statistics
5. Practice problems

---

## 1. Broadcasting Deep Dive

Broadcasting lets you operate on arrays of different shapes.

### Rules:
```
1. Arrays with different ndim: 
   smaller array is padded with ones on left

2. Size 1 dimensions stretch to match

3. Incompatible shapes: error
```

### Examples:
```python
import numpy as np

# Scalar + Array
arr = np.array([1, 2, 3, 4, 5])
result = arr + 10
print(result)  # [11 12 13 14 15]

# 1D + 2D
matrix = np.array([[1, 2, 3], [4, 5, 6], [7, 8, 9]])
vector = np.array([10, 20, 30])

result = matrix + vector
print(result)
# [[11 22 33]
#  [14 25 36]
#  [17 28 39]]

# Row + Column
row = np.array([1, 2, 3])        # shape (3,)
col = np.array([[10], [20], [30]])  # shape (3,1)

result = row + col
print(result)
# [[11 12 13]
#  [21 22 23]
#  [31 32 33]]
```

---

## 2. Advanced Array Manipulation

### Stacking
```python
a = np.array([1, 2, 3])
b = np.array([4, 5, 6])

# Vertical stack (along rows)
print(np.vstack([a, b]))
# [[1 2 3]
#  [4 5 6]]

# Horizontal stack (along columns)
print(np.hstack([a, b]))
# [1 2 3 4 5 6]

# Column stack
print(np.column_stack([a, b]))
# [[1 4]
#  [2 5]
#  [3 6]]
```

### Splitting
```python
arr = np.array([1, 2, 3, 4, 5, 6, 7, 8, 9])

# Split into 3 equal parts
parts = np.split(arr, 3)
print(parts)
# [array([1, 2, 3]), array([4, 5, 6]), array([7, 8, 9])]

# Split at specific indices
parts = np.split(arr, [3, 6])
print(parts)
# [array([1, 2, 3]), array([4, 5, 6]), array([7, 8, 9])]

# Vertical split (2D)
matrix = np.array([[1, 2, 3], [4, 5, 6], [7, 8, 9]])
parts = np.vsplit(matrix, 3)
print(parts)
# [array([[1, 2, 3]]), array([[4, 5, 6]]), array([[7, 8, 9]])]
```

### Tiling and Repeating
```python
arr = np.array([1, 2, 3])

# Tile (repeat entire array)
print(np.tile(arr, 3))
# [1 2 3 1 2 3 1 2 3]

# Repeat (repeat each element)
print(np.repeat(arr, 3))
# [1 1 1 2 2 2 3 3 3]

# 2D tiling
matrix = np.array([[1, 2], [3, 4]])
print(np.tile(matrix, (2, 3)))
# [[1 2 1 2 1 2]
#  [3 4 3 4 3 4]
#  [1 2 1 2 1 2]
#  [3 4 3 4 3 4]]
```

---

## 3. Linear Algebra for ML

### Dot Product
```python
a = np.array([1, 2, 3])
b = np.array([4, 5, 6])

# Dot product
print(np.dot(a, b))  # 1*4 + 2*5 + 3*6 = 32

# Or use @ operator
print(a @ b)  # 32
```

### Matrix Multiplication
```python
A = np.array([[1, 2], [3, 4]])
B = np.array([[5, 6], [7, 8]])

# Matrix multiply
print(A @ B)
# [[19 22]
#  [43 50]]

# Element-wise multiply
print(A * B)
# [[ 5 12]
#  [21 32]]
```

### Matrix Operations
```python
A = np.array([[1, 2], [3, 4]])

# Determinant
print(np.linalg.det(A))  # -2.0

# Inverse
print(np.linalg.inv(A))
# [[-2.   1. ]
#  [ 1.5 -0.5]]

# Transpose
print(A.T)
# [[1 3]
#  [2 4]]

# Eigenvalues and eigenvectors
eigenvalues, eigenvectors = np.linalg.eig(A)
print("Eigenvalues:", eigenvalues)
print("Eigenvectors:", eigenvectors)
```

### Solving Linear Equations
```python
# 2x + 3y = 8
# 3x + 4y = 11

A = np.array([[2, 3], [3, 4]])
b = np.array([8, 11])

# Solve
x = np.linalg.solve(A, b)
print(f"x = {x[0]}, y = {x[1]}")
# x = 1.0, y = 2.0

# Verify
print(A @ x)  # [ 8. 11.]
```

### Least Squares
```python
# y = mx + b (linear regression)
x = np.array([1, 2, 3, 4, 5])
y = np.array([2, 4, 5, 4, 5])

# Add bias column
X = np.vstack([x, np.ones(len(x))]).T

# Solve least squares
m, b = np.linalg.lstsq(X, y, rcond=None)[0]
print(f"Slope: {m}, Intercept: {b}")
# Slope: 0.6, Intercept: 2.2
```

---

## 4. Array Statistics

### Basic Statistics
```python
arr = np.array([10, 20, 30, 40, 50])

print(np.sum(arr))      # 150
print(np.mean(arr))     # 30.0
print(np.median(arr))   # 30.0
print(np.std(arr))      # 14.142...
print(np.var(arr))      # 200.0
print(np.min(arr))      # 10
print(np.max(arr))      # 50
print(np.argmin(arr))   # 0 (index of min)
print(np.argmax(arr))   # 4 (index of max)
```

### Axis Operations (2D)
```python
matrix = np.array([[1, 2, 3], [4, 5, 6], [7, 8, 9]])

# Sum along axis 0 (columns)
print(np.sum(matrix, axis=0))  # [12 15 18]

# Sum along axis 1 (rows)
print(np.sum(matrix, axis=1))  # [ 6 15 24]

# Mean along axis 0
print(np.mean(matrix, axis=0))  # [4. 5. 6.]

# Mean along axis 1
print(np.mean(matrix, axis=1))  # [2. 5. 8.]
```

### Percentiles
```python
arr = np.array([10, 20, 30, 40, 50, 60, 70, 80, 90, 100])

print(np.percentile(arr, 50))   # 55.0 (median)
print(np.percentile(arr, 25))   # 32.5 (Q1)
print(np.percentile(arr, 75))   # 77.5 (Q3)
print(np.percentile(arr, 90))   # 91.0
```

### Correlation
```python
x = np.array([1, 2, 3, 4, 5])
y = np.array([2, 4, 5, 4, 5])

# Correlation coefficient
corr = np.corrcoef(x, y)[0, 1]
print(f"Correlation: {corr}")  # 0.774...
```

---

## 5. Practice Problems

### Problem 1: Broadcasting
```python
# Normalize array to 0-1 range
arr = np.array([10, 20, 30, 40, 50])
normalized = (arr - arr.min()) / (arr.max() - arr.min())
print(normalized)  # [0.   0.25 0.5  0.75 1.  ]
```

### Problem 2: Matrix Operations
```python
# Calculate weights for linear regression
X = np.array([[1, 1], [1, 2], [1, 3], [1, 4], [1, 5]])
y = np.array([2, 4, 5, 4, 5])

# w = (X^T X)^-1 X^T y
w = np.linalg.inv(X.T @ X) @ X.T @ y
print(f"Weights: {w}")
# Weights: [2.2 0.6]
```

### Problem 3: Cosine Similarity
```python
def cosine_similarity(a, b):
    return np.dot(a, b) / (np.linalg.norm(a) * np.linalg.norm(b))

a = np.array([1, 2, 3])
b = np.array([4, 5, 6])

print(f"Similarity: {cosine_similarity(a, b):.4f}")
# Similarity: 0.9746
```

### Problem 4: Batch Processing
```python
# Process multiple vectors at once
vectors = np.array([[1, 2, 3], [4, 5, 6], [7, 8, 9]])

# Normalize each vector
norms = np.linalg.norm(vectors, axis=1, keepdims=True)
normalized = vectors / norms
print(normalized)
```

### Problem 5: Distance Calculation
```python
# Euclidean distance between points
points = np.array([[0, 0], [1, 1], [2, 2], [3, 3]])

# Distance from origin
distances = np.linalg.norm(points, axis=1)
print(distances)  # [0.    1.414 2.828 4.243]

# Distance between all pairs
from scipy.spatial.distance import cdist
dist_matrix = cdist(points, points)
print(dist_matrix)
```

### Problem 6: Image as Array
```python
# Create simple image
image = np.zeros((10, 10))
image[2:8, 2:8] = 1  # White square
print(image)

# Flip image
print(np.flipud(image))  # Vertical flip
print(np.fliplr(image))  # Horizontal flip
```

### Problem 7: Random Data Analysis
```python
# Generate random test scores
np.random.seed(42)
scores = np.random.randint(50, 100, 100)

print(f"Mean: {np.mean(scores):.2f}")
print(f"Median: {np.median(scores)}")
print(f"Std Dev: {np.std(scores):.2f}")
print(f"Min: {np.min(scores)}")
print(f"Max: {np.max(scores)}")
print(f"Above 80: {np.sum(scores > 80)} students")
print(f"Below 60: {np.sum(scores < 60)} students")
```

### Problem 8: ML Preprocessing
```python
# Standardize features (z-score normalization)
X = np.array([[1, 2], [3, 4], [5, 6], [7, 8], [9, 10]])

mean = np.mean(X, axis=0)
std = np.std(X, axis=0)
X_standardized = (X - mean) / std

print("Original:")
print(X)
print("\nStandardized:")
print(X_standardized)
print("\nMean:", np.mean(X_standardized, axis=0))
print("Std:", np.std(X_standardized, axis=0))
```

---

## Summary

| Concept | Syntax | Example |
|---------|--------|---------|
| Broadcasting | Automatic | `arr + 10` |
| Vstack | `np.vstack()` | Vertical stack |
| Hstack | `np.hstack()` | Horizontal stack |
| Dot product | `np.dot()` or `@` | `a @ b` |
| Matrix multiply | `@` or `np.dot()` | `A @ B` |
| Determinant | `np.linalg.det()` | `det(A)` |
| Inverse | `np.linalg.inv()` | `inv(A)` |
| Solve | `np.linalg.solve()` | `solve(A, b)` |
| Mean | `np.mean()` | Average |
| Std | `np.std()` | Standard deviation |

---

## What You Learned Today

1. ✅ Broadcasting lets you operate on different shapes
2. ✅ Stack arrays vertically and horizontally
3. ✅ Matrix multiply with @ operator
4. ✅ Linear algebra: det, inv, solve
5. ✅ Statistics: mean, median, std, percentiles
6. ✅ Correlation with corrcoef
7. ✅ Real-world examples: normalization, distances

---

## Tomorrow (Day 10)

**Pandas Basics**
- Series and DataFrames
- Reading data files
- Indexing and selection
- Basic operations

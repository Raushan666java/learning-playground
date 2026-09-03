"""
120-Day Plan: Day 8 - NumPy Foundations
========================================

NumPy = Numerical Python
Why: Fast array operations, math, ML foundation
Every AI/ML library (Pandas, Scikit-learn, PyTorch) uses NumPy under the hood

You MUST master this before ML.
"""

import numpy as np
import time

print("=" * 70)
print("DAY 8: NumPy Foundations")
print("=" * 70)

# ─────────────────────────────────────────────────────────────
# PART 1: WHY NumPy?
# ─────────────────────────────────────────────────────────────
print("\n--- PART 1: Why NumPy? ---")

# Python list vs NumPy array
python_list = list(range(1000000))
numpy_array = np.arange(1000000)

# Speed comparison
start = time.time()
python_result = [x * 2 for x in python_list]
python_time = time.time() - start

start = time.time()
numpy_result = numpy_array * 2
numpy_time = time.time() - start

print(f"Python list: {python_time:.4f} seconds")
print(f"NumPy array: {numpy_time:.4f} seconds")
print(f"NumPy is {python_time/numpy_time:.1f}x faster!")

# ─────────────────────────────────────────────────────────────
# PART 2: Creating Arrays
# ─────────────────────────────────────────────────────────────
print("\n--- PART 2: Creating Arrays ---")

# From list
arr1 = np.array([1, 2, 3, 4, 5])
print(f"From list: {arr1}")
print(f"Type: {type(arr1)}")
print(f"Shape: {arr1.shape}")
print(f"Dtype: {arr1.dtype}")

# Zeros, ones, full
arr_zeros = np.zeros((3, 4))  # 3 rows, 4 columns
arr_ones = np.ones((2, 3))
arr_full = np.full((2, 2), 7)

print(f"\nZeros (3x4):\n{arr_zeros}")
print(f"\nOnes (2x3):\n{arr_ones}")
print(f"\nFull of 7s:\n{arr_full}")

# Range
arr_range = np.arange(0, 10, 2)  # start, stop, step
arr_linspace = np.linspace(0, 1, 5)  # 5 evenly spaced points

print(f"\narange(0, 10, 2): {arr_range}")
print(f"linspace(0, 1, 5): {arr_linspace}")

# Random
arr_random = np.random.rand(3, 3)  # uniform [0, 1)
arr_normal = np.random.randn(3, 3)  # standard normal
arr_randint = np.random.randint(0, 10, (3, 3))  # random integers

print(f"\nRandom (3x3):\n{arr_random}")
print(f"Random integers:\n{arr_randint}")

# ─────────────────────────────────────────────────────────────
# PART 3: Array Operations (Vectorized)
# ─────────────────────────────────────────────────────────────
print("\n--- PART 3: Array Operations ---")

a = np.array([1, 2, 3, 4, 5])
b = np.array([10, 20, 30, 40, 50])

# Element-wise operations
print(f"a + b = {a + b}")
print(f"a * b = {a * b}")
print(f"a ** 2 = {a ** 2}")
print(f"a / 2 = {a / 2}")

# No loops needed!
# This is called VECTORIZATION - key concept for ML

# Aggregations
print(f"\nSum: {a.sum()}")
print(f"Mean: {a.mean()}")
print(f"Std: {a.std()}")
print(f"Min: {a.min()}, Max: {a.max()}")
print(f"Argmin: {a.argmin()}, Argmax: {a.argmax()}")

# ─────────────────────────────────────────────────────────────
# PART 4: Indexing & Slicing
# ─────────────────────────────────────────────────────────────
print("\n--- PART 4: Indexing & Slicing ---")

arr = np.array([10, 20, 30, 40, 50, 60])

# 1D indexing (same as Python)
print(f"arr[0] = {arr[0]}")
print(f"arr[-1] = {arr[-1]}")
print(f"arr[1:4] = {arr[1:4]}")
print(f"arr[::2] = {arr[::2]}")  # every 2nd element

# 2D indexing
matrix = np.array([[1, 2, 3],
                   [4, 5, 6],
                   [7, 8, 9]])

print(f"\nmatrix:\n{matrix}")
print(f"matrix[0, 0] = {matrix[0, 0]}")  # row 0, col 0
print(f"matrix[1, 2] = {matrix[1, 2]}")  # row 1, col 2
print(f"matrix[0, :] = {matrix[0, :]}")  # entire row 0
print(f"matrix[:, 0] = {matrix[:, 0]}")  # entire col 0
print(f"matrix[0:2, 1:3] =\n{matrix[0:2, 1:3]}")  # submatrix

# Boolean indexing (IMPORTANT for ML!)
arr = np.array([10, 20, 30, 40, 50])
mask = arr > 25
print(f"\narr > 25: {mask}")
print(f"arr[arr > 25] = {arr[mask]}")  # only elements > 25

# ─────────────────────────────────────────────────────────────
# PART 5: Reshaping
# ─────────────────────────────────────────────────────────────
print("\n--- PART 5: Reshaping ---")

arr = np.arange(12)
print(f"Original: {arr}, shape: {arr.shape}")

# Reshape
reshaped = arr.reshape(3, 4)
print(f"Reshaped to 3x4:\n{reshaped}")

reshaped2 = arr.reshape(4, 3)
print(f"Reshaped to 4x3:\n{reshaped2}")

# Flatten
flattened = reshaped.flatten()
print(f"Flattened: {flattened}")

# Transpose
print(f"Transpose:\n{reshaped.T}")

# ─────────────────────────────────────────────────────────────
# PART 6: Broadcasting
# ─────────────────────────────────────────────────────────────
print("\n--- PART 6: Broadcasting ---")

# Broadcasting = operations between arrays of different shapes
matrix = np.array([[1, 2, 3],
                   [4, 5, 6],
                   [7, 8, 9]])

vector = np.array([10, 20, 30])

# Add vector to each row
result = matrix + vector  # vector is "broadcast" to each row
print(f"Matrix:\n{matrix}")
print(f"Vector: {vector}")
print(f"Matrix + Vector:\n{result}")

# This is HUGE for ML - adding bias to every sample

# ─────────────────────────────────────────────────────────────
# PART 7: Linear Algebra (ML Core)
# ─────────────────────────────────────────────────────────────
print("\n--- PART 7: Linear Algebra ---")

A = np.array([[1, 2],
              [3, 4]])

B = np.array([[5, 6],
              [7, 8]])

# Matrix multiplication
print(f"A @ B (matmul):\n{A @ B}")
# or: np.matmul(A, B) or np.dot(A, B)

# Dot product
a = np.array([1, 2, 3])
b = np.array([4, 5, 6])
print(f"\nDot product: {np.dot(a, b)}")  # 1*4 + 2*5 + 3*6 = 32

# Other operations
print(f"Determinant: {np.linalg.det(A)}")
print(f"Inverse:\n{np.linalg.inv(A)}")

# ─────────────────────────────────────────────────────────────
# PART 8: Practice Problems
# ─────────────────────────────────────────────────────────────
print("\n" + "=" * 70)
print("PART 8: Practice Problems")
print("=" * 70)

# Problem 1: Create array
print("\n--- Problem 1: Create array of 0-99 squared ---")
arr = np.arange(100) ** 2
print(f"First 10: {arr[:10]}")
print(f"Last 10: {arr[-10:]}")

# Problem 2: Statistics
print("\n--- Problem 2: Random array statistics ---")
random_arr = np.random.randn(1000)
print(f"Mean: {random_arr.mean():.4f}")
print(f"Std: {random_arr.std():.4f}")
print(f"Min: {random_arr.min():.4f}")
print(f"Max: {random_arr.max():.4f}")

# Problem 3: Boolean indexing
print("\n--- Problem 3: Filter positive numbers ---")
arr = np.array([-5, 3, -2, 8, -1, 7, 0, -3])
positive = arr[arr > 0]
print(f"Original: {arr}")
print(f"Positive only: {positive}")

# Problem 4: Matrix operations
print("\n--- Problem 4: Matrix math ---")
X = np.random.randint(1, 10, (3, 3))
w = np.random.randint(1, 5, (3, 1))
result = X @ w  # Matrix multiplication
print(f"X (3x3):\n{X}")
print(f"w (3x1):\n{w}")
print(f"X @ w:\n{result}")

print("\n" + "=" * 70)
print("DAY 8 COMPLETE!")
print("=" * 70)

# ─────────────────────────────────────────────────────────────
# QUICK REFERENCE
# ─────────────────────────────────────────────────────────────
print("""
QUICK REFERENCE - NumPy:

Create:
  np.array([1,2,3])        from list
  np.zeros((3,4))          3x4 zeros
  np.ones((2,3))           2x3 ones
  np.arange(0, 10, 2)      range with step
  np.linspace(0, 1, 5)     evenly spaced
  np.random.rand(3,3)      random uniform
  np.random.randn(3,3)     random normal

Operations:
  arr + 2                  add to all
  arr * 2                  multiply all
  arr.sum()                sum all
  arr.mean()               average
  arr.std()                standard deviation
  arr.reshape(3,4)         change shape
  arr.T                    transpose

Indexing:
  arr[0]                   first element
  arr[1:4]                 slice
  arr[arr > 25]            boolean mask
  matrix[0, :]             first row
  matrix[:, 0]             first column

Linear Algebra:
  A @ B                    matrix multiply
  np.dot(a, b)             dot product
  np.linalg.det(A)         determinant
  np.linalg.inv(A)         inverse
""")

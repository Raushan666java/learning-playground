"""
languages/python/numpy-pandas.py — NumPy & Pandas Starter
Run:  python languages/python/numpy-pandas.py

Covers the two libraries every AI/ML job demands: NumPy (arrays, math)
and Pandas (DataFrames, CSV, aggregation). Run it, then rewrite sections
from memory — that's the learning.

If NumPy/Pandas aren't installed, run:  pip install numpy pandas
"""

import warnings
warnings.filterwarnings("ignore")

# ------------------------------------------------------------------
# SECTION 1: NumPy
# ------------------------------------------------------------------

try:
    import numpy as np
except ImportError:
    print("NumPy not installed. Run:  pip install numpy")
    raise SystemExit(1)

print("=== 1. NumPy Basics ===")

arr = np.array([1, 2, 3, 4, 5])
print(f"1-D array : {arr}")
print(f"type      : {type(arr)}")
print(f"shape     : {arr.shape}")
print(f"dtype     : {arr.dtype}")

matrix = np.array([[1, 2, 3],
                    [4, 5, 6]])
print(f"2-D array : shape {matrix.shape}")
print(f"zero(3,4): zeros shape {np.zeros((3, 4)).shape}")
print(f"eye(3)    : identity\n{np.eye(3)}")

# --- Indexing & slicing ---
print("\n=== 2. Indexing & Slicing ===")
a = np.arange(10)          # [0,1,2,3,4,5,6,7,8,9]
print(f"arange(10) -> {a}")
print(f"[2:5]      -> {a[2:5]}")
print(f"[::2]      -> {a[::2]}")
print(f"[-1]       -> {a[-1]}")

m = np.array([[10, 20, 30],
               [40, 50, 60]])
print(f"m[0, 2]        -> {m[0, 2]}      (row 0, col 2)")
print(f"m[:, 1]        -> {m[:, 1]}      (all rows, col 1)")
print(f"m[m > 35]      -> {m[m > 35]}   (boolean masking)")

# --- Vectorised operations (the point of NumPy over loops) ---
print("\n=== 3. Vectorised Ops (no for-loops!) ===")
x = np.array([1, 2, 3, 4])
y = np.array([10, 20, 30, 40])
print(f"x + y   -> {x + y}")
print(f"x * 2   -> {x * 2}")
print(f"x ** 2  -> {x ** 2}")
print(f"sum     -> {x.sum()}   mean -> {x.mean()}   std -> {x.std():.2f}")

# --- Broadcasting ---
print("\n=== 4. Broadcasting ===")
print(f"x + 10        -> {x + 10}")       # scalar broadcast to array
print(f"x[:,None]+y   -> shape math works automatically")

# --- Linalg essentials (used in ML: normal equation, PCA) ---
print("\n=== 5. Linear Algebra (ML roots) ===")
A = np.array([[1, 2],
              [3, 4]])
b = np.array([5, 6])
# Normal equation solution for Ax=b
try:
    x = np.linalg.solve(A, b)
    print(f"solve(A,b)      -> {x}")
except np.linalg.LinAlgError:
    print("singular matrix, skip")
print(f"det(A)          -> {np.linalg.det(A):.1f}")
print(f"eigvals(A)      -> {np.linalg.eigvals(A)}")

# --- Random (train/test split concept) ---
print("\n=== 6. Random ===")
rng = np.random.default_rng(42)
print(f"rand(3)         -> {rng.random(3).round(3)}")
print(f"randint(0,10,5) -> {rng.integers(0, 10, size=5)}")
indices = rng.permutation(10)
print(f"permutation(10) -> {indices[:5]}  (first 5 of shuffled 0-9)")

# ------------------------------------------------------------------
# SECTION 2: Pandas
# ------------------------------------------------------------------

try:
    import pandas as pd
except ImportError:
    print("\nPandas not installed. Run:  pip install pandas")
    raise SystemExit(1)

print("\n=== 7. Pandas Series & DataFrame ===")

s = pd.Series([10, 20, 30], index=["a", "b", "c"])
print(f"Series:\n{s}\n")

data = {
    "name":   ["Rahul", "Amit", "Sara", "Neha", "Kiran"],
    "age":    [26, 32, 28, 25, 35],
    "city":   ["Patna", "Delhi", "Patna", "Bangalore", "Delhi"],
    "salary": [1200000, 2500000, 1800000, 3000000, 2200000],
}
df = pd.DataFrame(data)
print(df)

print(f"\nshape     : {df.shape}")
print(f"columns   : {list(df.columns)}")
print(f"dtypes:\n{df.dtypes}")

# --- Selection ---
print("\n=== 8. Selection ===")
print(f"df['name']         -> {list(df['name'])}")
print(f"df[df.age > 27]    :\n{df[df.age > 27]}")
print(f"df[df.city=='Delhi']:\n{df[df.city == 'Delhi']}")
print(f"df[['name','salary']].head(3):\n{df[['name', 'salary']].head(3)}")

# --- GroupBy (core interview skill) ---
print("\n=== 9. GroupBy ===")
city_stats = df.groupby("city").agg(
    count=("name", "count"),
    avg_age=("age", "mean"),
    total_salary=("salary", "sum"),
).reset_index()
print(city_stats)

# --- Useful methods ---
print("\n=== 10. Useful Methods ===")
print(f"describe:\n{df.describe().round(0)}")
print(f"sort_values('salary', ascending=False):\n"
      f"{df.sort_values('salary', ascending=False)}")
print(f"isnull().sum():\n{df.isnull().sum()}")   # no nulls here
print(f"unique cities: {df['city'].unique()}")
print(f"value_counts:  \n{df['city'].value_counts()}")

# --- Assigning new columns (feature engineering pattern) ---
print("\n=== 11. New Columns (feature engineering) ===")
df["salary_lpa"] = df["salary"] / 100000
print(df[["name", "salary", "salary_lpa"]])

# --- Apply (map-like) ---
print("\n=== 12. Apply ===")
df["senior"] = df["age"].apply(lambda a: "Yes" if a >= 30 else "No")
print(df[["name", "age", "senior"]])

# --- Quick CSV round-trip ---
import tempfile, os
tmp = os.path.join(tempfile.gettempdir(), "sample_employees.csv")
df.to_csv(tmp, index=False)
df_reload = pd.read_csv(tmp)
print(f"\nCSV round-trip: wrote and re-read {tmp}")
print(f"original shape {df.shape} == reloaded {df_reload.shape} -> {df.shape == df_reload.shape}")

print("\nNumPy + Pandas basics done. Next: languages/python/async.py")
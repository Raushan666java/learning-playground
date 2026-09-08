# Pandas DataFrames

---

## Learning Objectives
- Understand what Pandas is
- Master DataFrame creation and operations
- Learn data cleaning and analysis
- Practice with real examples

---

## 1. What is Pandas?

Pandas is a Python library for data manipulation and analysis. It provides DataFrames for working with structured data.

```python
import pandas as pd
```

---

## 2. DataFrame Creation

### From Dictionary
```python
import pandas as pd

# Create DataFrame from dictionary
data = {
    'Name': ['Raushan', 'John', 'Sarah', 'Mike'],
    'Age': [25, 30, 35, 28],
    'City': ['Delhi', 'Mumbai', 'Bangalore', 'Chennai'],
    'Salary': [50000, 60000, 70000, 55000]
}

df = pd.DataFrame(data)
print(df)
#       Name  Age       City  Salary
# 0  Raushan   25      Delhi   50000
# 1     John   30     Mumbai   60000
# 2    Sarah   35  Bangalore   70000
# 3     Mike   28    Chennai   55000
```

### From CSV File
```python
# Read CSV
df = pd.read_csv('data.csv')

# Write CSV
df.to_csv('output.csv', index=False)
```

---

## 3. DataFrame Properties

```python
df = pd.DataFrame({
    'Name': ['Raushan', 'John', 'Sarah'],
    'Age': [25, 30, 35],
    'Salary': [50000, 60000, 70000]
})

print(df.shape)        # (3, 3) - rows, columns
print(df.columns)      # Index(['Name', 'Age', 'Salary'])
print(df.index)        # RangeIndex(start=0, stop=3, step=1)
print(df.dtypes)       # Data types
print(df.info())       # Summary
print(df.describe())   # Statistics
```

---

## 4. Selection

### Select Columns
```python
# Single column
names = df['Name']
print(names)

# Multiple columns
subset = df[['Name', 'Age']]
print(subset)
```

### Select Rows
```python
# By index
first_row = df.iloc[0]
print(first_row)

# By condition
young = df[df['Age'] < 30]
print(young)

# Multiple conditions
filtered = df[(df['Age'] > 25) & (df['Salary'] > 55000)]
print(filtered)
```

### Selection Methods
```python
# loc - label-based
row = df.loc[0]  # First row
subset = df.loc[0:2, 'Name':'Age']  # Rows 0-2, columns Name to Age

# iloc - integer-based
row = df.iloc[0]  # First row
subset = df.iloc[0:2, 0:2]  # First 2 rows, first 2 columns
```

---

## 5. Data Cleaning

### Missing Values
```python
# Check missing values
print(df.isnull().sum())

# Drop missing values
df_clean = df.dropna()

# Fill missing values
df['Age'] = df['Age'].fillna(df['Age'].mean())
df['Name'] = df['Name'].fillna('Unknown')
```

### Duplicates
```python
# Check duplicates
print(df.duplicated().sum())

# Remove duplicates
df_unique = df.drop_duplicates()

# Keep first/last occurrence
df_deduped = df.drop_duplicates(keep='first')
```

### Data Types
```python
# Convert data types
df['Age'] = df['Age'].astype(int)
df['Salary'] = df['Salary'].astype(float)

# Convert to datetime
df['Date'] = pd.to_datetime(df['Date'])
```

---

## 6. Data Manipulation

### Add/Remove Columns
```python
# Add column
df['Bonus'] = df['Salary'] * 0.1

# Add column with condition
df['Senior'] = df['Age'] > 30

# Remove column
df_dropped = df.drop('Bonus', axis=1)

# Rename columns
df_renamed = df.rename(columns={'Name': 'Employee Name'})
```

### Apply Functions
```python
# Apply function to column
df['Salary_K'] = df['Salary'].apply(lambda x: x / 1000)

# Apply function to row
df['Summary'] = df.apply(lambda row: f"{row['Name']} ({row['Age']})", axis=1)
```

### Sorting
```python
# Sort by column
df_sorted = df.sort_values('Age', ascending=False)

# Sort by multiple columns
df_sorted = df.sort_values(['Age', 'Salary'], ascending=[True, False])
```

---

## 7. Grouping

### Basic GroupBy
```python
# Group by single column
grouped = df.groupby('City')
print(grouped.mean())

# Group by multiple columns
grouped = df.groupby(['City', 'Senior'])
print(grouped.mean())
```

### Aggregation Functions
```python
# Multiple aggregations
agg_result = df.groupby('City').agg({
    'Age': ['mean', 'min', 'max'],
    'Salary': ['sum', 'mean', 'count']
})
print(agg_result)

# Custom aggregation
def salary_range(x):
    return x.max() - x.min()

range_result = df.groupby('City')['Salary'].agg(salary_range)
print(range_result)
```

---

## 8. Merging

```python
# Create two DataFrames
df1 = pd.DataFrame({
    'ID': [1, 2, 3],
    'Name': ['Raushan', 'John', 'Sarah']
})

df2 = pd.DataFrame({
    'ID': [2, 3, 4],
    'Salary': [60000, 70000, 55000]
})

# Inner merge
merged = pd.merge(df1, df2, on='ID', how='inner')
print(merged)

# Left merge
merged_left = pd.merge(df1, df2, on='ID', how='left')
print(merged_left)

# Outer merge
merged_outer = pd.merge(df1, df2, on='ID', how='outer')
print(merged_outer)
```

---

## 9. Real-World Examples

### Example 1: Data Analysis
```python
import pandas as pd

# Load data
df = pd.read_csv('sales_data.csv')

# Basic analysis
print("Total Sales:", df['Amount'].sum())
print("Average Order:", df['Amount'].mean())
print("Top Products:")
print(df.groupby('Product')['Amount'].sum().sort_values(ascending=False).head(5))

# Time analysis
df['Date'] = pd.to_datetime(df['Date'])
df['Month'] = df['Date'].dt.month
monthly_sales = df.groupby('Month')['Amount'].sum()
```

### Example 2: Data Cleaning Pipeline
```python
def clean_data(df):
    # Remove duplicates
    df = df.drop_duplicates()
    
    # Fill missing values
    df['Age'] = df['Age'].fillna(df['Age'].median())
    df['City'] = df['City'].fillna('Unknown')
    
    # Remove outliers
    Q1 = df['Salary'].quantile(0.25)
    Q3 = df['Salary'].quantile(0.75)
    IQR = Q3 - Q1
    df = df[(df['Salary'] >= Q1 - 1.5 * IQR) & 
            (df['Salary'] <= Q3 + 1.5 * IQR)]
    
    return df
```

---

## 10. Exercises

### Exercise 1: Data Exploration
```python
# Load a dataset and explore it
# Find shape, columns, data types
# Calculate statistics

# Write your code here
```

### Exercise 2: Data Cleaning
```python
# Clean a dataset with missing values
# Handle duplicates
# Convert data types

# Write your code here
```

### Exercise 3: Data Analysis
```python
# Analyze sales data
# Group by product
# Calculate total sales by month

# Write your code here
```

---

## 11. Interview Questions

### Q1: What is the difference between loc and iloc?
**Answer:**
- `loc`: Label-based indexing
- `iloc`: Integer-based indexing

```python
df.loc[0]        # First row (by label)
df.iloc[0]       # First row (by position)
```

### Q2: How to handle missing values?
**Answer:**
- `dropna()`: Remove rows with missing values
- `fillna()`: Fill with specific value
- `interpolate()`: Fill using interpolation

### Q3: What is the difference between merge and join?
**Answer:**
- `merge`: SQL-style join on columns
- `join`: Join on index

### Q4: How to optimize Pandas performance?
**Answer:**
- Use appropriate data types
- Avoid loops, use vectorization
- Use `eval()` for complex expressions
- Process in chunks for large files

### Q5: What is the difference between apply and map?
**Answer:**
- `apply`: Apply function to row/column
- `map`: Apply function to each element

### Q6: What are the copy/view warnings in Pandas?
**Answer:**
Modern Pandas uses "copy-on-write" semantics; chained assignments (`df[df.x>1]['y'] = ...`) can raise `SettingWithCopyWarning` and not work as expected. Use `.loc[]` for assignment, or make an explicit `.copy()`.

### Q7: What is the difference between `groupby().agg()` and `groupby().sum()`?
**Answer:**
`.agg()` lets you apply multiple/arbitrary functions (including a dict per column); `.sum()` is a shortcut for one aggregation on all columns.

### Q8: How do you handle categorical data with Pandas?
**Answer:**
Convert to `category` dtype for memory/performance, and use `.cat.codes` / `pd.get_dummies()` / `pd.Categorical` for encoding into numeric form for ML.

### Q9: What is `pivot_table` and how does it differ from `groupby`?
**Answer:**
`pivot_table` reshapes data with index, columns, values, and a fill/agg — a cross-tab. `groupby` returns a grouped object for aggregation on a single index.

### Q10: How do you deal with very large Datasets that don't fit in memory?
**Answer:**
Read in chunks (`chunksize`), use `dask`/`vaex`, use appropriate dtypes (category, smaller ints), select columns before load, or use a database.

### Q11: Difference between `Series` and `DataFrame`?
**Answer:**
A `Series` is a 1D labeled array (single column). A `DataFrame` is a 2D labeled table of multiple Series sharing an index.

### Q12: What is `SettingWithCopyWarning` and how do you fix it?
**Answer:**
It warns you may be mutating a copy instead of the original. Fix: use `.loc[row_idx, col] = value` to operate on the original DataFrame in place.

---

## 11. Common Mistakes to Avoid

```python
# ❌ Mistake 1: Chained assignment causing data loss
df[df['Age']>25]['City'] = 'X'   # ❌ unreliable — use df.loc[df['Age']>25, 'City']='X'

# ❌ Mistake 2: Overwriting the same df repeatedly instead of method chaining
# Prefer: cleaned = (df.dropna().drop_duplicates().reset_index(drop=True))

# ❌ Mistake 3: Not resetting index after filter/sort
young = df[df['Age']<30].reset_index(drop=True)

# ❌ Mistake 4: Forgetting inplace=False default; assignments create new objects

# ❌ Mistake 5: Using non-vectorized apply in hot loops (slow)
# Prefer native vectorized column ops over row-wise apply when possible

# ❌ Mistake 6: Mutable default values / mutating shared data across functions
```

---

## 12. More Exercises (with solutions)

### Exercise 4: Add an encoded column
```python
df['City_code'] = df['City'].astype('category').cat.codes
```

### Exercise 5: Compute a rolling mean (time series)
```python
df['Amount_smooth'] = df['Amount'].rolling(window=3).mean()
```

### Exercise 6: One-hot encode a column
```python
encoded = pd.get_dummies(df['City'], prefix='City')
df = pd.concat([df, encoded], axis=1)
```

### Exercise 7: Fill missing with forward fill
```python
df['Price'] = df['Price'].ffill()   # or .bfill()
```

### Exercise 8: Rank customers by sales
```python
df['Rank'] = df.groupby('Region')['Sales'].rank(ascending=False)
```

---

## 13. Summary

| Method | Description |
|--------|-------------|
| read_csv() | Read CSV file |
| head() | First 5 rows |
| tail() | Last 5 rows |
| info() | DataFrame info |
| describe() | Statistics |
| isnull() | Check missing values |
| dropna() | Remove missing values |
| fillna() | Fill missing values |
| groupby() | Group data |
| merge() | Merge DataFrames |
| sort_values() | Sort by column |
| apply() | Apply function |
| loc/iloc | Label/integer selection |
| pivot_table() | Cross-tab reshape |

## Practical Takeaways
- Use `.loc` for safe assignments to avoid copy warnings.
- Prefer vectorized column operations over `apply` loops.
- Group by then aggregate for summary stats quickly.
- Handle NaNs deliberately: drop, fill, or interpolate.
- Get comfortable with merge/join for relational data.

## Chapter Quiz (5 MCQ)

1. `df.loc[0]` selects a row by:
   a) position  b) label  c) value  d) condition
   **Answer: b**

2. Which removes rows with any missing value?
   a) `fillna()`  b) `dropna()`  c) `isnull()`  d) `drop_duplicates()`
   **Answer: b**

3. `pd.merge(df1, df2, how='left')` keeps:
   a) only common rows  b) all rows from df1  c) all rows from both  d) all rows from df2
   **Answer: b**

4. `df.groupby('City')['Salary'].mean()` gives:
   a) per-city total salary  b) per-city average salary  c) overall average  d) median salary
   **Answer: b**

5. `pd.get_dummies()` is used to:
   a) remove duplicates  b) one-hot encode categoricals  c) fill NaNs  d) sort values
   **Answer: b**

## Next: Matplotlib
We'll cover basic plots, subplots, and customization.

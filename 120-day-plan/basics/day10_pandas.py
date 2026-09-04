# Day 10: Pandas Basics

## What is Pandas?

Pandas = Panel Data

**Why use Pandas?**
- Data analysis and manipulation
- Works with CSV, Excel, SQL, JSON
- Used by all data scientists
- Required for ML data preparation

**Install Pandas:**
```bash
pip install pandas
```

---

## 1. Series (1D Array)

```python
import pandas as pd

# Create Series
s = pd.Series([10, 20, 30, 40, 50])
print(s)
# 0    10
# 1    20
# 2    30
# 3    40
# 4    50
# dtype: int64

# With custom index
s = pd.Series([10, 20, 30], index=['a', 'b', 'c'])
print(s)
# a    10
# b    20
# c    30

# Access values
print(s['a'])      # 10
print(s[0])        # 10
print(s[['a', 'c']])  # a: 10, c: 30
```

---

## 2. DataFrame (2D Table)

```python
# Create DataFrame from dict
data = {
    'Name': ['Raushan', 'Priya', 'Amit', 'Sara'],
    'Age': [25, 23, 28, 22],
    'City': ['Bihar', 'Delhi', 'Mumbai', 'Chennai'],
    'Salary': [50000, 45000, 60000, 48000]
}

df = pd.DataFrame(data)
print(df)
#       Name  Age    City  Salary
# 0  Raushan   25   Bihar   50000
# 1    Priya   23   Delhi   45000
# 2     Amit   28  Mumbai   60000
# 3     Sara   22 Chennai   48000
```

---

## 3. Reading Data Files

```python
# CSV
df = pd.read_csv('data.csv')

# Excel
df = pd.read_excel('data.xlsx')

# JSON
df = pd.read_json('data.json')

# Save to CSV
df.to_csv('output.csv', index=False)

# Save to Excel
df.to_excel('output.xlsx', index=False)
```

---

## 4. Exploring Data

```python
# First 5 rows
print(df.head())

# Last 5 rows
print(df.tail())

# Shape (rows, columns)
print(df.shape)  # (4, 4)

# Column names
print(df.columns)  # ['Name', 'Age', 'City', 'Salary']

# Data types
print(df.dtypes)

# Info about DataFrame
print(df.info())

# Statistics
print(df.describe())
#              Age        Salary
# count   4.000000      4.000000
# mean   24.500000  50750.000000
# std     2.645751   6184.658439
# min    22.000000  45000.000000
# 25%    22.750000  47250.000000
# 50%    24.000000  49000.000000
# 75%    25.750000  52500.000000
# max    28.000000  60000.000000

# Unique values
print(df['City'].unique())  # ['Bihar' 'Delhi' 'Mumbai' 'Chennai']

# Value counts
print(df['City'].value_counts())
```

---

## 5. Selection & Indexing

### Select Columns
```python
# Single column
print(df['Name'])

# Multiple columns
print(df[['Name', 'Age']])
```

### Select Rows (loc - label based)
```python
# Single row
print(df.loc[0])

# Multiple rows
print(df.loc[0:2])

# Row and column
print(df.loc[0, 'Name'])  # 'Raushan'
print(df.loc[0:2, 'Name':'City'])
```

### Select Rows (iloc - integer based)
```python
# Single row
print(df.iloc[0])

# Multiple rows
print(df.iloc[0:2])

# Row and column
print(df.iloc[0, 0])  # 'Raushan'
print(df.iloc[0:2, 0:3])
```

### Boolean Selection
```python
# Filter rows
print(df[df['Age'] > 24])

# Multiple conditions
print(df[(df['Age'] > 24) & (df['Salary'] > 50000)])

# With isin
print(df[df['City'].isin(['Bihar', 'Delhi'])])
```

---

## 6. Basic Operations

### Add/Remove Columns
```python
# Add column
df['Country'] = 'India'

# Remove column
df = df.drop('Country', axis=1)

# Remove row
df = df.drop(0, axis=0)
```

### Rename Columns
```python
df = df.rename(columns={'Name': 'Employee', 'Salary': 'Income'})
```

### Sort
```python
# Sort by column
df = df.sort_values('Age')

# Sort descending
df = df.sort_values('Age', ascending=False)

# Sort by multiple columns
df = df.sort_values(['Age', 'Salary'], ascending=[True, False])
```

---

## 7. Practice Problems

### Problem 1: Create DataFrame
```python
import pandas as pd

# Create student data
data = {
    'Name': ['Alice', 'Bob', 'Charlie', 'David', 'Eva'],
    'Math': [85, 78, 92, 88, 76],
    'English': [90, 82, 88, 85, 79],
    'Science': [88, 75, 95, 82, 80]
}

df = pd.DataFrame(data)
print(df)
```

### Problem 2: Basic Analysis
```python
# Average score
print(f"Average Math: {df['Math'].mean():.2f}")
print(f"Average English: {df['English'].mean():.2f}")
print(f"Average Science: {df['Science'].mean():.2f}")

# Add total column
df['Total'] = df['Math'] + df['English'] + df['Science']
df['Average'] = df['Total'] / 3
print(df)
```

### Problem 3: Filtering
```python
# Students with Math > 80
print(df[df['Math'] > 80])

# Students with Average > 85
print(df[df['Average'] > 85])

# Top student in English
top_english = df[df['English'] == df['English'].max()]
print(f"Top English: {top_english['Name'].values[0]}")
```

### Problem 4: Sorting
```python
# Sort by Average
df_sorted = df.sort_values('Average', ascending=False)
print(df_sorted[['Name', 'Average']])

# Rank students
df['Rank'] = df['Average'].rank(ascending=False)
print(df[['Name', 'Average', 'Rank']])
```

### Problem 5: File Operations
```python
# Save to CSV
df.to_csv('students.csv', index=False)

# Read back
df_read = pd.read_csv('students.csv')
print(df_read.head())
```

### Problem 6: Real-World Example
```python
# Sales data
sales_data = {
    'Product': ['Laptop', 'Phone', 'Tablet', 'Monitor', 'Keyboard'],
    'Quantity': [10, 25, 15, 8, 30],
    'Price': [50000, 20000, 15000, 12000, 2000]
}

df = pd.DataFrame(sales_data)

# Add revenue column
df['Revenue'] = df['Quantity'] * df['Price']
print(df)

# Total revenue
print(f"Total Revenue: ₹{df['Revenue'].sum():,.2f}")

# Best selling product
best = df[df['Quantity'] == df['Quantity'].max()]
print(f"Best Seller: {best['Product'].values[0]}")

# Revenue by product
print(df[['Product', 'Revenue']].sort_values('Revenue', ascending=False))
```

---

## Summary

| Concept | Syntax | Example |
|---------|--------|---------|
| Create Series | `pd.Series()` | `pd.Series([1,2,3])` |
| Create DataFrame | `pd.DataFrame()` | `pd.DataFrame(data)` |
| Read CSV | `pd.read_csv()` | `pd.read_csv('data.csv')` |
| Save CSV | `to_csv()` | `df.to_csv('out.csv')` |
| Head | `df.head()` | First 5 rows |
| Info | `df.info()` | Column info |
| Describe | `df.describe()` | Statistics |
| Select column | `df['col']` | Single column |
| Select rows | `df.loc[]` or `df.iloc[]` | Label or integer |
| Filter | `df[condition]` | Boolean selection |
| Sort | `df.sort_values()` | Sort by column |

---

## What You Learned Today

1. ✅ Series is 1D, DataFrame is 2D
2. ✅ Read/write CSV, Excel, JSON
3. ✅ Explore data: head(), info(), describe()
4. ✅ Select with loc (label) and iloc (integer)
5. ✅ Filter with boolean conditions
6. ✅ Sort and rename
7. ✅ Basic data analysis

---

## Tomorrow (Day 11)

**Pandas Advanced**
- Groupby operations
- Merging DataFrames
- Handling missing values
- Data cleaning

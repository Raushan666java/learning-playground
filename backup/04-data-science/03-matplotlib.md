# Matplotlib Basic Plots

---

## Learning Objectives
- Understand what Matplotlib is
- Master basic plot types
- Learn customization and styling
- Practice with real examples

---

## 1. What is Matplotlib?

Matplotlib is a Python library for creating static, animated, and interactive visualizations.

```python
import matplotlib.pyplot as plt
```

---

## 2. Basic Line Plot

```python
import matplotlib.pyplot as plt
import numpy as np

# Data
x = np.array([1, 2, 3, 4, 5])
y = np.array([2, 4, 6, 8, 10])

# Create plot
plt.plot(x, y)
plt.xlabel('X Axis')
plt.ylabel('Y Axis')
plt.title('Basic Line Plot')
plt.show()
```

---

## 3. Multiple Lines

```python
import matplotlib.pyplot as plt
import numpy as np

x = np.array([1, 2, 3, 4, 5])
y1 = np.array([2, 4, 6, 8, 10])
y2 = np.array([1, 3, 5, 7, 9])

plt.plot(x, y1, label='Line 1')
plt.plot(x, y2, label='Line 2')
plt.xlabel('X Axis')
plt.ylabel('Y Axis')
plt.title('Multiple Lines')
plt.legend()
plt.show()
```

---

## 4. Bar Chart

```python
import matplotlib.pyplot as plt
import numpy as np

categories = ['A', 'B', 'C', 'D', 'E']
values = [25, 40, 30, 55, 45]

plt.bar(categories, values)
plt.xlabel('Categories')
plt.ylabel('Values')
plt.title('Bar Chart')
plt.show()
```

---

## 5. Histogram

```python
import matplotlib.pyplot as plt
import numpy as np

data = np.random.randn(1000)

plt.hist(data, bins=30)
plt.xlabel('Value')
plt.ylabel('Frequency')
plt.title('Histogram')
plt.show()
```

---

## 6. Scatter Plot

```python
import matplotlib.pyplot as plt
import numpy as np

x = np.random.rand(50)
y = np.random.rand(50)
colors = np.random.rand(50)
sizes = 100 * np.random.rand(50)

plt.scatter(x, y, c=colors, s=sizes, alpha=0.5)
plt.xlabel('X Axis')
plt.ylabel('Y Axis')
plt.title('Scatter Plot')
plt.colorbar()
plt.show()
```

---

## 7. Pie Chart

```python
import matplotlib.pyplot as plt

labels = ['A', 'B', 'C', 'D']
sizes = [25, 35, 20, 20]
colors = ['gold', 'lightblue', 'lightgreen', 'pink']

plt.pie(sizes, labels=labels, colors=colors, autopct='%1.1f%%')
plt.title('Pie Chart')
plt.show()
```

---

## 8. Subplots

```python
import matplotlib.pyplot as plt
import numpy as np

# Create subplots
fig, axes = plt.subplots(2, 2, figsize=(10, 8))

# Plot 1
axes[0, 0].plot([1, 2, 3], [1, 4, 9])
axes[0, 0].set_title('Line Plot')

# Plot 2
axes[0, 1].bar(['A', 'B', 'C'], [10, 20, 15])
axes[0, 1].set_title('Bar Chart')

# Plot 3
axes[1, 0].hist(np.random.randn(100))
axes[1, 0].set_title('Histogram')

# Plot 4
axes[1, 1].scatter(np.random.rand(50), np.random.rand(50))
axes[1, 1].set_title('Scatter Plot')

plt.tight_layout()
plt.show()
```

---

## 9. Customization

```python
import matplotlib.pyplot as plt
import numpy as np

x = np.array([1, 2, 3, 4, 5])
y = np.array([2, 4, 6, 8, 10])

# Customize style
plt.figure(figsize=(10, 6))
plt.plot(x, y, color='red', linestyle='--', linewidth=2, marker='o', markersize=8)
plt.xlabel('X Axis', fontsize=14)
plt.ylabel('Y Axis', fontsize=14)
plt.title('Customized Plot', fontsize=16)
plt.grid(True, alpha=0.3)
plt.tight_layout()
plt.savefig('plot.png', dpi=300)
plt.show()
```

---

## 10. Real-World Examples

### Example 1: Sales Dashboard
```python
import matplotlib.pyplot as plt
import numpy as np

months = ['Jan', 'Feb', 'Mar', 'Apr', 'May', 'Jun']
sales = [1000, 1500, 2000, 1800, 2200, 2500]
profit = [200, 300, 400, 350, 450, 500]

fig, (ax1, ax2) = plt.subplots(1, 2, figsize=(12, 5))

ax1.plot(months, sales, marker='o', label='Sales')
ax1.plot(months, profit, marker='s', label='Profit')
ax1.set_title('Sales & Profit')
ax1.legend()

ax2.bar(months, sales)
ax2.set_title('Monthly Sales')

plt.tight_layout()
plt.show()
```

### Example 2: Data Distribution
```python
import matplotlib.pyplot as plt
import numpy as np

data1 = np.random.normal(0, 1, 1000)
data2 = np.random.normal(2, 1.5, 1000)

plt.figure(figsize=(10, 6))
plt.hist(data1, bins=30, alpha=0.5, label='Group 1')
plt.hist(data2, bins=30, alpha=0.5, label='Group 2')
plt.xlabel('Value')
plt.ylabel('Frequency')
plt.title('Data Distribution')
plt.legend()
plt.show()
```

---

## 11. Exercises

### Exercise 1: Line Plot
```python
# Create a line plot of temperature over 7 days
days = ['Mon', 'Tue', 'Wed', 'Thu', 'Fri', 'Sat', 'Sun']
temps = [25, 28, 30, 27, 26, 32, 31]

# Write your code here
```

### Exercise 2: Bar Chart
```python
# Create a bar chart of student grades
students = ['Alice', 'Bob', 'Charlie', 'David']
grades = [85, 92, 78, 95]

# Write your code here
```

### Exercise 3: Scatter Plot
```python
# Create a scatter plot of study hours vs exam scores
hours = [2, 3, 5, 7, 8, 10]
scores = [65, 70, 75, 85, 88, 92]

# Write your code here
```

---

## 12. Interview Questions

### Q1: What is the difference between plt.plot() and plt.scatter()?
**Answer:**
- `plot()`: Simple line plots
- `scatter()`: Scatter plots with size/color variations

### Q2: How to save a plot?
**Answer:**
```python
plt.savefig('plot.png', dpi=300, bbox_inches='tight')
```

### Q3: What is the difference between figure and axes?
**Answer:**
- `figure`: The entire canvas
- `axes`: Individual plot areas

### Q4: How to create subplots?
**Answer:**
```python
fig, axes = plt.subplots(2, 2)
```

### Q5: How to customize plot style?
**Answer:**
```python
plt.plot(x, y, color='red', linestyle='--', marker='o')
```

### Q6: What is the object-oriented vs pyplot (stateful) interface?
**Answer:**
Pyplot (`plt.plot`) tracks a "current figure/axes" for convenience. The OO interface (`fig, ax = plt.subplots(); ax.plot()`) is explicit and better for subplots, reuse, and clarity. Prefer OO for real code.

### Q7: When would you use a box plot?
**Answer:**
Box plots summarize distribution (median, quartiles, outliers) across categories — good for comparing distributions and spotting outliers/IQR.

### Q8: What is the difference between `plt.show()` and `plt.savefig()`?
**Answer:**
`savefig` writes to a file; `show` displays interactively. In headless/server environments, always `savefig` and never `show`.

### Q9: How do you avoid overlapping labels and TkAgg issues on servers?
**Answer:**
Use `plt.tight_layout()`, `fig.savefig(..., bbox_inches='tight')`, and set an Agg backend (`matplotlib.use('Agg')`) for non-interactive environments.

### Q10: How do you plot a DataFrame directly with Pandas + Matplotlib?
**Answer:**
`df.plot(kind='line', x='x', y='y')`, `df['col'].hist()`, `df.plot.scatter(...)`, `df.groupby(...).plot()` — Pandas wraps Matplotlib with sensible defaults.

### Q11: What is `seaborn` and when to use it?
**Answer:**
A higher-level statistical visualization library built on Matplotlib. Great for `pairplot`, `heatmap`, `boxplot`, `distplot` with less code. Use for EDA; Matplotlib for fine control.

### Q12: What does `alpha` control and how is it useful for dense scatter plots?
**Answer:**
`alpha` sets transparency (0-1). For dense/overlapping points, low alpha reveals density patterns that opaque points would hide.

---

## 12. Common Mistakes to Avoid

```python
# ❌ Mistake 1: Calling plt.show() before savefig → blank/one-sided image
plt.show()
plt.savefig('x.png')   # ❌ saves empty plot — call savefig BEFORE show

# ❌ Mistake 2: Forgetting to update the current axes (stateful confusion)
# Use fig, ax = plt.subplots() and explicit ax.* calls

# ❌ Mistake 3: Not closing figures in loops (memory leak)
for df in frames:
    fig, ax = plt.subplots()
    ...
    plt.close(fig)     # avoid leaking figures

# ❌ Mistake 4: No tight_layout → cropped/overlapping labels

# ❌ Mistake 5: Using plt in a headless server without Agg backend → error
import matplotlib
matplotlib.use('Agg')  # non-interactive backend
```

---

## 13. More Exercises (with solutions)

### Exercise 4: Box plot of two groups
```python
import numpy as np
np.random.seed(1)
g1 = np.random.normal(0, 1, 100)
g2 = np.random.normal(2, 1.5, 100)
plt.boxplot([g1, g2], labels=['Group 1', 'Group 2'])
plt.title('Box Plot Comparison')
```

### Exercise 5: Multiple subplots with shared X
```python
fig, (ax1, ax2) = plt.subplots(2, 1, sharex=True, figsize=(8, 6))
ax1.plot([1, 2, 3], [1, 4, 9])
ax2.plot([1, 2, 3], [1, 8, 27])
ax1.set_title('Linear'); ax2.set_title('Cubic')
ax2.set_xlabel('X')
plt.tight_layout()
```

### Exercise 6: Annotate max point
```python
x = np.arange(0, 10, 0.1)
y = np.sin(x)
i = np.argmax(y)
plt.plot(x, y)
plt.scatter(x[i], y[i], color='red')
plt.annotate(f'max {y[i]:.2f}', (x[i], y[i]), textcoords="offset points", xytext=(0, 10), ha='center')
```

### Exercise 7: Stacked bar chart
```python
months = ['Jan', 'Feb', 'Mar']
direct = [10, 12, 11]
organic = [8, 9, 10]
plt.bar(months, direct, label='Direct')
plt.bar(months, organic, bottom=direct, label='Organic')
plt.legend()
plt.ylabel('Traffic')
```

---

## 14. Summary

| Function | Description |
|----------|-------------|
| plt.plot() | Line plot |
| plt.bar() | Bar chart |
| plt.hist() | Histogram |
| plt.scatter() | Scatter plot |
| plt.pie() | Pie chart |
| plt.subplot() | Subplots |
| plt.xlabel() | X-axis label |
| plt.ylabel() | Y-axis label |
| plt.title() | Plot title |
| plt.legend() | Legend |
| plt.grid() | Grid |
| plt.savefig() | Save plot |
| plt.boxplot() | Box plot |
| plt.tight_layout() | Fix overlaps |

## Practical Takeaways
- Use the object-oriented interface (`fig, ax`) for clean, reusable plots.
- `savefig` before `show`; use `Agg` backend on servers.
- Use `tight_layout()` and `bbox_inches='tight'` to avoid cropping.
- Overlay `alpha` transparency for dense data readability.
- Let Pandas/Seaborn handle common EDA plots; drop to Matplotlib for fine control.

## Chapter Quiz (5 MCQ)

1. Which saves a plot to a PNG file?
   a) `plt.show()`  b) `plt.savefig()'`  c) `plt.write()`  d) `plt.export()`
   **Answer: b**

2. `fig, ax = plt.subplots(2, 2)` creates:
   a) 2 figures  b) 4 subplots  c) 2 subplots  d) a 2x2 figure grid
   **Answer: d**

3. The object passed to `ax.plot()` in the OO interface:
   a) `figure`  b) `axes`  c) `canvas`  d) `pyplot`
   **Answer: b**

4. Which backend is used for headless/servers?
   a) TkAgg  b) Agg  c) QtAgg  d) WebAgg
   **Answer: b**

5. `bottom=` parameter in `plt.bar()` is used for:
   a) legend  b) stacked bars  c) gridlines  d) titles
   **Answer: b**

## Next: FastAPI
We'll cover API creation, Pydantic, and database integration.

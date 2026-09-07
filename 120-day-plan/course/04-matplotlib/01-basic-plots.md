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

---

## 13. Summary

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

---

## Next: FastAPI
We'll cover API creation, Pydantic, and database integration.

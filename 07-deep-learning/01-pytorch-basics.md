# Deep Learning with PyTorch

---

## Learning Objectives
- Understand what deep learning is
- Master PyTorch basics
- Learn neural network architecture
- Practice with real examples

---

## 1. What is Deep Learning?

Deep learning is a subset of machine learning that uses neural networks with many layers.

```python
import torch
import torch.nn as nn
import torch.optim as optim
```

---

## 2. PyTorch Basics

### Tensors
```python
import torch

# Create tensor
x = torch.tensor([1, 2, 3, 4, 5])
print(x)        # tensor([1, 2, 3, 4, 5])
print(type(x))  # <class 'torch.Tensor'>

# 2D tensor
x = torch.tensor([[1, 2, 3], [4, 5, 6]])
print(x.shape)  # torch.Size([2, 3])
```

### Operations
```python
import torch

x = torch.tensor([1.0, 2.0, 3.0])
y = torch.tensor([4.0, 5.0, 6.0])

# Element-wise operations
print(x + y)    # tensor([5., 7., 9.])
print(x * y)    # tensor([4., 10., 18.])
print(x.mean()) # tensor(2.)
```

---

## 3. Neural Network

### Basic Neural Network
```python
import torch
import torch.nn as nn

class SimpleNN(nn.Module):
    def __init__(self):
        super(SimpleNN, self).__init__()
        self.layer1 = nn.Linear(10, 64)
        self.layer2 = nn.Linear(64, 32)
        self.output = nn.Linear(32, 1)
        self.relu = nn.ReLU()
    
    def forward(self, x):
        x = self.relu(self.layer1(x))
        x = self.relu(self.layer2(x))
        x = self.output(x)
        return x

# Create model
model = SimpleNN()
print(model)
```

---

## 4. Training Loop

```python
import torch
import torch.nn as nn
import torch.optim as optim
from sklearn.model_selection import train_test_split
from sklearn.preprocessing import StandardScaler
import numpy as np

# Create dataset
X = np.random.rand(1000, 10).astype(np.float32)
y = np.random.rand(1000, 1).astype(np.float32)

# Split data
X_train, X_test, y_train, y_test = train_test_split(X, y, test_size=0.2)

# Convert to tensors
X_train = torch.tensor(X_train)
y_train = torch.tensor(y_train)
X_test = torch.tensor(X_test)
y_test = torch.tensor(y_test)

# Define model
class SimpleNN(nn.Module):
    def __init__(self):
        super(SimpleNN, self).__init__()
        self.layer1 = nn.Linear(10, 64)
        self.layer2 = nn.Linear(64, 32)
        self.output = nn.Linear(32, 1)
        self.relu = nn.ReLU()
    
    def forward(self, x):
        x = self.relu(self.layer1(x))
        x = self.relu(self.layer2(x))
        x = self.output(x)
        return x

model = SimpleNN()
criterion = nn.MSELoss()
optimizer = optim.Adam(model.parameters(), lr=0.001)

# Training loop
for epoch in range(100):
    # Forward pass
    outputs = model(X_train)
    loss = criterion(outputs, y_train)
    
    # Backward pass
    optimizer.zero_grad()
    loss.backward()
    optimizer.step()
    
    if (epoch + 1) % 10 == 0:
        print(f"Epoch [{epoch+1}/100], Loss: {loss.item():.4f}")
```

---

## 5. Real-World Example

```python
import torch
import torch.nn as nn
import torch.optim as optim
from sklearn.datasets import make_classification
from sklearn.model_selection import train_test_split
from sklearn.preprocessing import StandardScaler
import numpy as np

# Create classification dataset
X, y = make_classification(
    n_samples=1000,
    n_features=10,
    n_classes=2,
    random_state=42
)

# Split and scale
X_train, X_test, y_train, y_test = train_test_split(X, y, test_size=0.2)
scaler = StandardScaler()
X_train = scaler.fit_transform(X_train)
X_test = scaler.transform(X_test)

# Convert to tensors
X_train = torch.tensor(X_train, dtype=torch.float32)
y_train = torch.tensor(y_train, dtype=torch.float32).reshape(-1, 1)
X_test = torch.tensor(X_test, dtype=torch.float32)
y_test = torch.tensor(y_test, dtype=torch.float32).reshape(-1, 1)

# Define model
class Classifier(nn.Module):
    def __init__(self):
        super(Classifier, self).__init__()
        self.layer1 = nn.Linear(10, 64)
        self.layer2 = nn.Linear(64, 32)
        self.output = nn.Linear(32, 1)
        self.relu = nn.ReLU()
        self.sigmoid = nn.Sigmoid()
    
    def forward(self, x):
        x = self.relu(self.layer1(x))
        x = self.relu(self.layer2(x))
        x = self.sigmoid(self.output(x))
        return x

model = Classifier()
criterion = nn.BCELoss()
optimizer = optim.Adam(model.parameters(), lr=0.001)

# Train
for epoch in range(100):
    outputs = model(X_train)
    loss = criterion(outputs, y_train)
    
    optimizer.zero_grad()
    loss.backward()
    optimizer.step()
    
    if (epoch + 1) % 10 == 0:
        print(f"Epoch [{epoch+1}/100], Loss: {loss.item():.4f}")

# Evaluate
with torch.no_grad():
    test_outputs = model(X_test)
    predicted = (test_outputs > 0.5).float()
    accuracy = (predicted == y_test).float().mean()
    print(f"Test Accuracy: {accuracy.item():.4f}")
```

---

## 6. Exercises

### Exercise 1: Regression Model
```python
# Build a regression model to predict house prices
# Use features: area, bedrooms, age

# Write your code here
```

### Exercise 2: Classification Model
```python
# Build a classifier for iris dataset
# Use all 4 features

# Write your code here
```

### Exercise 3: Save and Load Model
```python
# Save your trained model
# Load it and make predictions

# Write your code here
```

---

## 7. Interview Questions

### Q1: What is a neural network?
**Answer:**
Computational model inspired by biological neural networks.

### Q2: What is backpropagation?
**Answer:**
Algorithm for computing gradients in neural networks.

### Q3: What is the difference between ReLU and Sigmoid?
**Answer:**
- `ReLU`: f(x) = max(0, x)
- `Sigmoid`: f(x) = 1 / (1 + e^(-x))

### Q4: What is overfitting?
**Answer:**
Model performs well on training data but poorly on test data.

### Q5: What is dropout?
**Answer:**
Regularization technique that randomly sets neurons to zero during training.

---

## 8. Summary

| Component | Description |
|-----------|-------------|
| Tensor | Multi-dimensional array |
| nn.Module | Base class for neural networks |
| nn.Linear | Fully connected layer |
| nn.ReLU | Activation function |
| nn.MSELoss | Loss function for regression |
| nn.BCELoss | Loss function for binary classification |
| optim.Adam | Optimizer |

---

## Next: Transformers
We'll cover attention mechanism and transformer architecture.

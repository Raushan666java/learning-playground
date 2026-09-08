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

### Q6: What is the difference between training mode and eval mode?
**Answer:** `model.train()` enables dropout/batchnorm behavior; `model.eval()` disables them. Always switch to eval before inference, otherwise dropout randomly zeroes outputs → wrong predictions.

```python
model.eval()          # before inference
with torch.no_grad(): # disables gradient tracking (saves memory)
    preds = model(x)
```

### Q7: What is gradient descent? How does `optimizer.step()` fit in?
**Answer:** Gradient descent iteratively updates weights to minimize loss. PyTorch: `loss.backward()` computes gradients, `optimizer.step()` applies the update using the optimizer (SGD/Adam). `optimizer.zero_grad()` resets gradients each step so they don't accumulate.

### Q8: Why call `zero_grad()` before `backward()`?
**Answer:** PyTorch accumulates gradients (`loss.backward()` adds to existing `.grad`). Without resetting, gradients from all batches combine — wrong updates.

### Q9: What is the difference between `nn.Linear` and a convolutional layer?
**Answer:** `nn.Linear` connects every input to every output (dense). `nn.Conv2d` uses local receptive fields with shared weights — good for image/spatial structure, far fewer parameters.

### Q10: What is a loss function and why choose MSE vs BCE?
**Answer:** Loss measures how wrong predictions are. MSE for regression (continuous), BCE for binary classification (probabilities 0-1), CrossEntropy for multi-class.

### Q11: What is a tensor and how does it differ from numpy array?
**Answer:** A multidimensional array that supports GPU computation and automatic differentiation (`requires_grad`). Numpy only runs on CPU with no autograd.

### Q12: How do you move a model to GPU?
**Answer:** `model.to('cuda')`, tensors `data.to('cuda')`. Check availability with `torch.cuda.is_available()`.

### Q13: What is a DataLoader and why use it?
**Answer:** Iterates over data in batches (`batch_size`) with shuffling/parallel loading. Critical for training efficiency and generalization.

### Q14: What is a validation set used for?
**Answer:** Tune hyperparameters and check generalization during training — distinct from test set used only at the end.

### Q15: How do you handle class imbalance?
**Answer:** Weighted loss (`pos_weight` in BCEWithLogitsLoss), oversampling minority, class weights, or focal loss.

---

## Exercises (Full Solutions)

### Solution 1: Regression Model (House Prices)
```python
import torch, torch.nn as nn, torch.optim as optim
import numpy as np
from sklearn.model_selection import train_test_split
from sklearn.preprocessing import StandardScaler

np.random.seed(42)
X = np.random.rand(800, 3).astype(np.float32)   # area, bedrooms, age
y = (X[:,0]*100 + X[:,1]*20 - X[:,2]*2 + 10).reshape(-1,1).astype(np.float32)

X_train, X_test, y_train, y_test = train_test_split(X, y, test_size=0.2)
sc = StandardScaler()
Xtr = torch.tensor(sc.fit_transform(X_train))
Xte = torch.tensor(sc.transform(X_test))
ytr = torch.tensor(y_train); yte = torch.tensor(y_test)

class Regressor(nn.Module):
    def __init__(self):
        super().__init__()
        self.fc1 = nn.Linear(3, 64)
        self.fc2 = nn.Linear(64, 32)
        self.out = nn.Linear(32, 1)
        self.relu = nn.ReLU()
    def forward(self, x):
        return self.out(self.relu(self.fc2(self.relu(self.fc1(x)))))

model = Regressor()
opt = optim.Adam(model.parameters(), lr=0.001)
loss_fn = nn.MSELoss()

for epoch in range(200):
    opt.zero_grad()
    loss = loss_fn(model(Xtr), ytr)
    loss.backward()
    opt.step()

model.eval()
with torch.no_grad():
    mse = loss_fn(model(Xte), yte).item()
print(f"Test MSE: {mse:.4f}")
```

### Solution 2: Iris Classifier (Multi-class)
```python
import torch, torch.nn as nn, torch.optim as optim
from sklearn.datasets import load_iris
from sklearn.model_selection import train_test_split
from sklearn.preprocessing import StandardScaler

data = load_iris()
X = data.data.astype('float32')
y = data.target.astype('int64')   # 3 classes

X_train, X_test, y_train, y_test = train_test_split(X, y, test_size=0.2, random_state=42)
sc = StandardScaler()
Xtr = torch.tensor(sc.fit_transform(X_train))
Xte = torch.tensor(sc.transform(X_test))
ytr = torch.tensor(y_train); yte = torch.tensor(y_test)

class IrisNet(nn.Module):
    def __init__(self):
        super().__init__()
        self.fc1 = nn.Linear(4, 32)
        self.fc2 = nn.Linear(32, 3)   # 3 outputs (no sigmoid - logits)
        self.relu = nn.ReLU()
    def forward(self, x):
        return self.fc2(self.relu(self.fc1(x)))

model = IrisNet()
opt = optim.Adam(model.parameters(), lr=0.01)
loss_fn = nn.CrossEntropyLoss()

for epoch in range(300):
    opt.zero_grad()
    loss = loss_fn(model(Xtr), ytr)
    loss.backward()
    opt.step()

model.eval()
with torch.no_grad():
    preds = model(Xte).argmax(dim=1)
    acc = (preds == yte).float().mean().item()
print(f"Test Accuracy: {acc:.4f}")
```

### Solution 3: Save and Load
```python
# Save
torch.save(model.state_dict(), 'iris_model.pt')
# Load (must instantiate the same architecture)
loaded = IrisNet()
loaded.load_state_dict(torch.load('iris_model.pt'))
loaded.eval()
```

---

## Common Mistakes to Avoid

```python
# ❌ Mistake 1: Forgetting model.eval() before prediction
# Dropout/batchnorm cause random/wrong outputs

# ❌ Mistake 2: Not calling zero_grad() -> gradient explosion
# Gradients accumulate across iterations

# ❌ Mistake 3: Wrong loss function
# Use CrossEntropyLoss for multi-class, NOT BCELoss
# (CrossEntropyLoss expects logits, BCELoss needs sigmoid+squeeze)

# ❌ Mistake 4: Not scaling/normalizing features
# Neural nets train poorly on raw unscaled data

# ❌ Mistake 5: Data type mismatch (float64 vs float32)
# Use dtype=torch.float32

# ❌ Mistake 6: Very large learning rate → NaN divergence
# Try lr 1e-3 → 1e-4 for Adam

# ❌ Mistake 7: Training and evaluating in same mode/memory
# Wrap eval in torch.no_grad()
```

---

## 15+ Practice Problems

```
1. XOR problem (single hidden layer predictions)
2. House price regression from 5 features
3. Iris multi-class classifier (above)
4. Fashion MNIST (image) classifier with flatten + dense
5. Add dropout and compare overfitting
6. Add batch normalization to a network
7. Tune learning rate (1e-1 → 1e-5) and compare loss curves
8. Early stopping based on validation loss
9. Use DataLoader with batch_size=32
10. Binary classification (BCEWithLogitsLoss)
11. Add weight decay (L2 regularization)
12. Save best model by validation accuracy
13. Predict sequence with a simple RNN
14. Plot loss curves for train vs validation
15. Implement k-fold cross-validation training
16. Compare ReLU vs Tanh vs Sigmoid activations
17. Load a pre-trained model and fine-tune last layer
```

---

## Quick Reference Card

```python
import torch, torch.nn as nn, torch.optim as optim

model = nn.Sequential(
    nn.Linear(10, 64), nn.ReLU(),
    nn.Linear(64, 32), nn.ReLU(),
    nn.Linear(32, 1)
)
criterion = nn.MSELoss()
optimizer = optim.Adam(model.parameters(), lr=0.001)

# Train one step
optimizer.zero_grad()
loss = criterion(model(X), y)
loss.backward()
optimizer.step()

# Evaluate
model.eval()
with torch.no_grad():
    pred = model(X_test)
```

---

## Summary

| Component | Description |
|-----------|-------------|
| Tensor | Multi-dimensional array (GPU + autograd) |
| nn.Module | Base class for neural networks |
| nn.Linear | Fully connected layer |
| nn.ReLU | Activation function |
| nn.MSELoss | Loss function for regression |
| nn.BCELoss | Loss function for binary classification |
| nn.CrossEntropyLoss | Multi-class loss (expects logits) |
| optim.Adam | Optimizer |

**Key flow:** forward → compute loss → zero_grad → backward → step. Always `model.eval()` + `torch.no_grad()` for inference.

---

## Next: Transformers
We'll cover attention mechanism and transformer architecture.

# Day 8 — Deep Learning with PyTorch

---

## Learning Objectives
- Understand what Deep Learning is
- Master Neural Network fundamentals
- Learn Activation Functions (ReLU, Sigmoid, Softmax)
- Understand Forward Propagation and Backpropagation
- Master PyTorch basics (Tensors, nn.Module)
- Learn Training Loop structure
- Understand Optimizers and Learning Rate
- Practice with a real Customer Classifier project

---

## 1. What is Deep Learning?

### Traditional ML
```
Data
 ↓
Feature Engineering
 ↓
ML Algorithm
 ↓
Prediction
```

### Deep Learning
```
Raw/processed data
       ↓
Neural Network
       ↓
Learned representations
       ↓
Prediction
```

**Key Difference:** A neural network learns useful features automatically through its layers.

---

## 2. Neural Network

### Basic Structure
```
Input Layer
    ↓
Hidden Layer
    ↓
Hidden Layer
    ↓
Output Layer
```

### Example
```
Age ─────────┐
Salary ──────┤
Experience ──┤ → Neural Network → Churn probability
Calls ───────┘
```

---

## 3. Neuron

A neuron performs:

```
z = w1*x1 + w2*x2 + w3*x3 + b

output = activation(z)
```

Where:
- `x` = input
- `w` = weight (learned)
- `b` = bias (learned)

### Example
```
x1 = age
x2 = salary
x3 = experience

w1, w2, w3 = learned weights

The model learns the weights during training.
```

---

## 4. Activation Functions

Without activation functions, stacking many linear layers would still produce a linear transformation.

### ReLU (Most Common)
```python
# ReLU(x) = max(0, x)

# Example:
-5 → 0
-2 → 0
 0 → 0
 3 → 3
 8 → 8
```

### Sigmoid
```python
# Output: 0 to 1

# Often useful for binary classification output.
0.92 → 92% probability
0.15 → 15% probability
```

### Softmax
```python
# Used for multi-class classification

# Example:
Cat       0.10
Dog       0.75
Horse     0.15

# Total: 1.00
```

---

## 5. Forward Propagation

During prediction/training:

```
Input
 ↓
Layer 1
 ↓
Activation
 ↓
Layer 2
 ↓
Activation
 ↓
Output
```

This is called forward propagation.

```python
# Example:
output = model(X)

# The network takes the input and calculates the output.
```

---

## 6. Loss Function

The model needs to know: **How wrong was my prediction?**

### For Regression
```
MSE (Mean Squared Error)
```

### For Classification
```
Cross Entropy Loss
```

```python
import torch.nn as nn

loss_fn = nn.CrossEntropyLoss()
```

---

## 7. Backpropagation ⭐⭐⭐⭐⭐

This is one of the most important concepts.

```
Prediction
   ↓
Loss

The model calculates how much each weight contributed to the error.

Then gradients are calculated.

Loss
 ↓
Gradients
 ↓
Weights updated
```

This happens through backpropagation.

---

## 8. Gradient Descent

The idea is:

```
Current weights
      ↓
Calculate loss
      ↓
Calculate gradients
      ↓
Update weights
      ↓
Lower loss
```

Conceptually:

```
Loss
 ^
 |\
 | \
 |  \
 |   \____
 |
 +------------> Parameters
```

The optimizer determines how weights are updated.

---

## 9. PyTorch Basics

### Installation
```bash
pip install torch torchvision
```

### Basic Import
```python
import torch

print(torch.__version__)
```

---

## 10. Tensor

PyTorch's fundamental data structure is the **tensor**.

```
NumPy array
        ↓
PyTorch Tensor
        ↓
GPU acceleration
```

### Basic Tensor
```python
import torch

x = torch.tensor([1, 2, 3, 4])
print(x)

# Matrix
x = torch.tensor([
    [1, 2],
    [3, 4]
])
print(x.shape)  # torch.Size([2, 2])
```

---

## 11. Tensor Operations

```python
import torch

a = torch.tensor([1.0, 2.0, 3.0])
b = torch.tensor([4.0, 5.0, 6.0])

print(a + b)   # tensor([5., 7., 9.])
print(a * b)   # tensor([4., 10., 18.])

# Matrix multiplication
a = torch.tensor([
    [1.0, 2.0],
    [3.0, 4.0]
])

b = torch.tensor([
    [5.0, 6.0],
    [7.0, 8.0]
])

result = a @ b
print(result)
```

---

## 12. Your First Neural Network

```python
import torch
import torch.nn as nn

class NeuralNetwork(nn.Module):
    def __init__(self):
        super().__init__()
        
        self.network = nn.Sequential(
            nn.Linear(4, 16),
            nn.ReLU(),
            
            nn.Linear(16, 8),
            nn.ReLU(),
            
            nn.Linear(8, 2)
        )
    
    def forward(self, x):
        return self.network(x)

# Create model
model = NeuralNetwork()
print(model)
```

### Architecture
```
4 inputs
   ↓
16 neurons
   ↓
8 neurons
   ↓
2 outputs
```

---

## 13. What does nn.Linear(4, 16) mean?

```
4 input features
        ↓
16 output neurons
```

Mathematically:

```
y = xW + b
```

The weights and biases are **learnable parameters**.

---

## 14. Training a Neural Network

### The Basic Training Loop

```python
for epoch in range(epochs):
    
    optimizer.zero_grad()          # 1. Clear old gradients
    
    output = model(X_train)        # 2. Forward pass
    
    loss = loss_fn(output, y_train)  # 3. Calculate loss
    
    loss.backward()                # 4. Backpropagation
    
    optimizer.step()               # 5. Update weights
```

### Understand Every Line

```
1. optimizer.zero_grad()
   → Clear old gradients

2. output = model(X_train)
   → Forward pass

3. loss = loss_fn(output, y_train)
   → Calculate loss

4. loss.backward()
   → Backpropagation

5. optimizer.step()
   → Update weights
```

**This loop is fundamental to PyTorch.**

---

## 15. Optimizers

### Common Optimizers
```
- SGD
- Adam
- AdamW
```

### Adam (Most Common)
```python
optimizer = torch.optim.Adam(
    model.parameters(),
    lr=0.001
)
```

---

## 16. Learning Rate

### Too High
```
loss
 ↓
jumps around
 ↓
training unstable
```

### Too Low
```
training
 ↓
very slow
```

### Good Learning Rate
```
training
 ↓
loss gradually decreases
```

**Typical starting point:** `lr=0.001`

---

## 17. Epoch

An epoch means the model has gone through the training dataset **once**.

```python
epochs = 100

# means the training process goes through the dataset 100 times.
```

---

## 18. Batch Size

You usually don't feed millions of samples to the model at once.

```
1,000,000 samples
       ↓
batches
       ↓
Batch 1
Batch 2
Batch 3
...
```

```python
batch_size = 32

# means approximately 32 samples are processed at a time.
```

### Important Terms
```
Dataset
Batch
Iteration
Epoch
```

---

## 19. GPU

### Check GPU
```python
device = torch.device(
    "cuda" if torch.cuda.is_available()
    else "cpu"
)

print(device)
```

### Move Model
```python
model = model.to(device)
```

### Move Data
```python
X = X.to(device)
y = y.to(device)
```

### Why GPU?
```
CPU
 ↓
Good for normal computation

GPU
 ↓
Massively parallel tensor computation
 ↓
Deep Learning
 ↓
LLMs
```

---

## 20. Training vs Evaluation

### During Training
```python
model.train()
```

### During Evaluation
```python
model.eval()

with torch.no_grad():
    predictions = model(X_test)
```

**`torch.no_grad()`** prevents unnecessary gradient calculations during inference.

---

## 21. Complete Mini Example

```python
import torch
import torch.nn as nn

# Dataset
X = torch.tensor([
    [25.0, 30000.0, 2.0, 1.0],
    [30.0, 45000.0, 5.0, 2.0],
    [40.0, 70000.0, 10.0, 4.0],
    [50.0, 90000.0, 15.0, 5.0]
])

y = torch.tensor([0, 0, 1, 1])

# Model
class Model(nn.Module):
    def __init__(self):
        super().__init__()
        self.layers = nn.Sequential(
            nn.Linear(4, 16),
            nn.ReLU(),
            nn.Linear(16, 8),
            nn.ReLU(),
            nn.Linear(8, 2)
        )
    
    def forward(self, x):
        return self.layers(x)

model = Model()
loss_fn = nn.CrossEntropyLoss()
optimizer = torch.optim.Adam(model.parameters(), lr=0.001)

# Training
for epoch in range(100):
    optimizer.zero_grad()
    output = model(X)
    loss = loss_fn(output, y)
    loss.backward()
    optimizer.step()
    
    if epoch % 10 == 0:
        print(f"Epoch: {epoch}, Loss: {loss.item():.4f}")
```

### The Complete Flow
```
X
 ↓
Neural Network
 ↓
Prediction
 ↓
Loss
 ↓
Backward()
 ↓
Gradients
 ↓
Adam
 ↓
Updated weights
 ↓
Repeat
```

---

## 22. The Most Important Deep Learning Terms

You should be comfortable explaining these in an interview:

```
Neuron
Layer
Weight
Bias
Activation Function
Forward Propagation
Loss Function
Backpropagation
Gradient
Gradient Descent
Optimizer
Learning Rate
Epoch
Batch
Tensor
GPU
Training
Validation
Inference
Overfitting
```

---

## 23. Deep Learning → LLM Connection

This is especially important for your career goal.

```
Neural Networks
      ↓
Deep Learning
      ↓
Sequence Models
      ↓
Attention
      ↓
Transformers
      ↓
Large Language Models
      ↓
GPT / Claude / Gemini / Llama
      ↓
RAG / Agents
```

**So the next major step is Transformers.**

---

## 24. Interview Questions

### Q1: What is a neural network?
**Answer:** A computational model consisting of interconnected layers of neurons that learn parameters from data.

### Q2: What is an epoch?
**Answer:** One complete pass through the training dataset.

### Q3: What is backpropagation?
**Answer:** The process of calculating gradients of the loss with respect to model parameters so the optimizer can update those parameters.

### Q4: What does loss.backward() do?
**Answer:** It computes gradients for the model parameters involved in the computation.

### Q5: What does optimizer.step() do?
**Answer:** It updates the model parameters using their gradients.

### Q6: What is the difference between model.train() and model.eval()?
**Answer:** They switch the model between training and inference/evaluation behavior, which matters for layers such as dropout and batch normalization.

### Q7: What is a tensor?
**Answer:** A multidimensional numerical data structure used extensively by deep-learning frameworks such as PyTorch.

### Q8: Why use GPU?
**Answer:** Neural networks perform huge numbers of parallel numerical operations, which GPUs can execute efficiently.

---

## 25. Exercises

### Exercise 1: Basic Neural Network
```python
# Build a neural network for regression
# Input: 5 features
# Output: 1 value

# Write your code here
```

### Exercise 2: Classification
```python
# Build a classifier for iris dataset
# Input: 4 features
# Output: 3 classes

# Write your code here
```

### Exercise 3: Training Loop
```python
# Implement a complete training loop
# with validation

# Write your code here
```

---

## 26. Day 8 Assignment

### Build a PyTorch Classifier

### Dataset
Create at least 100-500 synthetic customer records:
- age
- salary
- experience
- support_calls
- churn

### Requirements

Build:
```
customer_dl/
├── train.py
├── model.py
├── predict.py
├── model.pth
└── requirements.txt
```

Your model should have:
```
Input
 ↓
Linear
 ↓
ReLU
 ↓
Linear
 ↓
ReLU
 ↓
Output
```

Implement:
- PyTorch tensors
- Dataset / DataLoader
- Training loop
- CrossEntropyLoss
- Adam optimizer
- Train/validation split
- GPU detection
- Model saving
- Model loading
- Prediction

---

## 27. Next: Day 9

We'll learn why Transformers replaced RNNs for modern LLMs:

```
RNN
 ↓
LSTM
 ↓
Attention
 ↓
Self-Attention ⭐
 ↓
Transformer ⭐⭐⭐⭐⭐
 ↓
Encoder / Decoder
 ↓
Tokens
 ↓
Embeddings
 ↓
LLMs
```

After that, we'll enter the part most directly relevant to your target jobs:

```
LLM APIs → Prompt Engineering → Structured Output → Function/Tool Calling → RAG → LangChain/LangGraph → Agents → MCP → Production AI
```

# 09 — Deep Learning & PyTorch (10 chapters)

## Core PyTorch Pattern

```python
import torch
import torch.nn as nn

class MyModel(nn.Module):
    def __init__(self):
        super().__init__()
        self.fc = nn.Linear(784, 10)
    
    def forward(self, x):
        return self.fc(x)

model = MyModel()
criterion = nn.CrossEntropyLoss()
optimizer = torch.optim.Adam(model.parameters())
```

## Practice Files

| File | Build |
|------|-------|
| `practice/mlp.py` | Multi-layer perceptron on MNIST |
| `practice/cnn.py` | CNN for image classification |
| `practice/rnn.py` | RNN/LSTM for text |
| `practice/transfer.py` | Transfer learning with ResNet |

## Key Architectures

| Architecture | Use Case |
|-------------|----------|
| CNN | Images, spatial data |
| RNN/LSTM | Sequences, time series |
| Transformer | Text, any sequence |
| Autoencoder | Dimensionality reduction, anomaly detection |

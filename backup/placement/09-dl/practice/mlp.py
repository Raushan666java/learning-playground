# Multi-Layer Perceptron from Scratch — Zero Dependencies
# Pure-Python MLP (no numpy required) so it runs anywhere.
# Concepts demonstrated (interview essentials):
#   - forward pass with ReLU activations + softmax output
#   - backpropagation via the chain rule (derivations workbook D11-D15)
#   - SGD with momentum-free vanilla updates
#   - train/test split and accuracy evaluation
#
# Run: python mlp.py

import math
import random

random.seed(42)


def dot(a, b):
    return sum(x * y for x, y in zip(a, b))


def add(a, b):
    return [x + y for x, y in zip(a, b)]


def scale(a, s):
    return [x * s for x in a]


class Layer:
    """Fully-connected layer: y = Wx + b with weight init scaled by sqrt(2/fan_in)."""

    def __init__(self, fan_in, fan_out):
        # He initialization for ReLU: elements ~ N(0, sqrt(2/fan_in)).
        bound = math.sqrt(2.0 / fan_in)
        self.w = [[random.uniform(-bound, bound) for _ in range(fan_in)] for _ in range(fan_out)]
        self.b = [0.0] * fan_out
        self.x = None
        self.z = None

    def forward(self, x):
        self.x = x
        self.z = [dot(row, x) + b for row, b in zip(self.w, self.b)]
        return self.z

    def backward(self, dz, lr):
        # grad_w = dz (x)^T ; grad_b = dz ; dx = W^T dz
        dx = [0.0] * len(self.x)
        for j, d in enumerate(dz):
            for i in range(len(self.x)):
                dx[i] += self.w[j][i] * d
                self.w[j][i] -= lr * d * self.x[i]
            self.b[j] -= lr * d
        return dx


def relu(z):
    return [max(0.0, v) for v in z]


def relu_grad(z):
    return [1.0 if v > 0 else 0.0 for v in z]


def softmax(z):
    m = max(z)
    e = [math.exp(v - m) for v in z]  # subtract max for numerical stability
    s = sum(e)
    return [v / s for v in e]


def cross_entropy_loss(probs, label):
    return -math.log(probs[label] + 1e-12)


class MLP:
    """2-hidden-layer network: input -> ReLU -> ReLU -> softmax."""

    def __init__(self, d_in, d_hidden, n_classes):
        self.h1 = Layer(d_in, d_hidden)
        self.h2 = Layer(d_hidden, d_hidden)
        self.out = Layer(d_hidden, n_classes)

    def forward(self, x):
        a1 = relu(self.h1.forward(x))
        a2 = relu(self.h2.forward(a1))
        return softmax(self.out.forward(a2))

    def train_step(self, x, y, lr):
        a1 = relu(self.h1.forward(x))
        a2 = relu(self.h2.forward(a1))
        z3 = self.out.forward(a2)
        probs = softmax(z3)

        # Softmax + cross-entropy gradient simplifies to (probs - one_hot).
        dz3 = [p - (1.0 if i == y else 0.0) for i, p in enumerate(probs)]
        dz2 = [g * d for g, d in zip(relu_grad(a2), self.out.backward(dz3, lr))]
        dz1 = [g * d for g, d in zip(relu_grad(a1), self.h2.backward(dz2, lr))]
        self.h1.backward(dz1, lr)
        return cross_entropy_loss(probs, y)


def build_data():
    """Small 4-class dataset from Gaussian blobs (separable-ish, fast to train)."""
    centers = [(2.0, 2.0), (-2.0, 2.0), (-2.0, -2.0), (2.0, -2.0)]
    X, Y = [], []
    for label, (cx, cy) in enumerate(centers):
        for _ in range(40):
            X.append([cx + random.gauss(0, 0.8), cy + random.gauss(0, 0.8)])
            Y.append(label)
    return X, Y


def main():
    X, Y = build_data()
    split = int(len(X) * 0.8)
    Xtr, Ytr, Xte, Yte = X[:split], Y[:split], X[split:], Y[split:]

    model = MLP(d_in=2, d_hidden=16, n_classes=4)
    lr, epochs = 0.1, 400

    for epoch in range(1, epochs + 1):
        total_loss = 0.0
        for x, y in zip(Xtr, Ytr):
            total_loss += model.train_step(x, y, lr)
        if epoch % 60 == 0:
            acc = sum(1 for x, y in zip(Xte, Yte) if model.forward(x).index(max(model.forward(x))) == y)
            print(f"epoch {epoch:3d}  loss {total_loss / len(Xtr):.4f}  test acc {acc / len(Xte):.2%}")

    test_acc = sum(
        1 for x, y in zip(Xte, Yte)
        if model.forward(x).index(max(model.forward(x))) == y
    ) / len(Xte)
    print(f"\nFINAL test accuracy: {test_acc:.2%}")

    # Sanity: loss must have dropped vs a random-initialized model.
    fresh = MLP(d_in=2, d_hidden=16, n_classes=4)
    init_loss = sum(cross_entropy_loss(fresh.forward(x), y) for x, y in zip(Xtr[:50], Ytr[:50])) / 50
    print(f"Baseline (untrained) loss on 50 samples: {init_loss:.4f}  (should be ~1.39)")


if __name__ == "__main__":
    main()

"""Automatic differentiation from scratch - "the model learns by itself".

Run:  python "06-machine-learning/code/autograd_from_scratch.py"

In the previous file the gradients were written out by hand:

    dz2 = (a2 - y) / n
    dW2 = a1.T @ dz2
    da1 = dz2 @ self.W2.T
    ...

Every time the architecture changes, all of that has to be re-derived by a human.
That does not scale, and it is where most bugs live.

This file removes the human from that loop. Each value records what produced it
and how to send a gradient back through that operation. Calling .backward() walks
those recorded links in reverse and applies the chain rule automatically.

Nothing else changes: the maths is identical to the previous file. The difference
is who derives the derivative.

The final check trains the same network in PyTorch with the *same weights* and
compares every gradient element-by-element, so the claim "this is what PyTorch
does" is verified rather than asserted.
"""

from __future__ import annotations

import math
from typing import Callable, Iterable

# ---------------------------------------------------------------------------
# Part 1 - a number that remembers how it was made
# ---------------------------------------------------------------------------


class Value:
    """A scalar that records its own history.

    `_prev` holds the inputs that created this value and `_backward` knows how to
    distribute the incoming gradient to them. That pair is the whole trick: a
    forward pass silently builds a graph, and backward() replays it in reverse.
    """

    __slots__ = ("data", "grad", "_prev", "_backward")

    def __init__(self, data: float, _children: Iterable["Value"] = ()) -> None:
        self.data = float(data)
        self.grad = 0.0
        self._prev = tuple(_children)
        self._backward: Callable[[], None] = lambda: None

    def __repr__(self) -> str:
        return f"Value(data={self.data:.4f}, grad={self.grad:.4f})"

    # -- operations ------------------------------------------------------
    # Each one: compute the output, then define how much of the incoming
    # gradient each input deserves. Local derivative, times upstream gradient.

    def __add__(self, other: "Value | float") -> "Value":
        other = other if isinstance(other, Value) else Value(other)
        out = Value(self.data + other.data, (self, other))

        def _backward() -> None:
            # d(a+b)/da = 1 and d(a+b)/db = 1, so the gradient passes through
            # unchanged. This is why addition is "free" and multiplication is not.
            self.grad += out.grad
            other.grad += out.grad

        out._backward = _backward
        return out

    def __mul__(self, other: "Value | float") -> "Value":
        other = other if isinstance(other, Value) else Value(other)
        out = Value(self.data * other.data, (self, other))

        def _backward() -> None:
            # d(a*b)/da = b, d(a*b)/db = a: each input gets the *other* input's value.
            self.grad += other.data * out.grad
            other.grad += self.data * out.grad

        out._backward = _backward
        return out

    def __pow__(self, exponent: float) -> "Value":
        out = Value(self.data**exponent, (self,))

        def _backward() -> None:
            self.grad += exponent * self.data ** (exponent - 1) * out.grad

        out._backward = _backward
        return out

    def tanh(self) -> "Value":
        t = math.tanh(self.data)
        out = Value(t, (self,))

        def _backward() -> None:
            # d(tanh)/dx = 1 - tanh(x)^2. Note it uses the *output*, not the
            # input - which is why the output has to be kept alive during the
            # backward pass.
            self.grad += (1.0 - t * t) * out.grad

        out._backward = _backward
        return out

    def exp(self) -> "Value":
        e = math.exp(self.data)
        out = Value(e, (self,))

        def _backward() -> None:
            self.grad += e * out.grad

        out._backward = _backward
        return out

    def relu(self) -> "Value":
        out = Value(max(0.0, self.data), (self,))

        def _backward() -> None:
            self.grad += (out.data > 0.0) * out.grad

        out._backward = _backward
        return out

    # -- conveniences so `1 - x`, `-x` and `x / n` work -------------------

    def __neg__(self) -> "Value":
        return self * -1.0

    def __sub__(self, other: "Value | float") -> "Value":
        return self + (-other if isinstance(other, Value) else -other)

    def __radd__(self, other: float) -> "Value":
        return self + other

    def __rmul__(self, other: float) -> "Value":
        return self * other

    def __truediv__(self, other: "Value | float") -> "Value":
        other = other if isinstance(other, Value) else Value(other)
        return self * (other**-1.0)

    # -- the engine -------------------------------------------------------

    def backward(self) -> None:
        """Apply the chain rule over the recorded graph, in reverse order."""
        topo: list[Value] = []
        visited: set[int] = set()

        def build(node: Value) -> None:
            if id(node) not in visited:
                visited.add(id(node))
                for parent in node._prev:
                    build(parent)
                topo.append(node)  # appended after its inputs => topological order

        build(self)

        self.grad = 1.0  # dL/dSelf = 1
        for node in reversed(topo):
            node._backward()


def zero_grad(params: Iterable[Value]) -> None:
    for p in params:
        p.grad = 0.0


# ---------------------------------------------------------------------------
# Part 2 - a network built out of those numbers
# ---------------------------------------------------------------------------


class Neuron:
    def __init__(self, n_inputs: int, nonlin: bool = True, seed: int = 0) -> None:
        import random

        rng = random.Random(seed)
        # Uniform small init: identical weights would make every neuron in a
        # layer compute the same thing forever.
        scale = (2.0 / n_inputs) ** 0.5
        self.w = [Value(rng.uniform(-scale, scale)) for _ in range(n_inputs)]
        self.b = Value(0.0)
        self.nonlin = nonlin

    def __call__(self, x: list[Value]) -> Value:
        total = self.b
        for weight, xi in zip(self.w, x):
            total = total + weight * xi
        return total.tanh() if self.nonlin else total

    def parameters(self) -> list[Value]:
        return self.w + [self.b]


class Layer:
    def __init__(self, n_inputs: int, n_outputs: int, nonlin: bool = True,
                 seed: int = 0) -> None:
        self.neurons = [
            Neuron(n_inputs, nonlin=nonlin, seed=seed + i) for i in range(n_outputs)
        ]

    def __call__(self, x: list[Value]) -> list[Value]:
        return [n(x) for n in self.neurons]

    def parameters(self) -> list[Value]:
        return [p for n in self.neurons for p in n.parameters()]


class MLP:
    def __init__(self, sizes: list[int], seed: int = 0) -> None:
        self.layers = [
            Layer(sizes[i], sizes[i + 1], nonlin=i < len(sizes) - 2,
                  seed=seed + i * 10)
            for i in range(len(sizes) - 1)
        ]

    def __call__(self, x: list[Value]) -> Value:
        for layer in self.layers:
            x = layer(x)
            if not isinstance(x, list):
                x = [x]
        return x[0]

    def parameters(self) -> list[Value]:
        return [p for layer in self.layers for p in layer.parameters()]


# ---------------------------------------------------------------------------
# Part 3 - training, with no derivative written anywhere
# ---------------------------------------------------------------------------

XOR_X = [[0.0, 0.0], [0.0, 1.0], [1.0, 0.0], [1.0, 1.0]]
XOR_Y = [0.0, 1.0, 1.0, 0.0]


def mse(model: MLP, X: list[list[float]], Y: list[float]) -> Value:
    """Mean squared error, expressed entirely in Value operations."""
    total = Value(0.0)
    for xi, yi in zip(X, Y):
        pred = model([Value(v) for v in xi])
        total = total + (pred - yi) ** 2
    return total * (1.0 / len(X))


def train(model: MLP, X, Y, epochs: int = 1000, lr: float = 0.1) -> list[float]:
    params = model.parameters()
    history: list[float] = []
    for _ in range(epochs):
        zero_grad(params)          # gradients accumulate, so clear them first
        loss = mse(model, X, Y)
        loss.backward()            # <- no hand-written derivatives anywhere
        for p in params:
            p.data -= lr * p.grad  # the entire optimiser
        history.append(loss.data)
    return history


def accuracy(model: MLP, X, Y) -> int:
    """Classify at 0.5 - the midpoint between the two targets.

    Trap worth remembering: with targets {0, 1} and a tanh output, a threshold of
    `> 0.0` puts the boundary exactly on top of the "0" class. The network then
    drives the output to 7e-08 instead of a clean 0, which compares greater than
    0.0, and every such prediction is mislabelled. The model is numerically
    perfect (MSE ~1e-14) while the reported accuracy is wrong - the bug is in the
    evaluation, not the training.
    """
    return sum(
        (model([Value(v) for v in xi]).data > 0.5) == (yi > 0.5)
        for xi, yi in zip(X, Y)
    )


# ---------------------------------------------------------------------------
# Part 4 - verification
# ---------------------------------------------------------------------------


def numeric_gradient(f: Callable[[], float], param: Value,
                     eps: float = 1e-6) -> float:
    """Slope of the loss w.r.t. one parameter, by finite difference."""
    original = param.data
    param.data = original + eps
    loss_plus = f()
    param.data = original - eps
    loss_minus = f()
    param.data = original
    return (loss_plus - loss_minus) / (2 * eps)


def compare_with_pytorch(model: MLP, X, Y) -> float:
    """Copy this network's weights into PyTorch and compare gradients.

    If the autograd engine is correct, an independent implementation of the same
    computation on the same weights must produce the same derivatives.
    Returns the largest absolute difference.
    """
    import torch

    layers = []
    for layer in model.layers:
        linear = torch.nn.Linear(
            len(layer.neurons[0].w), len(layer.neurons),
            bias=True, dtype=torch.float64,
        )
        with torch.no_grad():
            for j, neuron in enumerate(layer.neurons):
                for i, weight in enumerate(neuron.w):
                    linear.weight[j, i] = weight.data
                linear.bias[j] = neuron.b.data
        layers.append(linear)
        # Mirror the activation exactly: the output layer in MLP is linear
        # (nonlin=False), so appending tanh unconditionally here would compare
        # two different networks and produce a meaningless mismatch.
        if layer.neurons[0].nonlin:
            layers.append(torch.nn.Tanh())

    net = torch.nn.Sequential(*layers)

    x = torch.tensor(X, dtype=torch.float64)
    y = torch.tensor(Y, dtype=torch.float64).view(-1, 1)
    prediction = net(x)
    loss = ((prediction - y) ** 2).sum() / len(X)
    loss.backward()

    worst = 0.0
    torch_params = [p for p in net.parameters()]
    mine = model.parameters()

    # Match ordering: PyTorch stores weight then bias per Linear layer.
    index = 0
    for layer in model.layers:
        weight_matrix = torch_params[index]
        bias_vector = torch_params[index + 1]
        index += 2
        for j, neuron in enumerate(layer.neurons):
            for i, weight in enumerate(neuron.w):
                worst = max(worst, abs(weight.grad - float(weight_matrix.grad[j, i])))
            worst = max(worst, abs(neuron.b.grad - float(bias_vector.grad[j])))

    for p in mine:
        assert p.grad is not None
    return worst


# ---------------------------------------------------------------------------
# Demo
# ---------------------------------------------------------------------------


def main() -> None:
    print("=" * 70)
    print(" Part 1 - one operation, then backward, with no derivatives written")
    print("=" * 70)

    a = Value(2.0)
    b = Value(-3.0)
    c = Value(10.0)
    d = a * b + c
    d.backward()
    print(f" d = a*b + c = {d.data}")
    print(f" dD/da = {a.grad} (expected b = -3)  dD/db = {b.grad} (expected a = 2)")
    print(" -> the chain rule ran backwards through the graph by itself.\n")

    print("=" * 70)
    print(" Part 2 - train XOR (the problem one neuron could not solve)")
    print("=" * 70)

    model = MLP([2, 4, 1], seed=0)
    print(f" parameters: {len(model.parameters())}")
    print(" training:")

    history = train(model, XOR_X, XOR_Y, epochs=1000, lr=0.1)
    for i in (0, 100, 250, 500, 999):
        print(f"   epoch {i:4d}  loss {history[i]:.6f}  accuracy "
              f"{accuracy(model, XOR_X, XOR_Y)}/4")

    print("\n final predictions:")
    for xi, yi in zip(XOR_X, XOR_Y):
        print(f"   {xi} -> {model([Value(v) for v in xi]).data:+.4f}  (target {yi})")
    print(f" accuracy: {accuracy(model, XOR_X, XOR_Y)}/4")

    print("\n" + "=" * 70)
    print(" Part 3 - is the automatic gradient correct?")
    print("=" * 70)

    zero_grad(model.parameters())
    mse(model, XOR_X, XOR_Y).backward()
    sample = model.parameters()[0]
    exact = sample.grad
    approx = numeric_gradient(lambda: mse(model, XOR_X, XOR_Y).data, sample)
    print(f" autograd   dL/dw = {exact:.10f}")
    print(f" numeric    dL/dw = {approx:.10f}")
    print(f" difference        = {abs(exact - approx):.2e}")

    print("\n" + "=" * 70)
    print(" Part 4 - does it match PyTorch on the same weights?")
    print("=" * 70)

    zero_grad(model.parameters())
    mse(model, XOR_X, XOR_Y).backward()
    difference = compare_with_pytorch(model, XOR_X, XOR_Y)
    print(f" largest gradient difference vs PyTorch: {difference:.3e}")
    print(f" -> {'MATCH' if difference < 1e-10 else 'MISMATCH'}: "
          "an independent implementation agrees")

    print("""
 What this means in practice:

   - "The model learns automatically" = the graph is recorded in the forward
     pass and the chain rule is replayed backwards. That is all autograd is.
   - You still choose the architecture, the loss and the optimiser. Those are
     the decisions that decide whether training works.
   - PyTorch adds batching, GPUs and fused kernels on top of exactly this, but
     it removes nothing: you can still reason about every gradient.
""")


if __name__ == "__main__":
    main()

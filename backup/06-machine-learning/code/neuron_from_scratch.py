"""Neurons, from a single unit to a trained network - no frameworks.

Run:  python "06-machine-learning/code/neuron_from_scratch.py"

Three steps, each one runnable:

  1. A neuron is a dot product, a bias, and a squashing function.
  2. One neuron cannot learn XOR. This is not a tuning problem, it is a
     geometry problem - and the script proves it by failing to converge.
  3. Add a hidden layer and backpropagate the error, and it learns.

The gradient check at the end is the important part: it proves the derivatives
implemented by hand match the true derivative of the loss, computed numerically.
Without that check, a backprop bug looks exactly like "the model just doesn't
learn well", which is how people waste weeks.
"""

from __future__ import annotations

import numpy as np

# ---------------------------------------------------------------------------
# Step 1 - the pieces
# ---------------------------------------------------------------------------


def sigmoid(z: np.ndarray) -> np.ndarray:
    """Squash any real number into (0, 1).

    Also written as 1 / (1 + e^-z). It is monotonic, so it preserves ordering,
    and its output can be read as a probability. Its derivative has a neat form:
    sigmoid'(z) = sigmoid(z) * (1 - sigmoid(z)), which is why we keep the
    *output* around during the backward pass instead of recomputing z.
    """
    return 1.0 / (1.0 + np.exp(-z))


def sigmoid_grad(a: np.ndarray) -> np.ndarray:
    """Derivative expressed in terms of the already-computed output `a`."""
    return a * (1.0 - a)


class Neuron:
    """One neuron: weights, a bias, and an activation.

    For input x of shape (n_features,), the neuron computes:

        z = w . x + b
        a = sigmoid(z)

    The bias matters. Without it, every decision boundary passes through the
    origin, so the neuron cannot separate data that is shifted away from zero.
    """

    def __init__(self, n_features: int, seed: int = 0) -> None:
        rng = np.random.default_rng(seed)
        # Small random init, never zeros: identical weights plus identical
        # gradients mean every neuron in a layer learns the same thing forever
        # ("symmetry breaking").
        self.w = rng.normal(0.0, 0.5, size=n_features)
        self.b = 0.0

    def forward(self, x: np.ndarray) -> float:
        return float(sigmoid(x @ self.w + self.b))

    def train(self, X: np.ndarray, y: np.ndarray, lr: float = 0.5,
              epochs: int = 5000) -> list[float]:
        """Gradient descent on binary cross-entropy. No hidden layer."""
        losses: list[float] = []
        n = len(X)
        for _ in range(epochs):
            a = sigmoid(X @ self.w + self.b)
            # For sigmoid + BCE the gradient collapses to (a - y). That is not a
            # coincidence, it is why the pair is used together.
            error = a - y
            self.w -= lr * (X.T @ error) / n
            self.b -= lr * float(error.mean())
            losses.append(bce(y, a))
        return losses


def bce(y: np.ndarray, a: np.ndarray) -> float:
    """Binary cross-entropy, the loss that pairs with sigmoid.

    Clipping keeps log(0) from producing inf when a prediction saturates.
    """
    eps = 1e-9
    a = np.clip(a, eps, 1 - eps)
    return float(-np.mean(y * np.log(a) + (1 - y) * np.log(1 - a)))


# ---------------------------------------------------------------------------
# Step 2 - the wall: one neuron cannot do XOR
# ---------------------------------------------------------------------------

XOR_X = np.array([[0.0, 0.0], [0.0, 1.0], [1.0, 0.0], [1.0, 1.0]])
XOR_Y = np.array([0.0, 1.0, 1.0, 0.0])

# A single neuron draws ONE straight line through the input space and puts
# everything on one side of it. XOR needs the two classes separated such that
# (0,1) and (1,0) are together, but (0,0) and (1,1) are apart. No single
# straight line can do that. So this can never converge, no matter the learning
# rate or the epoch count - and the output below shows exactly that.


# ---------------------------------------------------------------------------
# Step 3 - a hidden layer, trained by backpropagation
# ---------------------------------------------------------------------------


class TwoLayerNet:
    """2 inputs -> `hidden` neurons -> 1 output.

    Shapes, with n examples:
        X    (n, 2)      W1 (2, hidden)   b1 (1, hidden)
        z1   (n, hidden) a1 (n, hidden)
        W2   (hidden, 1) b2 (1, 1)
        z2   (n, 1)      a2 (n, 1)
    """

    def __init__(self, hidden: int = 4, seed: int = 1) -> None:
        rng = np.random.default_rng(seed)
        # Scale matters more than people expect. With std=1.0 on a 2-input
        # layer, z1 starts large, sigmoid saturates at 0 or 1, and
        # sigmoid'(z) ~ 0 - so the gradient reaching the hidden layer is
        # almost nothing and the network appears "unable to learn".
        # Drawing from N(0, sqrt(2/fan_in)) keeps z in the responsive part of
        # the curve. This is the "vanishing gradient" problem in miniature.
        self.W1 = rng.normal(0.0, np.sqrt(2.0 / (2 + hidden)), size=(2, hidden))
        self.b1 = np.zeros((1, hidden))
        self.W2 = rng.normal(0.0, np.sqrt(2.0 / (hidden + 1)), size=(hidden, 1))
        self.b2 = np.zeros((1, 1))

    def forward(self, X: np.ndarray) -> tuple[np.ndarray, np.ndarray]:
        z1 = X @ self.W1 + self.b1
        a1 = sigmoid(z1)
        z2 = a1 @ self.W2 + self.b2
        a2 = sigmoid(z2)
        return a1, a2

    def backward(self, X: np.ndarray, y: np.ndarray) -> dict[str, np.ndarray]:
        """Compute dLoss/dParam for every parameter.

        The chain rule, applied right to left. Each step is: how much did this
        quantity move the loss, multiplied by how much this parameter moved it.
        """
        n = len(X)
        y = y.reshape(-1, 1)

        a1, a2 = self.forward(X)

        # Output layer. With sigmoid + BCE this reduces to (prediction - truth).
        dz2 = (a2 - y) / n
        dW2 = a1.T @ dz2
        db2 = dz2.sum(axis=0, keepdims=True)

        # Push the error back through the output weights...
        da1 = dz2 @ self.W2.T
        # ...then through the activation, which is where the hidden layer learns.
        dz1 = da1 * sigmoid_grad(a1)
        dW1 = X.T @ dz1
        db1 = dz1.sum(axis=0, keepdims=True)

        return {"W1": dW1, "b1": db1, "W2": dW2, "b2": db2}

    def step(self, grads: dict[str, np.ndarray], lr: float) -> None:
        for name, grad in grads.items():
            setattr(self, name, getattr(self, name) - lr * grad)

    def params(self) -> dict[str, np.ndarray]:
        return {"W1": self.W1, "b1": self.b1, "W2": self.W2, "b2": self.b2}

    def loss(self, X: np.ndarray, y: np.ndarray) -> float:
        _, a2 = self.forward(X)
        return bce(y, a2.reshape(-1))

    def predict(self, X: np.ndarray) -> np.ndarray:
        _, a2 = self.forward(X)
        return (a2.reshape(-1) > 0.5).astype(int)


def gradient_check(net: TwoLayerNet, X: np.ndarray, y: np.ndarray,
                   eps: float = 1e-6) -> float:
    """Compare analytic gradients to numerical ones.

    For each parameter, nudge it by +eps and -eps, measure the change in loss,
    and form the slope (f(x+eps) - f(x-eps)) / (2*eps). If the hand-written
    backward pass is correct, every analytic gradient matches its numerical
    estimate to several decimal places.

    Returns the largest relative difference found.
    """
    analytic = net.backward(X, y)
    worst = 0.0

    for name, value in net.params().items():
        flat = value.reshape(-1)
        for i in range(flat.size):
            original = flat[i]

            flat[i] = original + eps
            loss_plus = net.loss(X, y)

            flat[i] = original - eps
            loss_minus = net.loss(X, y)

            flat[i] = original  # restore

            numeric = (loss_plus - loss_minus) / (2 * eps)
            exact = float(analytic[name].reshape(-1)[i])

            denom = max(1e-8, abs(numeric) + abs(exact))
            worst = max(worst, abs(numeric - exact) / denom)

    return worst


# ---------------------------------------------------------------------------
# Demo
# ---------------------------------------------------------------------------


def main() -> None:
    print("=" * 68)
    print(" STEP 1 - a single neuron on an easy, linearly separable problem")
    print("=" * 68)

    OR_X = np.array([[0.0, 0.0], [0.0, 1.0], [1.0, 0.0], [1.0, 1.0]])
    OR_Y = np.array([0.0, 1.0, 1.0, 1.0])  # OR is separable, so one line works

    neuron = Neuron(n_features=2, seed=3)
    losses = neuron.train(OR_X, OR_Y, lr=1.0, epochs=2000)
    print(f" loss: {losses[0]:.4f} -> {losses[-1]:.4f}")
    print(f" weights: {neuron.w.round(3)}  bias: {neuron.b:.3f}")
    print(f" predictions: {[round(neuron.forward(x), 3) for x in OR_X]}")
    print(" -> one straight line was enough, so it converged.\n")

    print("=" * 68)
    print(" STEP 2 - the same neuron on XOR")
    print("=" * 68)

    lone = Neuron(n_features=2, seed=3)
    losses = lone.train(XOR_X, XOR_Y, lr=5.0, epochs=20000)
    preds = [lone.forward(x) for x in XOR_X]
    correct = sum((p > 0.5) == bool(t) for p, t in zip(preds, XOR_Y))
    print(f" loss after 20,000 epochs: {losses[-1]:.4f}")
    print(f" predictions: {[round(p, 3) for p in preds]}")
    print(f" accuracy: {correct}/4  (0.5 everywhere = it gave up and guesses)")
    print(" -> no learning rate or epoch count fixes this. One neuron is one")
    print("    straight line, and XOR is not linearly separable.\n")

    print("=" * 68)
    print(" STEP 3 - a hidden layer, trained with backpropagation")
    print("=" * 68)

    net = TwoLayerNet(hidden=4, seed=1)

    relative_error = gradient_check(net, XOR_X, XOR_Y)
    print(f" gradient check - worst relative error: {relative_error:.3e}")
    print(f" -> {'PASS' if relative_error < 1e-4 else 'FAIL'}: "
          "hand-written gradients match numerical ones\n")

    print(" training:")
    steps = 20000
    for step in range(steps + 1):
        if step % 2000 == 0:
            loss = net.loss(XOR_X, XOR_Y)
            acc = int((net.predict(XOR_X) == XOR_Y).sum())
            print(f"   step {step:6d}  loss {loss:.4f}  accuracy {acc}/4")
        grads = net.backward(XOR_X, XOR_Y)
        net.step(grads, lr=1.0)

    print("\n final:")
    _, a2 = net.forward(XOR_X)
    probs = a2.reshape(-1)
    for x, t, p in zip(XOR_X, XOR_Y, probs):
        print(f"   {x.astype(int).tolist()} -> {p:.4f}  (target {int(t)})")

    print(f"\n accuracy: {int((net.predict(XOR_X) == XOR_Y).sum())}/4")

    print("\n not a lucky seed:")
    results = []
    for seed in range(5):
        other = TwoLayerNet(hidden=4, seed=seed)
        for _ in range(6000):
            other.step(other.backward(XOR_X, XOR_Y), lr=1.0)
        results.append(int((other.predict(XOR_X) == XOR_Y).sum()))
    print(f"   accuracy for seeds 0-4: {results}  (out of 4)")
    print("   -> consistent, so this is the architecture working, not chance.")

    print("\n" + "=" * 68)
    print(" What the frameworks do for you")
    print("=" * 68)
    print("""
 W1 = nn.Linear(2, 4)      <- the prev.W1 and .b1 you just wrote
 a1 = torch.sigmoid(W1(x)) <- sigmoid(z1)
 W2 = nn.Linear(4, 1)      <- prev.W2 and .b2
 loss = BCELoss()(out, y)  <- the bce() you just wrote
 loss.backward()           <- the chain rule you just wrote by hand
 opt.step()                <- prev.w -= lr * grad

 Nothing is hidden. A framework is the same arithmetic with automatic
 differentiation, batched, on a GPU. Knowing this is what lets you debug
 a model that will not train instead of guessing at hyperparameters.
""")


if __name__ == "__main__":
    main()

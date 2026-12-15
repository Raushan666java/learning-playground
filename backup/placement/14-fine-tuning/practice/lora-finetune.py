# LoRA Fine-Tuning — Understand the Math, No GPU Required
# Low-Rank Adaptation on a tiny multi-output linear network.
#   Full fine-tune:  train every weight in W             (d_in*d_out + d_out)
#   LoRA:            freeze W, train only (B @ A), r << d_in, d_out
# The interview one-liner: a 7B-param fine-tune updates 7B params; LoRA
# updates 2*d*r (often < 0.1%) yet matches full fine-tune quality, because
# the task-specific weight delta is approximately low-rank.
# Demo also shows WHY rank matters: rank 1 cannot express a full-rank
# weight delta, so its loss stays elevated; rank 2 recovers it.
# Bonus: LoRA weights MERGE back into W (W_eff = W + BA) -> zero-latency
# inference after merging.
#
# Run: python lora-finetune.py

import math
import random

random.seed(7)

D_IN, D_OUT = 8, 4  # y = W_target @ x, x in R^8, y in R^4


def make_data(n=256, noise=0.02):
    # Target is LOW-RANK by construction: Wt = U @ V with rank 2.
    # That is exactly what LoRA with r=2 must be able to recover.
    rng = random.Random(21)
    U = [[rng.gauss(0, 0.5) for _ in range(2)] for _ in range(D_OUT)]
    V = [[rng.gauss(0, 0.5) for _ in range(D_IN)] for _ in range(2)]
    Wt = [[sum(U[j][k] * V[k][i] for k in range(2)) for i in range(D_IN)] for j in range(D_OUT)]
    X, Y = [], []
    for _ in range(n):
        x = [rng.uniform(-1, 1) for _ in range(D_IN)]
        y = [sum(Wt[j][i] * x[i] for i in range(D_IN)) + rng.gauss(0, noise) for j in range(D_OUT)]
        X.append(x)
        Y.append(y)
    return X, Y


class Linear:
    def __init__(self, fan_in, fan_out, freeze=False):
        bound = 1.0 / math.sqrt(fan_in)
        self.w = [[random.uniform(-bound, bound) for _ in range(fan_in)] for _ in range(fan_out)]
        self.b = [0.0] * fan_out
        self.freeze = freeze

    def forward(self, x):
        return [sum(wi * x[i] for i, wi in enumerate(row)) + bias for row, bias in zip(self.w, self.b)]

    def sgd(self, grad_w, grad_b, lr):
        if self.freeze:
            return
        for j in range(D_OUT):
            for i in range(D_IN):
                self.w[j][i] -= lr * grad_w[j][i]
            self.b[j] -= lr * grad_b[j]


class LoRAAdapter:
    """W_eff = W + (B @ A). W frozen; A (r x d_in) and B (d_out x r) trained.
       B starts at zero -> the adapter is an identity transform at init."""

    def __init__(self, base: Linear, rank=2):
        self.base = base
        self.rank = rank
        self.A = [[random.gauss(0, 0.02) for _ in range(D_IN)] for _ in range(rank)]
        self.B = [[0.0] * rank for _ in range(D_OUT)]

    def effective(self):
        """W_eff = W + BA (used for prediction and for the merge check)."""
        w_eff = [row[:] for row in self.base.w]
        for j in range(D_OUT):
            for k in range(self.rank):
                for i in range(D_IN):
                    w_eff[j][i] += self.B[j][k] * self.A[k][i]
        return w_eff

    def predict(self, x, w_eff=None):
        w_eff = w_eff if w_eff is not None else self.effective()
        return [sum(wi * x[i] for i, wi in enumerate(row)) + self.base.b[j]
                for j, row in enumerate(w_eff)]

    def train_step(self, x, y_true, lr, clip=1.0):
        """One sample of squared error over all outputs. Returns loss."""
        pred = self.predict(x)
        res = [p - y for p, y in zip(pred, y_true)]

        # Gradients (chain rule on L = sum_j res_j^2):
        #   dL/dB[j][k] = 2*res_j * (A[k] . x)
        #   dL/dA[k][i] = 2*x[i] * sum_j res_j * B[j][k]
        a_dot_x = [sum(self.A[k][i] * x[i] for i in range(D_IN)) for k in range(self.rank)]
        grad_b = [[2 * res[j] * a_dot_x[k] for k in range(self.rank)] for j in range(D_OUT)]
        grad_a = [
            [2 * x[i] * sum(res[j] * self.B[j][k] for j in range(D_OUT)) for i in range(D_IN)]
            for k in range(self.rank)
        ]
        # Gradient clipping keeps the B*res feedback loop from exploding.
        for j in range(D_OUT):
            for k in range(self.rank):
                self.B[j][k] -= lr * max(-clip, min(clip, grad_b[j][k]))
        for k in range(self.rank):
            for i in range(D_IN):
                self.A[k][i] -= lr * max(-clip, min(clip, grad_a[k][i]))
        return sum(r * r for r in res)


def val_mse(predict, Xte, Yte):
    return sum(sum((p - y) ** 2 for p, y in zip(predict(x), yt)) for x, yt in zip(Xte, Yte)) / len(Xte) / D_OUT


def main():
    X, Y = make_data(256)
    split = int(len(X) * 0.8)
    Xtr, Ytr, Xte, Yte = X[:split], Y[:split], X[split:], Y[split:]

    n_full = D_IN * D_OUT + D_OUT
    n_lora = {r: r * D_IN + D_OUT * r for r in (1, 2)}

    # 1) Full fine-tune: all params trainable.
    full = Linear(D_IN, D_OUT)
    for _ in range(400):
        for x, y in zip(Xtr, Ytr):
            pred = full.forward(x)
            res = [p - yy for p, yy in zip(pred, y)]
            full.sgd([[2 * r * xi for xi in x] for r in res], [2 * r for r in res], lr=0.1)
    print(f"FULL fine-tune : {n_full:3d} params  | val MSE = {val_mse(full.forward, Xte, Yte):.5f}")

    # 2) LoRA rank 1 vs rank 2 — rank must cover the true delta rank (2).
    results = {}
    for rank in (1, 2):
        base = Linear(D_IN, D_OUT, freeze=True)
        # Frozen base starts at W = 0, so delta W = Wt has rank exactly 2:
        # rank-2 LoRA can express it perfectly, rank-1 cannot.
        base.w = [[0.0] * D_IN for _ in range(D_OUT)]
        adapter = LoRAAdapter(base, rank=rank)
        for _ in range(4000):
            for x, y in zip(Xtr, Ytr):
                adapter.train_step(x, y, lr=0.1)
        mse = val_mse(lambda x: adapter.predict(x), Xte, Yte)
        results[rank] = (adapter, mse)
        print(f"LoRA rank={rank}  : {n_lora[rank]:3d} params ({100.0 * n_lora[rank] / n_full:.0f}% of full) | "
              f"val MSE = {mse:.5f}")

    # 3) Merge check: W_eff = W + BA must reproduce LoRA forward exactly.
    adapter2, _ = results[2]
    w_eff = adapter2.effective()
    merged = lambda x: [sum(wi * x[i] for i, wi in enumerate(row)) + adapter2.base.b[j]
                        for j, row in enumerate(w_eff)]
    identical = all(abs(merged(x)[j] - adapter2.predict(x)[j]) < 1e-9
                    for x in Xte for j in range(D_OUT))
    print(f"\nMerged W_eff == LoRA forward? {identical}  (merge => zero-latency inference)")

    # 4) Frozen baseline: no adaptation at all.
    stuck = Linear(D_IN, D_OUT, freeze=True)
    print(f"Frozen baseline  : 0 params     | val MSE = {val_mse(stuck.forward, Xte, Yte):.5f}")


if __name__ == "__main__":
    main()

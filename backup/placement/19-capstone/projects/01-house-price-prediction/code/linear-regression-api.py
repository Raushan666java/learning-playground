"""
House Price Prediction API - linear regression from scratch (stdlib only).

Run:       python linear-regression-api.py --no-serve
Serve:     python linear-regression-api.py --port 8787
Test:      python -m unittest discover -s tests -v

Implements synthetic data generation, train/test split, feature scaling,
gradient descent and closed-form (normal equation) linear regression,
RMSE evaluation, and a threaded JSON API over http.server.
"""

import argparse
import json
import math
import random
from http.server import BaseHTTPRequestHandler, ThreadingHTTPServer
from urllib.parse import parse_qs, urlsplit

FEATURE_NAMES = ["size_sqft", "bedrooms", "bathrooms", "age_years", "location_score"]
TRUE_WEIGHTS = [250.0, 15000.0, 12000.0, -800.0, 25000.0]
TRUE_INTERCEPT = 50000.0
NOISE_STD = 20000.0


# ---------------------------------------------------------------- data


def generate_housing_data(n=1000, seed=42):
    """Generate a deterministic synthetic housing dataset (features, prices)."""
    rng = random.Random(seed)
    x = []
    for _ in range(n):
        x.append([
            rng.uniform(600.0, 4000.0),
            float(rng.randint(1, 5)),
            float(rng.randint(1, 4)),
            float(rng.randint(0, 60)),
            rng.uniform(0.0, 10.0),
        ])
    y = []
    for row in x:
        raw = TRUE_INTERCEPT + sum(w * v for w, v in zip(TRUE_WEIGHTS, row))
        y.append(raw + rng.gauss(0.0, NOISE_STD))
    return x, y


def train_test_split(x, y, test_size=0.2, seed=42):
    """Split rows into train and test sets (deterministic shuffle)."""
    if not 0.0 < test_size < 1.0:
        raise ValueError("test_size must be between 0 and 1")
    rng = random.Random(seed)
    indices = list(range(len(x)))
    rng.shuffle(indices)
    cut = int(len(indices) * (1.0 - test_size))
    train_idx, test_idx = indices[:cut], indices[cut:]
    x_train = [x[i] for i in train_idx]
    y_train = [y[i] for i in train_idx]
    x_test = [x[i] for i in test_idx]
    y_test = [y[i] for i in test_idx]
    return x_train, y_train, x_test, y_test


def standardize(x, means=None, stds=None):
    """Standardize columns to zero mean, unit variance. Returns scaled rows, means, stds."""
    columns = list(zip(*x))
    if means is None:
        means = [sum(col) / len(col) for col in columns]
    if stds is None:
        stds = []
        for col_index, col in enumerate(columns):
            variance = sum((v - means[col_index]) ** 2 for v in col)
            stds.append(math.sqrt(variance / max(len(col) - 1, 1)))
    scaled = []
    for row in x:
        scaled.append([
            (v - m) / s if s > 1e-12 else 0.0
            for v, m, s in zip(row, means, stds)
        ])
    return scaled, means, stds


# ---------------------------------------------------------------- model


def add_bias(x):
    """Prepend a constant 1.0 column so the first weight is the intercept."""
    return [[1.0] + list(row) for row in x]


def fit_gradient_descent(x, y, learning_rate=0.1, epochs=2000, tolerance=1e-9):
    """Fit linear regression with batch gradient descent. Returns weights, loss history."""
    x_b = add_bias(x)
    n, d = len(x_b), len(x_b[0])
    weights = [0.0] * d
    loss_history = []
    for _ in range(epochs):
        residuals = []
        for i in range(n):
            prediction = sum(w * v for w, v in zip(weights, x_b[i]))
            residuals.append(prediction - y[i])
        gradient = [0.0] * d
        for j in range(d):
            gradient[j] = (2.0 / n) * sum(residuals[i] * x_b[i][j] for i in range(n))
        for j in range(d):
            weights[j] -= learning_rate * gradient[j]
        mse = sum(r * r for r in residuals) / n
        loss_history.append(mse)
        if len(loss_history) > 1 and abs(loss_history[-2] - mse) < tolerance:
            break
    return weights, loss_history


def _solve_system(matrix, vector):
    """Solve matrix * w = vector with Gauss-Jordan elimination (with pivoting)."""
    n = len(matrix)
    augmented = [row[:] + [vector[i]] for i, row in enumerate(matrix)]
    for col in range(n):
        pivot = max(range(col, n), key=lambda r: abs(augmented[r][col]))
        if abs(augmented[pivot][col]) < 1e-12:
            raise ValueError("Singular matrix in normal equation")
        augmented[col], augmented[pivot] = augmented[pivot], augmented[col]
        scale = augmented[col][col]
        for j in range(n + 1):
            augmented[col][j] /= scale
        for r in range(n):
            if r == col:
                continue
            factor = augmented[r][col]
            for j in range(col, n + 1):
                augmented[r][j] -= factor * augmented[col][j]
    return [augmented[i][n] for i in range(n)]


def fit_closed_form(x, y):
    """Fit linear regression with the normal equation w = (X^T X)^-1 X^T y."""
    x_b = add_bias(x)
    n, d = len(x_b), len(x_b[0])
    xtx = [[0.0] * d for _ in range(d)]
    xty = [0.0] * d
    for row, target in zip(x_b, y):
        for i in range(d):
            xty[i] += row[i] * target
            for j in range(d):
                xtx[i][j] += row[i] * row[j]
    return _solve_system(xtx, xty)


def predict(x, weights):
    """Predict targets for feature rows using weights (first weight is the intercept)."""
    return [sum(w * v for w, v in zip(weights, [1.0] + list(row))) for row in x]


def rmse(y_true, y_pred):
    """Root mean squared error between true and predicted targets."""
    if len(y_true) != len(y_pred):
        raise ValueError("length mismatch between targets and predictions")
    return math.sqrt(sum((a - b) ** 2 for a, b in zip(y_true, y_pred)) / len(y_true))


# ---------------------------------------------------------------- API


class ModelState:
    """Trained model artifacts shared with the HTTP layer."""

    def __init__(self, weights, means, stds, feature_names, samples):
        self.weights = weights
        self.means = means
        self.stds = stds
        self.feature_names = feature_names
        self.samples = samples
        self.ready = True

    def predict(self, features):
        scaled = [
            (v - m) / s if s > 1e-12 else 0.0
            for v, m, s in zip(features, self.means, self.stds)
        ]
        return sum(w * v for w, v in zip(self.weights, [1.0] + scaled))


def parse_features(query):
    """Extract a feature vector from query params (comma list or named params)."""
    if "features" in query:
        raw = query["features"][0].split(",")
        values = []
        for token in raw:
            token = token.strip()
            if not token:
                raise ValueError("empty feature value")
            values.append(float(token))
        if len(values) != len(FEATURE_NAMES):
            raise ValueError("expected %d features, got %d" % (len(FEATURE_NAMES), len(values)))
        return values
    if all(name in query for name in FEATURE_NAMES):
        return [float(query[name][0]) for name in FEATURE_NAMES]
    raise ValueError("provide features=1500,3,2,10,8 or named parameters")


class HousingAPIHandler(BaseHTTPRequestHandler):
    """Minimal JSON API: GET /health and GET /predict."""

    def log_message(self, fmt, *args):
        pass

    def _send_json(self, status, payload):
        body = json.dumps(payload).encode("utf-8")
        self.send_response(status)
        self.send_header("Content-Type", "application/json")
        self.send_header("Content-Length", str(len(body)))
        self.end_headers()
        self.wfile.write(body)

    def do_GET(self):
        parsed = urlsplit(self.path)
        query = parse_qs(parsed.query)
        model = getattr(self.server, "model_state", None)
        if parsed.path == "/health":
            if model is None:
                self._send_json(503, {"status": "error", "message": "model not loaded"})
                return
            self._send_json(200, {
                "status": "ok",
                "model": "linear-regression",
                "ready": model.ready,
                "samples": model.samples,
                "features": model.feature_names,
            })
            return
        if parsed.path == "/predict":
            if model is None:
                self._send_json(503, {"status": "error", "message": "model not loaded"})
                return
            try:
                features = parse_features(query)
                prediction = model.predict(features)
            except ValueError as exc:
                self._send_json(400, {"status": "error", "message": str(exc)})
                return
            self._send_json(200, {
                "status": "ok",
                "prediction": round(prediction, 2),
                "features": dict(zip(model.feature_names, features)),
            })
            return
        self._send_json(404, {"status": "error", "message": "not found: use /health or /predict"})


class ModelServer(ThreadingHTTPServer):
    """Threaded HTTP server that carries the trained model state."""

    def __init__(self, addr, handler, model_state):
        super().__init__(addr, handler)
        self.model_state = model_state


# ---------------------------------------------------------------- CLI


def main():
    parser = argparse.ArgumentParser(description="House price linear regression API (stdlib only)")
    parser.add_argument("--n", type=int, default=1000, help="number of synthetic samples")
    parser.add_argument("--seed", type=int, default=42, help="random seed")
    parser.add_argument("--test-size", type=float, default=0.2, help="test split ratio")
    parser.add_argument("--epochs", type=int, default=2000, help="gradient descent epochs")
    parser.add_argument("--learning-rate", type=float, default=0.1, help="gradient descent learning rate")
    parser.add_argument("--host", default="127.0.0.1", help="bind address")
    parser.add_argument("--port", type=int, default=8787, help="bind port")
    parser.add_argument("--no-serve", action="store_true", help="train and evaluate, then exit without serving")
    args = parser.parse_args()

    x, y = generate_housing_data(args.n, args.seed)
    x_train, y_train, x_test, y_test = train_test_split(x, y, args.test_size, args.seed)
    x_train_s, means, stds = standardize(x_train)
    x_test_s, _, _ = standardize(x_test, means, stds)

    weights_cf = fit_closed_form(x_train_s, y_train)
    weights_gd, loss_history = fit_gradient_descent(x_train_s, y_train, args.learning_rate, args.epochs)

    rmse_cf = rmse(y_test, predict(x_test_s, weights_cf))
    rmse_gd = rmse(y_test, predict(x_test_s, weights_gd))

    print("=" * 62)
    print("House Price Linear Regression (stdlib only)")
    print("=" * 62)
    print("Dataset: %d samples, %d features, seed=%d" % (args.n, len(FEATURE_NAMES), args.seed))
    print("Train samples: %d | Test samples: %d" % (len(x_train), len(x_test)))
    print("Closed form  RMSE: %.2f" % rmse_cf)
    print("Gradient     RMSE: %.2f" % rmse_gd)
    print("GD: %d epochs run, final MSE %.4f" % (len(loss_history), loss_history[-1]))
    print("Intercept: %.2f" % weights_cf[0])
    print("Feature weights: %s" % [round(w, 2) for w in weights_cf[1:]])
    print("Noise floor: %.0f (RMSE near this means signal recovered, no overfit)" % NOISE_STD)

    if args.no_serve:
        print("Serving skipped (--no-serve).")
        return

    model_state = ModelState(weights_cf, means, stds, FEATURE_NAMES, args.n)
    server = ModelServer((args.host, args.port), HousingAPIHandler, model_state)
    print("Serving on http://%s:%d  (GET /health, GET /predict)" % (args.host, args.port))
    print("Try:  curl \"http://%s:%d/predict?features=1500,3,2,10,8\"" % (args.host, args.port))
    try:
        server.serve_forever()
    except KeyboardInterrupt:
        print("\nShutting down.")
        server.server_close()


if __name__ == "__main__":
    main()

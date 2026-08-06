# MLflow Experiment Tracking — runs everywhere
# If `mlflow` is installed (pip install mlflow) this uses the real thing
# and you can open the UI:  mlflow ui
# Otherwise a zero-dependency `ExperimentLogger` with the same API
# (start_run / log_param / log_metric / log_artifact) writes to ./mlruns-lite
# as JSONL + an artifacts folder, so the workflow is identical and the
# interview answer ("I track params, metrics and artifacts per run") holds.
#
# Run: python mlflow-tracking.py

import json
import os
import random
import time

try:
    import mlflow
    REAL_MLFLOW = True
except ImportError:
    REAL_MLFLOW = False


class ExperimentLogger:
    """Minimal MLflow-shaped logger (falls back when mlflow is absent)."""

    def __init__(self, experiment_name="demo"):
        os.makedirs("mlruns-lite", exist_ok=True)
        self.file = os.path.join("mlruns-lite", f"{experiment_name}-{time.strftime('%Y%m%d')}.jsonl")
        self.run_id = None

    def start_run(self):
        # Microseconds in the id keep runs in the same second distinct.
        self.run_id = time.strftime("run-%H%M%S") + f"-{random.randint(100, 999)}" + f"-{int(time.time() * 1e6) % 1000}"
        self._log({"event": "start", "run_id": self.run_id})

    def log_param(self, key, value):
        self._log({"event": "param", "run_id": self.run_id, "key": key, "value": value})

    def log_metric(self, key, value, step=None):
        self._log({"event": "metric", "run_id": self.run_id, "key": key, "value": value, "step": step})

    def log_artifact(self, path):
        self._log({"event": "artifact", "run_id": self.run_id, "path": path})

    def _log(self, record):
        with open(self.file, "a", encoding="utf-8") as fh:
            fh.write(json.dumps(record) + "\n")

    @staticmethod
    def summary(path=None):
        """Read a JSONL run log into a tidy per-run dict."""
        rows = []
        for line in open(path or os.path.join("mlruns-lite", os.listdir("mlruns-lite")[0]), encoding="utf-8"):
            rows.append(json.loads(line))
        runs = {}
        for r in rows:
            runs.setdefault(r["run_id"], {"params": {}, "metrics": {}})
            if r["event"] == "param":
                runs[r["run_id"]]["params"][r["key"]] = r["value"]
            elif r["event"] == "metric":
                runs[r["run_id"]]["metrics"].setdefault(r["key"], []).append(r["value"])
        return runs


def train_linear_regression(lr, epochs, batch_size=16):
    """Tiny SGD linear regression so the demo is fully self-contained."""
    random.seed(11)
    X = [[random.uniform(-1, 1), random.uniform(-1, 1)] for _ in range(200)]
    Y = [2 * x[0] - 3 * x[1] + 1 + random.gauss(0, 0.5) for x in X]  # noise -> realistic mse
    w, b = [0.0, 0.0], 0.0
    loss = None
    for epoch in range(epochs):
        total = 0.0
        for i in range(0, len(X), batch_size):
            grad_w = [0.0, 0.0]
            grad_b = 0.0
            for x, y in zip(X[i:i + batch_size], Y[i:i + batch_size]):
                pred = w[0] * x[0] + w[1] * x[1] + b
                res = pred - y
                total += res * res
                grad_w[0] += 2 * res * x[0]
                grad_w[1] += 2 * res * x[1]
                grad_b += 2 * res
            w[0] -= lr * grad_w[0] / batch_size
            w[1] -= lr * grad_w[1] / batch_size
            b -= lr * grad_b / batch_size
        if epoch == epochs - 1:
            loss = total / len(X)
    return {"loss": loss, "w": w, "b": b}


def main():
    grid = [{"lr": 0.1, "epochs": 40}, {"lr": 0.5, "epochs": 40}, {"lr": 0.01, "epochs": 120}]

    if REAL_MLFLOW:
        mlflow.set_experiment("demo-grid")
        for hp in grid:
            with mlflow.start_run():
                mlflow.log_params(hp)
                result = train_linear_regression(hp["lr"], hp["epochs"])
                mlflow.log_metric("mse", result["loss"])
                with open("artifact-model.json", "w") as fh:
                    json.dump({"w": result["w"], "b": result["b"]}, fh)
                mlflow.log_artifact("artifact-model.json")
        print("Real MLflow: 3 runs logged. Open UI with:  mlflow ui")
    else:
        logger = ExperimentLogger("demo-grid")
        for hp in grid:
            logger.start_run()
            logger.log_param("lr", hp["lr"])
            logger.log_param("epochs", hp["epochs"])
            result = train_linear_regression(hp["lr"], hp["epochs"])
            logger.log_metric("mse", result["loss"], step=hp["epochs"])
            with open("artifact-model.json", "w") as fh:
                json.dump({"w": result["w"], "b": result["b"]}, fh)
            logger.log_artifact("artifact-model.json")

        runs = ExperimentLogger.summary()
        print("Lite MLflow: 3 runs logged to mlruns-lite/")
        for run_id, data in runs.items():
            print(f"  {run_id}: params={data['params']} mse={data['metrics']['mse'][0]:.5f}")

    print("\nInstall mlflow for the full UI experience:  pip install mlflow")


if __name__ == "__main__":
    main()

# 16 — MLOps & Production (8 chapters)

## MLOps Stack

```
Experiment Tracking → Data Versioning → CI/CD → Model Serving → Monitoring
```

## Tools

| Tool | Purpose |
|------|---------|
| MLflow | Experiment tracking, model registry |
| DVC | Data version control |
| GitHub Actions | CI/CD pipelines |
| BentoML / vLLM | Model serving |
| Prometheus + Grafana | Monitoring |

## Practice

```python
practice/mlflow-tracking.py   # Log experiments with MLflow
practice/data-versioning.py   # DVC pipeline
practice/model-serving.py     # vLLM / BentoML deployment
practice/monitoring.py        # Drift detection
```

## MLflow Pattern

```python
import mlflow

with mlflow.start_run():
    mlflow.log_param("learning_rate", 0.001)
    mlflow.log_metric("accuracy", 0.95)
    mlflow.log_artifact("model.pkl")
```

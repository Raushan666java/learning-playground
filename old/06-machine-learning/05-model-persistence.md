# Model Persistence — Complete Guide

---

## Learning Objectives

- Understand why and how to save ML models
- Master joblib vs pickle vs format trade-offs
- Export models to ONNX for cross-framework portability
- Save full pipelines (preprocessing + model) as a single artifact
- Implement a model registry with naming conventions and metrics storage
- Load a model inside a FastAPI app and serve predictions
- Store and retrieve models from cloud object storage
- Verify model integrity and avoid security pitfalls

---

## 1. Why Save Models?

```
- Avoid retraining every time
- Deploy to production
- Share with others
- Version control and rollback
- Reproducible experiments
```

**Analogy:** A trained model is like a "master recipe." You spend hours perfecting it.
You save the recipe so you can recreate the dish instantly without re-experimenting every
time.

---

## 2. Using Joblib

Joblib is the recommended way to persist scikit-learn models. It is optimized for large
numpy arrays and uses compression when needed.

### Save Model

```python
import joblib

# Save pipeline
joblib.dump(pipeline, 'model_pipeline.pkl')

# Save with compression (level 1-9, higher = smaller but slower)
joblib.dump(pipeline, 'model_pipeline.pkl', compress=3)

# Save with metadata
metadata = {
    'model': pipeline,
    'features': list(X.columns),
    'accuracy': accuracy,
    'version': '1.0.0'
}
joblib.dump(metadata, 'model_with_metadata.pkl')
```

### Load Model

```python
import joblib

# Load pipeline
loaded_pipeline = joblib.load('model_pipeline.pkl')

# Use
predictions = loaded_pipeline.predict(X_new)
```

---

## 3. Using Pickle

Pickle is Python's generic object serialization. Works, but joblib is preferred for
numpy-heavy ML pipelines.

### Save Model

```python
import pickle

# Save
with open('model.pkl', 'wb') as f:
    pickle.dump(pipeline, f)

# Load
with open('model.pkl', 'rb') as f:
    loaded_pipeline = pickle.load(f)
```

### Joblib vs Pickle — Detailed Comparison

```
Feature              | pickle             | joblib
---------------------|--------------------|-------------------------
Numpy arrays         | Generic (slower)   | Optimized (uses np save)
Compression          | None               | Built-in (compress=1-9)
Large array handling | Loads all to RAM   | Memory-mapping possible
File size            | Larger             | Smaller with compression
Speed (100 MB model) | ~4.2 s             | ~1.8 s
Cross-version compat | Same issues        | Same issues
Security             | Arbitrary code exec| Arbitrary code exec

Rule of thumb: use joblib for scikit-learn and any numpy-heavy objects.
Use pickle for small, pure-Python objects or when joblib is unavailable.
```

### Performance Comparison

```python
import time, joblib, pickle, numpy as np
from sklearn.ensemble import RandomForestClassifier

# Train a reasonably sized model
X_dummy = np.random.rand(10_000, 50)
y_dummy = (X_dummy[:, 0] > 0.5).astype(int)
model = RandomForestClassifier(n_estimators=100, random_state=42)
model.fit(X_dummy, y_dummy)

# Benchmark pickle
start = time.time()
with open('bench.pkl', 'wb') as f:
    pickle.dump(model, f)
pkl_write = time.time() - start

# Benchmark joblib
start = time.time()
joblib.dump(model, 'bench_joblib.pkl')
jl_write = time.time() - start

print(f"pickle write:  {pkl_write:.3f}s")
print(f"joblib write:  {jl_write:.3f}s")
```

---

## 4. Model File Lifecycle: Save, Load, Version

### Saving with Timestamp

```python
import joblib
from datetime import datetime

# Save with version
version = datetime.now().strftime("%Y%m%d_%H%M%S")
joblib.dump(pipeline, f'model_v{version}.pkl')

# Keep metadata
metadata = {
    'version': version,
    'accuracy': accuracy,
    'features': list(X.columns),
    'parameters': pipeline.get_params(),
    'model_type': type(pipeline).__name__
}
joblib.dump(metadata, f'metadata_v{version}.json')
```

### Semantic Versioning Convention

Use `model_name_v{major}.{minor}.{patch}.pkl`:

```
churn_v1.0.0.pkl   — first production release
churn_v1.1.0.pkl   — retrained with more data (minor)
churn_v1.1.1.pkl   — bugfix in preprocessing (patch)
churn_v2.0.0.pkl   — new feature set (major)
```

Why semantic versioning for models:
- `major` — incompatible changes (different features, different target encoding)
- `minor` — retrained with more data or tuned hyperparameters (should be backwards
  compatible at API level)
- `patch` — preprocessing bugfix, dependency update, no performance change expected

### Model Registry Pattern

```python
import os, glob, json, hashlib
import joblib
from datetime import datetime

class ModelRegistry:
    def __init__(self, base_path="models"):
        self.base_path = base_path
        os.makedirs(base_path, exist_ok=True)

    def _data_hash(self, X):
        """Hash the training data shape + first/last rows for traceability."""
        raw = f"{X.shape}_{X.iloc[0].values}_{X.iloc[-1].values}"
        return hashlib.md5(raw.encode()).hexdigest()[:12]

    def save(self, name, model, X_train=None, metrics=None, version=None):
        """Save model with metadata, data hash, and optional metrics."""
        if version is None:
            version = datetime.now().strftime("%Y%m%d_%H%M%S")
        stem = f"{name}_v{version}"
        model_path = os.path.join(self.base_path, f"{stem}.pkl")
        meta_path = os.path.join(self.base_path, f"{stem}.json")

        joblib.dump(model, model_path)

        meta = {
            'name': name,
            'version': version,
            'saved_at': datetime.now().isoformat(),
            'model_file': f"{stem}.pkl",
            'model_type': type(model).__name__,
        }
        if X_train is not None:
            meta['data_hash'] = self._data_hash(X_train)
            meta['n_samples'] = len(X_train)
            meta['n_features'] = X_train.shape[1]
        if metrics:
            meta['metrics'] = metrics
        with open(meta_path, 'w') as f:
            json.dump(meta, f, indent=2)
        return version

    def load_latest(self, name):
        """Load the most recent version of a named model."""
        pattern = os.path.join(self.base_path, f"{name}_v*.pkl")
        files = sorted(glob.glob(pattern))
        if not files:
            raise FileNotFoundError(f"No model found for '{name}'")
        return joblib.load(files[-1])

    def load_version(self, name, version):
        """Load a specific version."""
        path = os.path.join(self.base_path, f"{name}_v{version}.pkl")
        if not os.path.exists(path):
            raise FileNotFoundError(f"Model {name}_v{version} not found")
        return joblib.load(path)

    def list_versions(self, name):
        """List all versions of a named model."""
        pattern = os.path.join(self.base_path, f"{name}_v*.pkl")
        return sorted(glob.glob(pattern))

# Usage
registry = ModelRegistry("models/churn")
v = registry.save(
    "churn", pipeline, X_train=X_train,
    metrics={"accuracy": 0.91, "roc_auc": 0.87},
    version="1.0.0"
)
model = registry.load_latest("churn")
```

---

## 5. Saving a Full Pipeline as a Single Artifact

The entire preprocessing + model chain is saved as one file. This guarantees that the
same transformations are applied at inference time.

```python
import joblib
from sklearn.pipeline import Pipeline
from sklearn.compose import ColumnTransformer
from sklearn.preprocessing import StandardScaler, OneHotEncoder
from sklearn.ensemble import GradientBoostingClassifier

# Build pipeline
full_pipeline = Pipeline([
    ('preprocessor', ColumnTransformer([
        ('num', StandardScaler(), ['age', 'income']),
        ('cat', OneHotEncoder(handle_unknown='ignore'), ['department'])
    ])),
    ('model', GradientBoostingClassifier(n_estimators=200))
])

full_pipeline.fit(X_train, y_train)

# Save the ENTIRE pipeline — one file, one artifact
joblib.dump(full_pipeline, 'churn_v1.0.0.pkl', compress=3)

# Later: load and predict — no separate preprocessing step needed
loaded = joblib.load('churn_v1.0.0.pkl')
predictions = loaded.predict(X_new)
```

### Why This Matters

```
Without pipeline persistence:
  1. Save scaler separately -> 'scaler.pkl'
  2. Save model separately -> 'model.pkl'
  3. Remember the exact transform order
  4. Risk of version mismatch or wrong feature order

With pipeline persistence:
  1. Save one file -> 'pipeline.pkl'
  2. Load -> 'pipeline.predict(X_new)'
  3. Preprocessing is guaranteed consistent
```

---

## 6. ONNX Export Basics

ONNX (Open Neural Network Exchange) is a portable model format that decouples your model
from the training framework. Once exported, it can be served by any ONNX Runtime without
the original library.

### Why Portability Matters

```
Training framework    | Serving environment
----------------------|----------------------
scikit-learn 1.3      | FastAPI + onnxruntime (no sklearn needed)
PyTorch 2.1           | ONNX Runtime on edge device
TensorFlow 2.14       | C++ inference server
Any framework         | WebAssembly in browser
```

### Export scikit-learn to ONNX

```python
from skl2onnx import convert_sklearn
from skl2onnx.common.data_types import FloatTensorType
import onnxruntime as ort
import numpy as np

# Assume 'pipeline' is a fitted scikit-learn pipeline
n_features = pipeline[:-1].transform(X_train[:1]).shape[1]

# Convert
initial_type = [('input', FloatTensorType([None, n_features]))]
onnx_model = convert_sklearn(pipeline, initial_types=initial_type)

# Save
with open('model.onnx', 'wb') as f:
    f.write(onnx_model.SerializeToString())

# Load and infer with ONNX Runtime (no sklearn needed at serving)
sess = ort.InferenceSession('model.onnx')
input_name = sess.get_inputs()[0].name

X_test_np = pipeline[:-1].transform(X_test).astype(np.float32)
result = sess.run(None, {input_name: X_test_np})
print("ONNX predictions:", result[0])
```

### Export PyTorch to ONNX

```python
import torch

dummy_input = torch.randn(1, input_dim)
torch.onnx.export(
    model, dummy_input, 'model.onnx',
    input_names=['input'], output_names=['output'],
    dynamic_axes={'input': {0: 'batch'}, 'output': {0: 'batch'}}
)
```

---

## 7. Cloud Storage: Save and Load from S3

For team-scale projects, models live in object storage (S3, GCS, MinIO) rather than local
disk.

### Using boto3

```python
import boto3
import joblib, io

s3 = boto3.client('s3')
bucket = 'my-ml-models'

# Upload
buffer = io.BytesIO()
joblib.dump(pipeline, buffer)
buffer.seek(0)
s3.upload_fileobj(buffer, bucket, 'churn/churn_v1.0.0.pkl')

# Download
buffer = io.BytesIO()
s3.download_fileobj(bucket, 'churn/churn_v1.0.0.pkl', buffer)
buffer.seek(0)
loaded_pipeline = joblib.load(buffer)
```

### Using s3fs (pandas-style API)

```python
import s3fs
import joblib

fs = s3fs.S3FileSystem(anon=False)

# Save directly to S3
with fs.open('s3://my-ml-models/churn/churn_v1.0.0.pkl', 'wb') as f:
    joblib.dump(pipeline, f)

# Load directly from S3
with fs.open('s3://my-ml-models/churn/churn_v1.0.0.pkl', 'rb') as f:
    loaded_pipeline = joblib.load(f)
```

### Naming Convention for S3

```
s3://my-ml-models/
  churn/
    churn_v1.0.0.pkl
    churn_v1.0.0.json        # metrics, data_hash, features
    churn_v1.1.0.pkl
    churn_v1.1.0.json
  lead_scoring/
    lead_scoring_v2.0.0.pkl
    lead_scoring_v2.0.0.json
```

---

## 8. Serving a Model with FastAPI

### Loading a Pipeline and Serving One Prediction

```python
from fastapi import FastAPI
from pydantic import BaseModel
import joblib

app = FastAPI(title="Churn Prediction API")

# Load model once at startup — this is critical for performance
pipeline = joblib.load('churn_v1.0.0.pkl')

class CustomerFeatures(BaseModel):
    tenure_months: int
    monthly_charges: float
    total_charges: float
    num_support_tickets: int
    contract_type: str
    payment_method: str
    gender: str

class PredictionResponse(BaseModel):
    churn_probability: float
    will_churn: bool

@app.post("/predict", response_model=PredictionResponse)
def predict(customer: CustomerFeatures):
    import pandas as pd
    features_df = pd.DataFrame([customer.model_dump()])

    prob = pipeline.predict_proba(features_df)[0][1]
    return PredictionResponse(
        churn_probability=round(float(prob), 4),
        will_churn=bool(prob > 0.5)
    )

@app.get("/health")
def health():
    return {"status": "ok", "model_version": "1.0.0"}
```

### Key Rules for Model Serving

```
1. Load the model ONCE at module level (not per request)
2. Validate input with Pydantic before calling predict
3. Return confidence scores, not just labels
4. Add a /health endpoint for load balancer checks
5. Log every prediction for monitoring (input hash, output, latency)
```

---

## 9. Security and Integrity

### Verify Checksum Before Loading

```python
import hashlib, joblib

def save_with_checksum(model, path):
    """Save model and compute its SHA-256 checksum."""
    joblib.dump(model, path)
    with open(path, 'rb') as f:
        checksum = hashlib.sha256(f.read()).hexdigest()
    with open(path + '.sha256', 'w') as f:
        f.write(checksum)
    return checksum

def load_with_checksum(path):
    """Load model only if checksum matches."""
    with open(path + '.sha256', 'r') as f:
        expected = f.read().strip()
    with open(path, 'rb') as f:
        actual = hashlib.sha256(f.read()).hexdigest()
    if actual != expected:
        raise ValueError(
            f"Checksum mismatch! File may be corrupted or tampered with. "
            f"Expected {expected}, got {actual}"
        )
    return joblib.load(path)
```

### Do NOT Pickle Untrusted Data

```
Security risks of pickle/joblib:
- pickle.load() can execute arbitrary Python code
- A malicious .pkl file can install malware
- Acceptable: load files you created yourself or from trusted teammates
- Never: load .pkl files from the internet, user uploads, or third parties

Alternatives for untrusted environments:
- Use ONNX (safe by design — no code execution during load)
- Use JSON/YAML for simple config, not .pkl
- Sandbox: run pickle.load() inside a container with no filesystem access
```

---

## 10. Handling Version Drift and Compatibility

```
Safety checklist:
1. Pin library versions (requirements.txt / lock file)
2. Load model with the SAME sklearn/numpy versions it was trained with
3. Verify feature order matches training time
4. Test loaded model on held-out sample
5. Log input format assumptions

Pitfall: joblib/pickle are NOT version-safe across library upgrades.
A model saved with sklearn 1.0 may fail to load with sklearn 1.3.
-> Use ONNX for portability, or freeze env versions.
```

---

## 11. Common Mistakes to Avoid

```python
# Mistake 1: Loading model on every request
@app.post("/predict")
def predict(x):
    model = joblib.load('model.pkl')  # SLOW, every call
    return model.predict([x])
# FIX: Load once at module/startup level.

# Mistake 2: Saving the model, not the pipeline
joblib.dump(model, 'm.pkl')  # loses preprocessing!
# FIX: Save the full Pipeline (scaler + model) so preprocessing is applied.

# Mistake 3: Not recording feature order/names
# Model.predict([x]) fails or silently wrong if feature order changes.
# FIX: Save features list in metadata and validate at load time.

# Mistake 4: Training in one env, loading in another (version mismatch)
# FIX: Pin versions, test on load, or use ONNX for portability.

# Mistake 5: Ignoring pickle security
# NEVER pickle.load() untrusted files (arbitrary code execution).

# Mistake 6: Not calling model.eval() on PyTorch before inference
# Model stays in training mode -> wrong outputs (dropout/batchnorm active).

# Mistake 7: Forgetting to verify data_hash or feature count after loading
# FIX: Compare loaded model's expected features against incoming data.

# Mistake 8: Using pickle for models with large numpy arrays
# FIX: Use joblib — it is faster and supports compression for numpy.

# Mistake 9: Storing models without any metadata
# FIX: Always save a companion .json with version, metrics, features, data_hash.

# Mistake 10: Overwriting model files in-place
# FIX: Use versioned filenames (model_v1.0.0.pkl) and never overwrite.
```

---

## 12. Best Practices

```
1. Always save the entire pipeline
2. Include metadata (features, parameters, metrics, data_hash)
3. Use semantic versioning in filenames
4. Test loaded model on unseen data before promoting
5. Document model assumptions and input schema
6. Pin dependency versions
7. Use ONNX/MLflow for production portability
8. Never load untrusted pickle files
9. Store models in cloud object storage for team access
10. Verify checksums before loading production models
```

---

## 13. Interview Questions

### Q1: What is model persistence?
**Answer:** Saving a trained model to disk so it can be reused for inference without
retraining. Includes the model weights, preprocessing pipeline, and metadata.

### Q2: Joblib vs Pickle?
**Answer:** Joblib is optimized for large numpy arrays (faster, compressed). Pickle is
generic. Prefer joblib for scikit-learn pipelines. Both have the same security concerns
(arbitrary code execution).

### Q3: What metadata should you save?
**Answer:** Feature names/order, hyperparameters, metrics (accuracy, ROC-AUC), version,
model type, preprocessing steps, library versions, training date, and a hash of the
training data for traceability.

### Q4: How to version control models?
**Answer:** Use semantic versioning in filenames (`model_v1.0.0.pkl`), keep a companion
metadata JSON, store in a model registry (custom or MLflow), and upload to S3/object
storage with a naming convention like `prefix/model_name_v{major}.{minor}.{patch}.pkl`.

### Q5: Why save the entire pipeline?
**Answer:** Ensures the same preprocessing/feature engineering is applied to new data.
Saving only the model step loses the scaler, encoder, and imputer — causing silent wrong
predictions.

### Q6: How would you deploy a model to production?
**Answer:** Save the pipeline, wrap it in a FastAPI `/predict` endpoint (load once at
startup), validate input with Pydantic, return JSON. For scale: containerize, use ONNX
for faster inference, or serve via MLflow / TorchServe / Triton.

### Q7: What are model-serving frameworks?
**Answer:** MLflow, TorchServe, TensorFlow Serving, Triton Inference Server, Ray Serve
— handle loading, batching, monitoring, and horizontal scaling.

### Q8: What is ONNX and why use it?
**Answer:** Open Neural Network Exchange — a portable format. Trained in any framework,
served anywhere with optimized inference and version independence. Eliminates the need to
install the training framework at serving time.

### Q9: Security concern with pickle?
**Answer:** `pickle.load()` can execute arbitrary code. Never load pickles from untrusted
sources. Use ONNX for safe portability, or sandbox the load in a restricted container.

### Q10: How do you handle model version drift?
**Answer:** Track experiments (MLflow), monitor prediction distributions in production,
retrain and register new versions, A/B test before promotion, and compare the new model's
metrics against the current production baseline.

### Q11: How would you save and load a model from S3?
**Answer:** Use `boto3` to upload a `BytesIO` buffer containing the joblib dump, or use
`s3fs` for a filesystem-like API (`s3fs.open('s3://bucket/model.pkl', 'wb')`). Always
save with a versioned key and store the companion metadata JSON.

### Q12: How do you verify a model file has not been tampered with?
**Answer:** Compute a SHA-256 checksum when saving, store it alongside the model file.
Before loading, recompute the checksum and compare. Mismatch means the file was corrupted
or tampered with — do not load it.

---

## 14. Summary

| Method | Best For | Format | Notes |
|--------|----------|--------|-------|
| joblib | sklearn pipelines | .pkl/.joblib | Fast, numpy-optimized, compression |
| pickle | generic Python | .pkl | Slower for big arrays, same security risk |
| ONNX | cross-env serving | .onnx | Portable, fast, no framework dependency |
| PyTorch | deep learning | .pt/.pth | state_dict + config |
| save_pretrained | transformers | dir/ | model + tokenizer |
| .keras | Keras/TF | .keras | portable format |
| MLflow | MLOps registry | model dir | experiment tracking + serving |

### Model Lifecycle at a Glance

```
Train -> Evaluate -> Save (versioned pkl + metadata JSON)
       -> Verify checksum -> Upload to S3
       -> Load in FastAPI -> Validate input -> Predict -> Log
       -> Monitor drift -> Retrain -> Repeat
```

---

## 15. Exercises

1. Save a trained pipeline with `joblib.dump` and load it back. Verify that predictions
   on a held-out set are identical before and after loading.

2. Extend the `ModelRegistry` class to include a `promote(name, version)` method that
   copies the specified version to a `production/` subdirectory and writes a
   `production/current.json` pointing to the active version.

3. Export a scikit-learn pipeline to ONNX and run inference with `onnxruntime`. Compare
   the ONNX predictions to the sklearn predictions — they should be nearly identical.

4. Write a FastAPI endpoint that loads a pipeline, accepts a JSON payload with customer
   features, and returns the prediction probability. Add input validation with Pydantic.

5. Implement the `save_with_checksum` / `load_with_checksum` functions. Write a test that
   intentionally corrupts a model file and verifies that the loader raises a
   `ValueError`.

6. Create a `boto3`-based upload/download script for a model file. If you do not have an
   S3 bucket, mock the S3 client with `moto` and verify the round-trip.

---

## 16. Quick Reference

```python
# Save / Load sklearn
import joblib
joblib.dump(model, 'model.pkl')
model = joblib.load('model.pkl')

# Save with compression
joblib.dump(model, 'model.pkl', compress=3)

# Save / Load PyTorch
torch.save(model.state_dict(), 'w.pt')
model.load_state_dict(torch.load('w.pt')); model.eval()

# Save / Load Hugging Face
model.save_pretrained('dir/'); model = AutoModel.from_pretrained('dir/')

# Versioned filename
f"model_{name}_v{major}.{minor}.{patch}.pkl"

# S3 with s3fs
import s3fs
fs = s3fs.S3FileSystem()
with fs.open('s3://bucket/model.pkl', 'wb') as f:
    joblib.dump(model, f)

# ONNX export
from skl2onnx import convert_sklearn
onnx_model = convert_sklearn(pipeline, initial_types=initial)
with open('model.onnx', 'wb') as f:
    f.write(onnx_model.SerializeToString())

# Checksum
import hashlib
with open('model.pkl', 'rb') as f:
    sha256 = hashlib.sha256(f.read()).hexdigest()
```

---

## Next

Continue to [07-deep-learning/01-pytorch-basics.md](../07-deep-learning/01-pytorch-basics.md)
to start building deep learning models with PyTorch.

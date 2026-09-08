# Model Persistence — Complete Guide

---

## Learning Objectives
- Understand why and how to save ML models
- Master joblib vs pickle vs format trade-offs
- Learn production versioning and serving
- Know common mistakes and best practices

---

## 1. Why Save Models?

```
- Avoid retraining every time
- Deploy to production
- Share with others
- Version control & rollback
- Reproducible experiments
```

**Analogy:** A trained model is like a "master recipe." You spend hours perfecting it. You save the recipe so you can recreate the dish instantly without re-experimenting every time.

---

## 2. Using Joblib

Joblib is the recommended way to persist scikit-learn models (optimized for large numpy arrays, uses compression when needed).

### Save Model
```python
import joblib

# Save pipeline
joblib.dump(pipeline, 'model_pipeline.pkl')

# Save with compression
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

Pickle is Python's generic object serialization. Works, but joblib is preferred for numpy-heavy ML pipelines.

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

### Joblib vs Pickle
```
Pickle:
- Serializes any Python object
- Slower, more memory for big arrays
- Less flexible with compression

Joblib:
- Optimized for numpy arrays
- Faster save/load for ML models
- Built-in compression
→ Use joblib for scikit-learn/pipelines
```

---

## 4. Version Control for Models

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

### Model Registry Pattern
```python
class ModelRegistry:
    def __init__(self, base_path="models"):
        self.base_path = base_path
        
    def save(self, name, model, metrics=None):
        import joblib, json, os
        from datetime import datetime
        os.makedirs(self.base_path, exist_ok=True)
        version = datetime.now().strftime("%Y%m%d_%H%M%S")
        path = f"{self.base_path}/{name}_{version}"
        joblib.dump(model, f"{path}.pkl")
        if metrics:
            with open(f"{path}.json", "w") as f:
                json.dump({"version": version, **metrics}, f)
        return version
    
    def load_latest(self, name):
        import glob, os
        patterns = sorted(glob.glob(f"{self.base_path}/{name}_*.pkl"))
        if not patterns:
            raise FileNotFoundError(name)
        return joblib.load(patterns[-1])

# Usage
registry = ModelRegistry()
v = registry.save("churn", pipeline, {"accuracy": 0.91})
model = registry.load_latest("churn")
```

---

## 5. Persistence for Different Model Types

### Scikit-learn
```python
import joblib
joblib.dump(model, 'sklearn_model.pkl')
```

### PyTorch
```python
import torch

# Save
torch.save(model.state_dict(), 'model_weights.pt')
torch.save({'state_dict': model.state_dict(), 'config': config}, 'model_full.pt')

# Load
model = ModelClass(**config)
model.load_state_dict(torch.load('model_weights.pt'))
model.eval()  # important for inference mode
```

### Hugging Face Transformers
```python
from transformers import AutoModel, AutoTokenizer

# Save
model.save_pretrained('saved_model/')
tokenizer.save_pretrained('saved_model/')

# Load
model = AutoModel.from_pretrained('saved_model/')
tokenizer = AutoTokenizer.from_pretrained('saved_model/')
```

### TensorFlow / Keras
```python
model.save('model.keras')  # recommended format
model = tf.keras.models.load_model('model.keras')
```

### LightGBM / XGBoost
```python
model.save_model('model.txt')  # native, portable
model = xgb.Booster()
model.load_model('model.txt')
```

---

## 6. Serving Models (Deployment)

### Option 1: On-the-fly load in API
```python
from fastapi import FastAPI
import joblib

app = FastAPI()
model = joblib.load('model.pkl')  # load once at startup

@app.post("/predict")
def predict(features: list[float]):
    return {"prediction": model.predict([features]).tolist()}
```

### Option 2: ONNX (cross-framework, faster inference)
```python
import onnxruntime as ort
from skl2onnx import convert_sklearn
from skl2onnx.common.data_types import FloatTensorType

# Convert
initial = [("input", FloatTensorType([None, n_features]))]
onnx_model = convert_sklearn(model, initial_types=initial)

# Serve
sess = ort.InferenceSession(onnx_model.SerializeToString())
result = sess.run(None, {"input": X.astype("float32")})
```

### Option 3: MLflow for full MLOps
```python
import mlflow

with mlflow.start_run():
    mlflow.sklearn.log_model(model, "model")
    mlflow.log_metric("accuracy", accuracy)
    # Auto-registers, tracks experiments, serves via mlflow models serve
```

---

## 7. Handling Version Drift & Compatibility

```
Safety checklist:
1. Pin library versions (requirements.txt / lock file)
2. Load model with the SAME sklearn/numpy versions it was trained with
3. Verify feature order matches training time
4. Test loaded model on held-out sample
5. Log input format assumptions

Pitfall: joblib/pickle are NOT version-safe across library upgrades.
A model saved with sklearn 1.0 may fail to load with sklearn 1.3.
→ Use ONNX for portability, or freeze env versions.
```

---

## 8. Common Mistakes to Avoid

```python
# ❌ Mistake 1: Loading model on every request
@app.post("/predict")
def predict(x):
    model = joblib.load('model.pkl')  # SLOW, every call
    return model.predict([x])
# ✅ Load once at module/startup level.

# ❌ Mistake 2: Saving the model, not the pipeline
joblib.dump(model, 'm.pkl')  # loses preprocessing!
# ✅ Save the full Pipeline (scaler + model) so preprocessing is applied.

# ❌ Mistake 3: Not recording feature order/names
# Model.predict([x]) fails or silently wrong if feature order changes.
# ✅ Save features list in metadata.

# ❌ Mistake 4: Training in one env, loading in another (version mismatch)

# ❌ Mistake 5: Ignoring pickle security
# NEVER pickle.load() untrusted files (arbitrary code execution).

# ❌ Mistake 6: Not calling model.eval() on PyTorch before inference
# Model stays in training mode → wrong outputs (dropout/batchnorm active).
```

---

## 9. Best Practices

```
1. Always save the entire pipeline
2. Include metadata (features, parameters, metrics)
3. Version control your models (registry / MLflow)
4. Test loaded model on unseen data
5. Document model assumptions
6. Pin dependency versions
7. Use ONNX/MLflow for production portability
8. Never load untrusted pickle files
9. Consider model storage (S3, model registry) for team scale
```

---

## 10. Interview Questions

### Q1: What is model persistence?
**Answer:** Saving a trained model to disk so it can be reused for inference without retraining.

### Q2: Joblib vs Pickle?
**Answer:** Joblib is optimized for large numpy arrays (faster, compressed). Pickle is generic. Prefer joblib for scikit-learn pipelines.

### Q3: What metadata should you save?
**Answer:** Feature names/order, hyperparameters, metrics, version, model type, preprocessing steps, library versions, training date.

### Q4: How to version control models?
**Answer:** Save with timestamp, keep metadata, use a model registry (custom or MLflow), store weights in S3/object storage.

### Q5: Why save the entire pipeline?
**Answer:** Ensures the same preprocessing/feature engineering is applied to new data — otherwise predictions are wrong.

### Q6: How would you deploy a model to production?
**Answer:** Save the pipeline, wrap it in a FastAPI `/predict` endpoint (load once at startup), validate input with Pydantic, return JSON. For scale: containerize, use ONNX, or serve via a model-serving framework (MLflow, TorchServe, Triton).

### Q7: What are model-serving frameworks?
**Answer:** MLflow, TorchServe, TensorFlow Serving, Triton Inference Server, Ray Serve — handle load, batching, monitoring, scaling.

### Q8: What is ONNX and why use it?
**Answer:** Open Neural Network Exchange — a portable format. Trained in any framework → served anywhere, with optimized/faster inference and version independence.

### Q9: Security concern with pickle?
**Answer:** Pickle can execute arbitrary code during unpickling. Never load pickles from untrusted sources.

### Q10: How do you handle model version drift?
**Answer:** Track experiments (MLflow), monitor prediction distributions, retrain and register new versions, A/B test before promotion.

---

## 11. Summary

| Method | Best For | Format | Notes |
|--------|----------|--------|-------|
| joblib | sklearn pipelines | .pkl/.joblib | Fast, numpy-optimized |
| pickle | generic Python | .pkl | Slow for big arrays, unsafe |
| PyTorch | deep learning | .pt/.pth | state_dict + config |
| save_pretrained | transformers | dir/ | model + tokenizer |
| .keras | Keras/TF | .keras | portable format |
| ONNX | cross-env serving | .onnx | portable, fast |
| MLflow | MLOps registry | model dir | experiment tracking |

---

## 12. Quick Reference

```python
# Save / Load sklearn
import joblib
joblib.dump(model, 'model.pkl')
model = joblib.load('model.pkl')

# Save / Load PyTorch
torch.save(model.state_dict(), 'w.pt')
model.load_state_dict(torch.load('w.pt')); model.eval()

# Save / Load Hugging Face
model.save_pretrained('dir/'); model = AutoModel.from_pretrained('dir/')

# Version in filename
f"model_{datetime.now():%Y%m%d_%H%M%S}.pkl"
```

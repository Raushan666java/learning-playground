# Model Persistence — Complete Guide

---

## 1. Why Save Models?

```
- Avoid retraining every time
- Deploy to production
- Share with others
- Version control
```

---

## 2. Using Joblib

### Save Model
```python
import joblib

# Save pipeline
joblib.dump(pipeline, 'model_pipeline.pkl')

# Save with metadata
metadata = {
    'model': pipeline,
    'features': list(X.columns),
    'accuracy': accuracy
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

### Save Model
```python
import pickle

# Save
with open('model.pkl', 'wb') as f:
    pickle.dump(pipeline, f)
```

### Load Model
```python
import pickle

# Load
with open('model.pkl', 'rb') as f:
    loaded_pipeline = pickle.load(f)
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
    'parameters': pipeline.get_params()
}
joblib.dump(metadata, f'metadata_v{version}.pkl')
```

---

## 5. Best Practices

```
1. Always save the entire pipeline
2. Include metadata (features, parameters, metrics)
3. Version control your models
4. Test loaded model on unseen data
5. Document model assumptions
```

---

## 6. Interview Questions

1. **What is model persistence?**
   - Saving trained models to disk for reuse

2. **Joblib vs Pickle?**
   - Joblib is more efficient for large numpy arrays

3. **What metadata should you save?**
   - Features, parameters, metrics, version

4. **How to version control models?**
   - Save with timestamp, keep metadata

5. **Why save the entire pipeline?**
   - Ensures same preprocessing is applied

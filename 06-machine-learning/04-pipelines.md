# ML Pipelines — Complete Guide

---

## 1. What is an ML Pipeline?

```
Raw Data → Preprocessing → Feature Engineering → Model → Predictions

Pipeline chains multiple steps into a single object.
```

### Why Use Pipelines?
```
1. Prevent data leakage
2. Organize workflow
3. Easy reproducibility
4. Clean code
5. Easy deployment
```

---

## 2. Basic Pipeline

```python
from sklearn.pipeline import Pipeline
from sklearn.preprocessing import StandardScaler
from sklearn.linear_model import LogisticRegression

# Create pipeline
pipeline = Pipeline([
    ('scaler', StandardScaler()),
    ('classifier', LogisticRegression())
])

# Use like a regular model
pipeline.fit(X_train, y_train)
predictions = pipeline.predict(X_test)
```

---

## 3. Column Transformer

Different preprocessing for different columns.

```python
from sklearn.compose import ColumnTransformer
from sklearn.preprocessing import StandardScaler, OneHotEncoder

# Define column types
numerical_features = ['age', 'income', 'experience']
categorical_features = ['department', 'city']

# Create preprocessor
preprocessor = ColumnTransformer(
    transformers=[
        ('num', StandardScaler(), numerical_features),
        ('cat', OneHotEncoder(drop='first'), categorical_features)
    ]
)

# Create full pipeline
full_pipeline = Pipeline([
    ('preprocessor', preprocessor),
    ('classifier', RandomForestClassifier(n_estimators=100))
])

# Use
full_pipeline.fit(X_train, y_train)
predictions = full_pipeline.predict(X_test)
```

---

## 4. Complete Pipeline Example

```python
import numpy as np
import pandas as pd
from sklearn.model_selection import train_test_split, cross_val_score
from sklearn.pipeline import Pipeline
from sklearn.compose import ColumnTransformer
from sklearn.preprocessing import StandardScaler, OneHotEncoder
from sklearn.ensemble import RandomForestClassifier
from sklearn.metrics import accuracy_score

# Create dataset
np.random.seed(42)
n_samples = 500

df = pd.DataFrame({
    'age': np.random.randint(18, 65, n_samples),
    'income': np.random.randint(20000, 100000, n_samples),
    'department': np.random.choice(['IT', 'HR', 'Sales', 'Marketing'], n_samples),
    'experience': np.random.randint(0, 30, n_samples)
})

# Target
df['promoted'] = ((df['experience'] > 5) & (df['income'] > 40000)).astype(int)

# Split
X = df.drop('promoted', axis=1)
y = df['promoted']
X_train, X_test, y_train, y_test = train_test_split(X, y, test_size=0.2, random_state=42)

# Define features
numerical_features = ['age', 'income', 'experience']
categorical_features = ['department']

# Create preprocessor
preprocessor = ColumnTransformer(
    transformers=[
        ('num', StandardScaler(), numerical_features),
        ('cat', OneHotEncoder(drop='first'), categorical_features)
    ]
)

# Create pipeline
pipeline = Pipeline([
    ('preprocessor', preprocessor),
    ('classifier', RandomForestClassifier(n_estimators=100, random_state=42))
])

# Train
pipeline.fit(X_train, y_train)

# Predict
predictions = pipeline.predict(X_test)

# Evaluate
accuracy = accuracy_score(y_test, predictions)
print(f"Accuracy: {accuracy:.4f}")

# Cross-validation
cv_scores = cross_val_score(pipeline, X, y, cv=5)
print(f"CV Accuracy: {cv_scores.mean():.4f} (+/- {cv_scores.std()*2:.4f})")
```

---

## 5. Model Selection with Pipeline

```python
from sklearn.model_selection import GridSearchCV
from sklearn.linear_model import LogisticRegression
from sklearn.ensemble import RandomForestClassifier
from sklearn.svm import SVC

# Create pipeline
pipeline = Pipeline([
    ('preprocessor', preprocessor),
    ('classifier', LogisticRegression())
])

# Define parameter grid
param_grid = [
    {
        'classifier': [LogisticRegression()],
        'classifier__C': [0.1, 1, 10]
    },
    {
        'classifier': [RandomForestClassifier()],
        'classifier__n_estimators': [50, 100, 200]
    },
    {
        'classifier': [SVC()],
        'classifier__C': [0.1, 1, 10],
        'classifier__kernel': ['rbf', 'linear']
    }
]

# Grid search
grid = GridSearchCV(pipeline, param_grid, cv=5, scoring='accuracy')
grid.fit(X_train, y_train)

print(f"Best params: {grid.best_params_}")
print(f"Best score: {grid.best_score_}")
```

---

## 6. Custom Transformers

```python
from sklearn.base import BaseEstimator, TransformerMixin

class FeatureEngineer(BaseEstimator, TransformerMixin):
    def fit(self, X, y=None):
        return self
    
    def transform(self, X):
        X = X.copy()
        X['income_per_age'] = X['income'] / X['age']
        X['experience_ratio'] = X['experience'] / X['age']
        return X

# Add to pipeline
pipeline = Pipeline([
    ('feature_engineer', FeatureEngineer()),
    ('preprocessor', preprocessor),
    ('classifier', RandomForestClassifier())
])
```

---

## 7. Save and Load Pipeline

```python
import joblib

# Save
joblib.dump(pipeline, 'pipeline.pkl')

# Load
loaded_pipeline = joblib.load('pipeline.pkl')

# Use
predictions = loaded_pipeline.predict(X_new)
```

---

## 8. Best Practices

```
1. Always use pipelines
2. Fit only on training data
3. Use ColumnTransformer for mixed data
4. Version control your pipelines
5. Include metadata (features, parameters)
6. Test on unseen data
7. Avoid data leakage (see below)
8. Use feature_names_in_ to audit column order
```

---

## 9. Data Leakage Prevention

Data leakage = using info from test set during training. Pipelines prevent this by fitting transformers only on training data inside cross-validation.

### ❌ Leaky (bad)
```python
from sklearn.preprocessing import StandardScaler

# Fit scaler on ALL data (including test) — LEAKAGE!
scaler = StandardScaler()
X_scaled = scaler.fit_transform(X)          # ❌ uses X_test stats
X_train, X_test, y_train, y_test = train_test_split(X_scaled, y)
```

### ✅ Correct with Pipeline
```python
pipeline = Pipeline([('scaler', StandardScaler()), ('model', LogisticRegression())])
# fit_transform scaling happens ONLY on train folds
pipeline.fit(X_train, y_train)  # scaler.fit on train only
```
```
Common leakage sources:
- Scaling/imputation fit on full data
- Feature selection using test labels
- Same sample in both train/test (duplicates)
- Target encoding with test info
- Time-based leaks (future data in train)
```

---

## 10. Common Mistakes to Avoid

```python
# ❌ Mistake 1: Scaling before train/test split (leakage)
# ✅ Use pipeline or fit scaler on train only

# ❌ Mistake 2: Not passing step names correctly in GridSearchCV
param_grid = {'scaler__with_mean': [True]}  # use '__' not '.' or '_'

# ❌ Mistake 3: Custom transformer returning wrong dtype/shape
# Ensure transform returns DataFrame/array matching downstream

# ❌ Mistake 4: Applying OneHotEncoder then training on sparse without handling
# Use sparse_output=False if needed

# ❌ Mistake 5: Forgetting to save/load the whole pipeline (loses preprocessing)
```

### Quick Pipeline Tips
```python
# Inspect steps
pipeline.named_steps['classifier']

# Access a step's transform
pipeline[:-1].transform(X)   # preprocessed features

# Check feature names after processing
pipeline[:-1].get_feature_names_out()
```

---

## 11. Interview Questions

### Q1: What is a pipeline?
**Answer:** An object that chains preprocessing + modeling steps into one, exposed via `fit`/`predict`.

### Q2: Why use pipelines?
**Answer:** Prevent data leakage, ensure consistent preprocessing, reproducible, easy to deploy, clean code.

### Q3: What is ColumnTransformer?
**Answer:** Applies different transformers to different column subsets (e.g., scale numeric, one-hot categorical) and concatenates.

### Q4: How to save a pipeline?
**Answer:** `joblib.dump(pipeline, 'pipeline.pkl')` then `joblib.load(...)`.

### Q5: How to do hyperparameter tuning with pipelines?
**Answer:** GridSearchCV with step prefix: `'classifier__C'`. The pipeline is refit on the best params.

### Q6: How do pipelines prevent data leakage?
**Answer:** Inside cross-validation, each fold's transformers `fit` only on the training folds, then `transform` the validation fold — never seeing validation data.

### Q7: Difference between `fit` and `fit_transform` in a pipeline?
**Answer:** Pipeline calls `fit_transform` on all but the last step (fitted on train, transforms train), and only `fit` on the final estimator. On test data it calls `transform` (no refit).

### Q8: How do you debug a pipeline step?
**Answer:** Use `pipeline.named_steps`, test each step with `StepExtractor` or one step at a time, check shapes with `.get_feature_names_out()`.

### Q9: What is a custom transformer and when to use it?
**Answer:** A class extending `BaseEstimator, TransformerMixin` with `fit`/`transform`. Use for custom feature engineering inside a pipeline.

### Q10: Can you use pipelines with deep learning / PyTorch in sklearn?
**Answer:** Yes — custom transformers can wrap PyTorch models, or use `PytorchWrapper`/`skorch`. Or keep DL pipelines separate.

---

## 12. Summary

| Concept | Purpose |
|---------|---------|
| Pipeline | Chain preprocessing + model |
| ColumnTransformer | Different transforms per column |
| GridSearchCV | Tune params with `step__param` |
| CustomTransformer | Reusable feature engineering |
| joblib | Save/load whole pipeline |

**Interview tip:** Emphasize that pipelines stop leakage and guarantee the same preprocessing at training and serving time — directly connects to model-persistence chapter.

---

## 13. Quick Reference Card

```python
from sklearn.pipeline import Pipeline
from sklearn.compose import ColumnTransformer
from sklearn.preprocessing import StandardScaler, OneHotEncoder
from sklearn.model_selection import GridSearchCV

# Build
pipeline = Pipeline([
    ('pre', ColumnTransformer([
        ('num', StandardScaler(), num_cols),
        ('cat', OneHotEncoder(drop='first'), cat_cols)
    ])),
    ('model', LogisticRegression())
])

# Train / predict
pipeline.fit(X_train, y_train)
y_pred = pipeline.predict(X_test)

# Grid search — prefix params with step name
grid = GridSearchCV(pipeline, {'model__C': [0.1, 1, 10]}, cv=5)
grid.fit(X_train, y_train)

# Persist entire pipeline
joblib.dump(grid.best_estimator_, 'best_pipeline.pkl')
```

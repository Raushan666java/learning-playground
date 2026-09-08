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
```

---

## 9. Interview Questions

1. **What is a pipeline?**
   - Chaining multiple steps into a single object

2. **Why use pipelines?**
   - Prevent data leakage, organize workflow

3. **What is ColumnTransformer?**
   - Apply different preprocessing to different columns

4. **How to save a pipeline?**
   - joblib.dump(pipeline, 'pipeline.pkl')

5. **How to do hyperparameter tuning with pipelines?**
   - GridSearchCV with parameter names prefixed by step name

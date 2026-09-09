# ML Pipelines — Complete Guide

---

## Learning Objectives

- Understand why pipelines are essential for reproducible, production-ready ML
- Build numeric and categorical preprocessing branches with ColumnTransformer
- Distinguish Pipeline from make_pipeline and use named_steps / get_feature_names_out
- Write custom transformers with FunctionTransformer and TransformerMixin
- Integrate preprocessing into GridSearchCV using the `step__param` syntax
- Handle missing values, outliers, and high-cardinality categoricals inside a pipeline
- Assemble an end-to-end churn / loan-approval pipeline from raw data to predictions
- Recognise common pipeline pitfalls (data leakage, wrong dtype, sparse mismatch)

---

## 1. What is an ML Pipeline?

```
Raw Data -> Preprocessing -> Feature Engineering -> Model -> Predictions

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

### Analogy

Think of a factory assembly line. Each station performs one transformation (clean, scale,
encode, train). The pipeline is the conveyor belt that moves the data through every station
in order. Because the belt is a single object, you can package it, ship it, and run it
identically in production.

---

## 2. Basic Pipeline

```python
from sklearn.pipeline import Pipeline
from sklearn.preprocessing import StandardScaler
from sklearn.linear_model import LogisticRegression

# Create pipeline — each step is (name, estimator) tuple
pipeline = Pipeline([
    ('scaler', StandardScaler()),
    ('classifier', LogisticRegression())
])

# Use like a regular model
pipeline.fit(X_train, y_train)
predictions = pipeline.predict(X_test)
```

### Pipeline vs make_pipeline

`make_pipeline` is a convenience wrapper that auto-generates lowercase step names.

```python
from sklearn.pipeline import make_pipeline

# Equivalent to the explicit Pipeline above
auto_pipe = make_pipeline(StandardScaler(), LogisticRegression())

print(auto_pipe.steps)
# [('standardscaler', StandardScaler()), ('logisticregression', LogisticRegression())]

# Access by auto-generated name
auto_pipe.named_steps['standardscaler']
```

When to prefer explicit `Pipeline`:
- You need short, memorable step names for GridSearchCV (`'scaler__with_mean'`
  is easier than `'standardscaler__with_mean'`).
- You want to reuse the same name across multiple pipelines.
- You need to set `memory` for caching intermediate results.

---

## 3. Column Transformer — Deep Dive

Different preprocessing for different columns.

### Numeric vs Categorical Branch

```python
from sklearn.compose import ColumnTransformer
from sklearn.preprocessing import StandardScaler, OneHotEncoder, OrdinalEncoder
from sklearn.impute import SimpleImputer
from sklearn.pipeline import Pipeline

numerical_features = ['age', 'income', 'experience']
categorical_features = ['department', 'city']

# Numeric branch: impute then scale
numeric_pipeline = Pipeline(steps=[
    ('imputer', SimpleImputer(strategy='median')),
    ('scaler', StandardScaler())
])

# Categorical branch: impute then one-hot
categorical_pipeline = Pipeline(steps=[
    ('imputer', SimpleImputer(strategy='most_frequent')),
    ('encoder', OneHotEncoder(drop='first', handle_unknown='ignore',
                              sparse_output=False))
])

preprocessor = ColumnTransformer(
    transformers=[
        ('num', numeric_pipeline, numerical_features),
        ('cat', categorical_pipeline, categorical_features)
    ]
)

# Attach the model
full_pipeline = Pipeline([
    ('preprocessor', preprocessor),
    ('classifier', RandomForestClassifier(n_estimators=100))
])

full_pipeline.fit(X_train, y_train)
predictions = full_pipeline.predict(X_test)
```

### Ordinal Encoding for Ordered Categories

```python
from sklearn.preprocessing import OrdinalEncoder

education_order = ['high_school', 'bachelors', 'masters', 'phd']

ordinal_pipeline = Pipeline(steps=[
    ('imputer', SimpleImputer(strategy='most_frequent')),
    ('encoder', OrdinalEncoder(categories=[education_order]))
])

# Use inside ColumnTransformer
preprocessor = ColumnTransformer(transformers=[
    ('num', numeric_pipeline, numerical_features),
    ('cat', categorical_pipeline, categorical_features),
    ('ord', ordinal_pipeline, ['education'])
])
```

### remainder Parameter

Columns not listed in any transformer are handled by `remainder`:

```python
# 'passthrough' keeps them untouched; 'drop' removes them
preprocessor = ColumnTransformer(
    transformers=[('num', numeric_pipeline, numerical_features)],
    remainder='passthrough'
)
```

---

## 4. Inspecting a Pipeline

```python
# Step names
pipeline.named_steps.keys()
# dict_keys(['scaler', 'classifier'])

# Access a single step
pipeline.named_steps['classifier']

# Access the preprocessor sub-pipeline
pipeline.named_steps['preprocessor']

# Run only preprocessing on new data (no predict)
X_transformed = pipeline[:-1].transform(X_test)

# Feature names after all transforms
feature_names = pipeline[:-1].get_feature_names_out()
print(feature_names)
```

### get_feature_names_out with ColumnTransformer

After fitting, each transformer exposes feature names:

```python
full_pipeline.fit(X_train, y_train)

# Names from the ColumnTransformer step
ct = full_pipeline.named_steps['preprocessor']
feature_names = ct.get_feature_names_out()
print(feature_names)
# ['num__age', 'num__income', 'num__experience',
#  'cat__department_HR', 'cat__department_IT', 'cat__department_Marketing']
```

---

## 5. Complete Pipeline Example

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
X_train, X_test, y_train, y_test = train_test_split(
    X, y, test_size=0.2, random_state=42
)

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

## 6. Preprocessing Inside Pipelines

### Handling Missing Values

```python
from sklearn.impute import SimpleImputer

# Numeric: median (robust to outliers)
num_imputer = SimpleImputer(strategy='median')

# Categorical: most_frequent
cat_imputer = SimpleImputer(strategy='most_frequent')

# Constant — fills with a specific value
cat_imputer_const = SimpleImputer(strategy='constant', fill_value='missing')

# Iterative imputer — uses other features to predict missing values
from sklearn.experimental import enable_iterative_imputer
from sklearn.impute import IterativeImputer
iter_imputer = IterativeImputer(max_iter=10, random_state=42)
```

### Handling Outliers

Outliers can distort scaling. Two common strategies inside a pipeline:

```python
from sklearn.preprocessing import RobustScaler
from sklearn.base import BaseEstimator, TransformerMixin
import numpy as np

# Option 1: RobustScaler — uses median and IQR, less sensitive to outliers
robust = RobustScaler()

# Option 2: Custom transformer that clips outliers
class OutlierClipper(BaseEstimator, TransformerMixin):
    """Clip values beyond a given number of IQRs from the median."""

    def __init__(self, factor=1.5):
        self.factor = factor

    def fit(self, X, y=None):
        q1 = np.percentile(X, 25, axis=0)
        q3 = np.percentile(X, 75, axis=0)
        iqr = q3 - q1
        self.lower_ = q1 - self.factor * iqr
        self.upper_ = q3 + self.factor * iqr
        return self

    def transform(self, X):
        X = np.clip(X, self.lower_, self.upper_)
        return X

# Use inside a pipeline
numeric_pipeline = Pipeline(steps=[
    ('imputer', SimpleImputer(strategy='median')),
    ('clipper', OutlierClipper(factor=2.0)),
    ('scaler', StandardScaler())
])
```

### Encoding High-Cardinality Categoricals

One-hot encoding creates hundreds of columns for high-cardinality features like zip codes.
Alternatives:

```python
from sklearn.preprocessing import TargetEncoder

# TargetEncoder — encodes categories as the mean of the target (scikit-learn >= 1.3)
target_encoder = TargetEncoder(smooth='auto')

# Use inside ColumnTransformer alongside one-hot for low-cardinality
preprocessor = ColumnTransformer(transformers=[
    ('num', numeric_pipeline, numerical_features),
    ('cat_low', OneHotEncoder(handle_unknown='ignore'), ['department']),
    ('cat_high', TargetEncoder(), ['zip_code'])
])
```

---

## 7. Custom Transformers

### Using FunctionTransformer

For simple stateless transforms:

```python
import numpy as np
from sklearn.preprocessing import FunctionTransformer

# Log-transform (add 1 to avoid log(0))
log_transformer = FunctionTransformer(
    func=lambda x: np.log1p(x),
    validate=True
)

# Add to a pipeline step
pipeline = Pipeline([
    ('log', log_transformer),
    ('scaler', StandardScaler()),
    ('model', LogisticRegression())
])
```

### Writing a fit/transform Class with TransformerMixin

```python
from sklearn.base import BaseEstimator, TransformerMixin
import pandas as pd

class FeatureEngineer(BaseEstimator, TransformerMixin):
    """Create interaction features from numeric columns."""

    def fit(self, X, y=None):
        # Learn any statistics here (e.g., means for imputation)
        self.columns_ = X.columns if hasattr(X, 'columns') else None
        return self

    def transform(self, X):
        X = X.copy()
        X['income_per_age'] = X['income'] / (X['age'] + 1)
        X['experience_ratio'] = X['experience'] / (X['age'] + 1)
        return X

# Add to pipeline
pipeline = Pipeline([
    ('features', FeatureEngineer()),
    ('preprocessor', preprocessor),
    ('classifier', RandomForestClassifier())
])
```

### Key Rules for Custom Transformers

```
1. Inherit from BaseEstimator AND TransformerMixin
2. fit() must return self
3. transform() must accept X (DataFrame or ndarray) and return X in the same shape family
4. Store learned state as attributes with trailing underscore (self.threshold_)
5. Do NOT modify the input DataFrame in-place — copy it
```

---

## 8. Model Selection with Pipeline (GridSearchCV)

### param__ Syntax

Every step name becomes a prefix. Use double underscore `__` to reach hyperparameters.

```python
from sklearn.model_selection import GridSearchCV
from sklearn.linear_model import LogisticRegression
from sklearn.ensemble import RandomForestClassifier
from sklearn.svm import SVC

pipeline = Pipeline([
    ('preprocessor', preprocessor),
    ('classifier', LogisticRegression())
])

# Define parameter grid — note the step__param syntax
param_grid = [
    {
        'classifier': [LogisticRegression()],
        'classifier__C': [0.1, 1, 10],
        'classifier__penalty': ['l2']
    },
    {
        'classifier': [RandomForestClassifier()],
        'classifier__n_estimators': [50, 100, 200],
        'classifier__max_depth': [None, 10, 20]
    },
    {
        'classifier': [SVC()],
        'classifier__C': [0.1, 1, 10],
        'classifier__kernel': ['rbf', 'linear']
    }
]

# Grid search
grid = GridSearchCV(pipeline, param_grid, cv=5, scoring='accuracy',
                    n_jobs=-1, refit=True)
grid.fit(X_train, y_train)

print(f"Best params: {grid.best_params_}")
print(f"Best score:  {grid.best_score_:.4f}")

# Refit model on full training data with best params (refit=True does this)
best_model = grid.best_estimator_
```

### Tuning Preprocessing Steps

You can also search over preprocessing parameters:

```python
param_grid = {
    'preprocessor__num__imputer__strategy': ['mean', 'median'],
    'preprocessor__cat__encoder__drop': ['first', None],
    'classifier__C': [0.01, 0.1, 1, 10]
}

grid = GridSearchCV(full_pipeline, param_grid, cv=5, scoring='accuracy')
grid.fit(X_train, y_train)
```

### RandomizedSearchCV for Large Grids

```python
from sklearn.model_selection import RandomizedSearchCV
from scipy.stats import randint, uniform

param_distributions = {
    'classifier__n_estimators': randint(50, 300),
    'classifier__max_depth': randint(3, 30),
    'classifier__min_samples_split': randint(2, 20),
    'classifier__min_samples_leaf': randint(1, 10)
}

search = RandomizedSearchCV(
    pipeline, param_distributions, n_iter=20, cv=5,
    scoring='accuracy', random_state=42, n_jobs=-1
)
search.fit(X_train, y_train)
```

---

## 9. End-to-End Churn Pipeline

A realistic customer-churn prediction pipeline with preprocessing, feature engineering,
model training, and evaluation.

```python
import numpy as np
import pandas as pd
from sklearn.model_selection import train_test_split, cross_val_score
from sklearn.pipeline import Pipeline
from sklearn.compose import ColumnTransformer
from sklearn.preprocessing import StandardScaler, OneHotEncoder
from sklearn.impute import SimpleImputer
from sklearn.ensemble import GradientBoostingClassifier
from sklearn.metrics import classification_report, roc_auc_score

# ---------- Synthetic churn dataset ----------
np.random.seed(42)
n = 1000

df = pd.DataFrame({
    'tenure_months': np.random.randint(1, 72, n),
    'monthly_charges': np.random.uniform(20, 120, n),
    'total_charges': np.random.uniform(100, 8000, n),
    'num_support_tickets': np.random.randint(0, 10, n),
    'contract_type': np.random.choice(['month-to-month', 'one_year', 'two_year'], n),
    'payment_method': np.random.choice(['credit_card', 'bank_transfer', 'electronic_check'], n),
    'gender': np.random.choice(['Male', 'Female'], n),
})

# Inject some missing values
for col in ['monthly_charges', 'total_charges']:
    mask = np.random.rand(n) < 0.05
    df.loc[mask, col] = np.nan

# Target: churn based on some rules + noise
churn_prob = (
    0.4 * (df['contract_type'] == 'month-to-month').astype(float)
    + 0.2 * (df['num_support_tickets'] > 5).astype(float)
    + 0.15 * (df['tenure_months'] < 12).astype(float)
    + np.random.normal(0, 0.1, n)
)
df['churn'] = (churn_prob > 0.45).astype(int)

print(f"Churn rate: {df['churn'].mean():.2%}")

# ---------- Split ----------
X = df.drop('churn', axis=1)
y = df['churn']
X_train, X_test, y_train, y_test = train_test_split(
    X, y, test_size=0.2, stratify=y, random_state=42
)

# ---------- Feature lists ----------
numeric_features = ['tenure_months', 'monthly_charges', 'total_charges',
                    'num_support_tickets']
categorical_features = ['contract_type', 'payment_method', 'gender']

# ---------- Preprocessing pipelines ----------
numeric_pipeline = Pipeline(steps=[
    ('imputer', SimpleImputer(strategy='median')),
    ('scaler', StandardScaler())
])

categorical_pipeline = Pipeline(steps=[
    ('imputer', SimpleImputer(strategy='most_frequent')),
    ('encoder', OneHotEncoder(drop='first', handle_unknown='ignore',
                              sparse_output=False))
])

preprocessor = ColumnTransformer(transformers=[
    ('num', numeric_pipeline, numeric_features),
    ('cat', categorical_pipeline, categorical_features)
])

# ---------- Full pipeline ----------
full_pipeline = Pipeline([
    ('preprocessor', preprocessor),
    ('classifier', GradientBoostingClassifier(
        n_estimators=200, learning_rate=0.1, max_depth=4, random_state=42
    ))
])

# ---------- Train & Evaluate ----------
full_pipeline.fit(X_train, y_train)
y_pred = full_pipeline.predict(X_test)
y_prob = full_pipeline.predict_proba(X_test)[:, 1]

print(classification_report(y_test, y_pred))
print(f"ROC-AUC: {roc_auc_score(y_test, y_prob):.4f}")

# Cross-validation on full training set
cv_scores = cross_val_score(full_pipeline, X_train, y_train, cv=5,
                           scoring='roc_auc')
print(f"CV ROC-AUC: {cv_scores.mean():.4f} (+/- {cv_scores.std()*2:.4f})")

# ---------- Inspect feature names ----------
feature_names = full_pipeline[:-1].get_feature_names_out()
print(f"Total features: {len(feature_names)}")
print(feature_names[:10])
```

---

## 10. Data Leakage Prevention

Data leakage = using info from test set during training. Pipelines prevent this by fitting
transformers only on training data inside cross-validation.

### Leaky (bad)

```python
from sklearn.preprocessing import StandardScaler

# Fit scaler on ALL data (including test) — LEAKAGE!
scaler = StandardScaler()
X_scaled = scaler.fit_transform(X)          # uses X_test stats
X_train, X_test, y_train, y_test = train_test_split(X_scaled, y)
```

### Correct with Pipeline

```python
pipeline = Pipeline([
    ('scaler', StandardScaler()),
    ('model', LogisticRegression())
])
# fit_transform scaling happens ONLY on train folds
pipeline.fit(X_train, y_train)  # scaler.fit on train only
```

### Common Leakage Sources

```
- Scaling/imputation fit on full data before split
- Feature selection using test labels
- Same sample in both train/test (duplicates)
- Target encoding with test info
- Time-based leaks (future data in train)
- Forward-filling time series across the train/test boundary
```

---

## 11. Common Mistakes to Avoid

```python
# Mistake 1: Scaling before train/test split (data leakage)
# FIX: Use pipeline or fit scaler on train only

# Mistake 2: Not passing step names correctly in GridSearchCV
param_grid = {'scaler__with_mean': [True]}  # use double underscore not single

# Mistake 3: Custom transformer returning wrong dtype/shape
# FIX: Ensure transform returns DataFrame/array matching downstream expectations

# Mistake 4: Applying OneHotEncoder then training on sparse without handling
# FIX: Use sparse_output=False or handle sparse with a separate step

# Mistake 5: Forgetting to save/load the whole pipeline (loses preprocessing)
# FIX: Always joblib.dump the full Pipeline, not just the final estimator

# Mistake 6: Fitting SimpleImputer on the entire dataset before split
# FIX: Put SimpleImputer inside a sub-pipeline so CV folds fit on train only

# Mistake 7: Using fit_transform on test data
# FIX: Pipeline automatically calls transform (not fit_transform) on new data

# Mistake 8: Not setting handle_unknown='ignore' on OneHotEncoder
# FIX: Categorical values in test but not in train cause a ValueError

# Mistake 9: Passing a single-column DataFrame where a 1-D array is expected
# FIX: Use .values or .to_numpy() if the transformer requires it

# Mistake 10: Ignoring column order between training and serving
# FIX: Save the column list in metadata and validate at predict time
```

---

## 12. Interview Questions

### Q1: What is a pipeline?
**Answer:** An object that chains preprocessing + modeling steps into a single estimator
exposed via `fit`/`predict`. It guarantees the same transformations at training and
inference time.

### Q2: Why use pipelines?
**Answer:** Prevent data leakage, ensure consistent preprocessing, reproducible, easy to
deploy, clean code, and compatible with GridSearchCV for end-to-end tuning.

### Q3: What is ColumnTransformer?
**Answer:** Applies different transformers to different column subsets (e.g., scale numeric,
one-hot categorical) and concatenates the results into a single feature matrix.

### Q4: How to save a pipeline?
**Answer:** `joblib.dump(pipeline, 'pipeline.pkl')` then `joblib.load(...)`. Always save
the entire pipeline, not just the model step.

### Q5: How to do hyperparameter tuning with pipelines?
**Answer:** GridSearchCV with step prefix: `'classifier__C'`. The double underscore
connects the step name to its parameter. The pipeline is refit on the best params.

### Q6: How do pipelines prevent data leakage?
**Answer:** Inside cross-validation, each fold's transformers `fit` only on the training
folds, then `transform` the validation fold. They never see validation data during fit.

### Q7: Difference between `fit` and `fit_transform` in a pipeline?
**Answer:** Pipeline calls `fit_transform` on all but the last step (fitted on train,
transforms train), and only `fit` on the final estimator. On test data it calls
`transform` (no refit).

### Q8: How do you debug a pipeline step?
**Answer:** Use `pipeline.named_steps`, test each step independently, check shapes with
`.get_feature_names_out()`, and use `pipeline[:-1].transform(X)` to inspect intermediate
output.

### Q9: What is a custom transformer and when to use it?
**Answer:** A class extending `BaseEstimator, TransformerMixin` with `fit`/`transform`.
Use for custom feature engineering, domain-specific transformations, or any logic that
needs to learn from training data.

### Q10: Can you use pipelines with deep learning?
**Answer:** Yes — custom transformers can wrap PyTorch models, or use `skorch`. Or keep
DL pipelines separate and use pipelines only for preprocessing.

### Q11: How do you tune preprocessing parameters inside a pipeline?
**Answer:** Reference them with the same `step__param` syntax: e.g.,
`'preprocessor__num__imputer__strategy': ['mean', 'median']`. This lets GridSearchCV
search over imputation strategy, encoding method, and model hyperparameters jointly.

### Q12: What does `get_feature_names_out` return?
**Answer:** An array of feature names after all preprocessing steps. For ColumnTransformer,
each name is prefixed with the transformer name and column name (e.g.,
`num__age`, `cat__department_HR`). Essential for model explainability (SHAP, feature
importance plots).

### Q13: When would you use `make_pipeline` vs `Pipeline`?
**Answer:** `make_pipeline` is convenient for quick experiments and auto-generates step
names. Use explicit `Pipeline` when you need readable step names for GridSearchCV param
grids, caching, or when the pipeline will be saved and reused in production.

---

## 13. Summary

| Concept | Purpose |
|---------|---------|
| Pipeline | Chain preprocessing + model into one object |
| ColumnTransformer | Different transforms per column group |
| make_pipeline | Quick pipeline with auto-generated names |
| named_steps / get_feature_names_out | Inspect and debug intermediate steps |
| GridSearchCV | Tune params with `step__param` double-underscore syntax |
| CustomTransformer | Reusable feature engineering via fit/transform |
| FunctionTransformer | Wrap any function as a pipeline step |
| SimpleImputer | Handle missing values inside the pipeline |
| OutlierClipper | Robust scaling or clipping before modeling |
| TargetEncoder | High-cardinality categoricals without explosion |
| joblib | Save/load entire pipelines for deployment |

**Interview tip:** Emphasize that pipelines stop leakage and guarantee the same
preprocessing at training and serving time — directly connects to model persistence
chapter.

---

## 14. Exercises

1. Build a pipeline that imputes numeric columns with the mean, one-hot encodes categorical
   columns, and trains a `GradientBoostingClassifier`. Evaluate with `cross_val_score`.

2. Write a custom transformer `DateFeatureExtractor` that takes a datetime column and
   extracts `year`, `month`, `day_of_week`, and `is_weekend`. Integrate it into a pipeline.

3. Create a `ColumnTransformer` with three branches: numeric (StandardScaler),
   ordinal (OrdinalEncoder with a custom order), and one-hot (OneHotEncoder). Fit it on a
   sample DataFrame and print `get_feature_names_out()`.

4. Use `GridSearchCV` to search over the imputation strategy (`mean` vs `median`) and the
   classifier's `C` parameter. Print the best parameters and best score.

5. Take the churn pipeline from Section 9 and extend it with an `OutlierClipper` step and
   a `FunctionTransformer` that log-transforms `total_charges`. Compare ROC-AUC with and
   without these steps.

6. Intentionally create a data-leakage scenario (fit scaler on full data) and a correct
   pipeline version. Run both with `cross_val_score` and compare the variance of the scores.
   Explain the difference.

---

## 15. Quick Reference Card

```python
from sklearn.pipeline import Pipeline, make_pipeline
from sklearn.compose import ColumnTransformer
from sklearn.preprocessing import StandardScaler, OneHotEncoder
from sklearn.impute import SimpleImputer
from sklearn.model_selection import GridSearchCV

# Build
pipeline = Pipeline([
    ('pre', ColumnTransformer([
        ('num', Pipeline([
            ('impute', SimpleImputer(strategy='median')),
            ('scale', StandardScaler())
        ]), num_cols),
        ('cat', OneHotEncoder(drop='first', handle_unknown='ignore'), cat_cols)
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

# Inspect
pipeline.named_steps.keys()
pipeline[:-1].get_feature_names_out()
```

---

## Next

Continue to [05-model-persistence.md](./05-model-persistence.md) to learn how to save,
version, and deploy your pipelines.

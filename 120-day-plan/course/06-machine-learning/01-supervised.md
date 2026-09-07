# Machine Learning — Complete Guide

## Linear Regression
```python
import numpy as np
from sklearn.linear_model import LinearRegression
from sklearn.model_selection import train_test_split
from sklearn.metrics import mean_absolute_error, mean_squared_error, r2_score

# Dataset
X = np.array([[1], [2], [3], [4], [5], [6], [7], [8], [9], [10]])
y = np.array([18000, 25000, 32000, 45000, 60000, 70000, 80000, 95000, 110000, 125000])

# Split
X_train, X_test, y_train, y_test = train_test_split(X, y, test_size=0.2, random_state=42)

# Train
model = LinearRegression()
model.fit(X_train, y_train)

# Predict
predictions = model.predict(X_test)

# Evaluate
print(f"MAE: {mean_absolute_error(y_test, predictions)}")
print(f"MSE: {mean_squared_error(y_test, predictions)}")
print(f"RMSE: {np.sqrt(mean_squared_error(y_test, predictions))}")
print(f"R²: {r2_score(y_test, predictions)}")

# Coefficients
print(f"Coefficient: {model.coef_[0]}")
print(f"Intercept: {model.intercept_}")
```

## Logistic Regression
```python
from sklearn.linear_model import LogisticRegression
from sklearn.metrics import accuracy_score, classification_report

# Dataset
X = np.array([[1], [2], [3], [4], [5], [6], [7], [8], [9], [10]])
y = np.array([0, 0, 0, 0, 0, 1, 1, 1, 1, 1])

X_train, X_test, y_train, y_test = train_test_split(X, y, test_size=0.2, random_state=42)

model = LogisticRegression()
model.fit(X_train, y_train)

predictions = model.predict(X_test)
print(f"Accuracy: {accuracy_score(y_test, predictions)}")
print(classification_report(y_test, predictions))
```

## Decision Trees + Random Forest + XGBoost
```python
from sklearn.tree import DecisionTreeClassifier
from sklearn.ensemble import RandomForestClassifier
from xgboost import XGBClassifier

# Dataset
X = np.array([[25, 50000, 3], [30, 60000, 5], [35, 80000, 7], [40, 90000, 10], [45, 100000, 12]])
y = np.array([0, 0, 1, 1, 1])

X_train, X_test, y_train, y_test = train_test_split(X, y, test_size=0.2, random_state=42)

# Decision Tree
dt = DecisionTreeClassifier(max_depth=3)
dt.fit(X_train, y_train)
print(f"Decision Tree: {accuracy_score(y_test, dt.predict(X_test))}")

# Random Forest
rf = RandomForestClassifier(n_estimators=100, max_depth=3)
rf.fit(X_train, y_train)
print(f"Random Forest: {accuracy_score(y_test, rf.predict(X_test))}")

# XGBoost
xgb = XGBClassifier(n_estimators=100, max_depth=3)
xgb.fit(X_train, y_train)
print(f"XGBoost: {accuracy_score(y_test, xgb.predict(X_test))}")
```

## Feature Engineering
```python
import pandas as pd
from sklearn.preprocessing import StandardScaler, LabelEncoder

df = pd.DataFrame({
    'age': [25, 30, 35, 40, 45],
    'salary': [30000, 40000, 50000, 60000, 70000],
    'department': ['IT', 'HR', 'IT', 'Sales', 'HR']
})

# Scaling
scaler = StandardScaler()
df[['salary_scaled']] = scaler.fit_transform(df[['salary']])

# Encoding
le = LabelEncoder()
df['department_encoded'] = le.fit_transform(df['department'])

# One-hot
df_onehot = pd.get_dummies(df, columns=['department'])

# Feature creation
df['salary_per_age'] = df['salary'] / df['age']
```

## Cross-Validation + Hyperparameter Tuning
```python
from sklearn.model_selection import cross_val_score, GridSearchCV

# Cross-validation
scores = cross_val_score(rf, X, y, cv=5, scoring='accuracy')
print(f"CV Accuracy: {scores.mean():.4f} (+/- {scores.std()*2:.4f})")

# Grid Search
param_grid = {
    'n_estimators': [50, 100, 200],
    'max_depth': [3, 5, 10]
}

grid = GridSearchCV(RandomForestClassifier(), param_grid, cv=5, scoring='accuracy')
grid.fit(X, y)
print(f"Best params: {grid.best_params_}")
print(f"Best score: {grid.best_score_}")
```

## Exercises
1. Build a house price prediction model
2. Build a customer churn prediction model
3. Compare multiple algorithms on the same dataset
4. Implement feature selection
5. Create a complete ML pipeline

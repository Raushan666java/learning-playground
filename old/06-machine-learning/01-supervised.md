# Machine Learning — Complete Guide

---

## Learning Objectives
- Understand ML fundamentals
- Master supervised learning
- Learn model evaluation
- Understand feature engineering
- Master interview questions

---

## 1. What is Machine Learning?

```
ML = Teaching computers to learn from data
Types:
  - Supervised Learning (labeled data)
  - Unsupervised Learning (unlabeled data)
  - Reinforcement Learning (reward-based)

ML Pipeline:
Data → Preprocessing → Feature Engineering → Model → Evaluate → Deploy
```

### Supervised vs Unsupervised
```
Feature         Supervised          Unsupervised
────────────────────────────────────────────────
Data            Labeled             Unlabeled
Goal            Predict labels      Find patterns
Algorithms      Regression,         Clustering,
                Classification      Dimensionality
                                   reduction
Examples        Spam detection,     Customer segmentation,
                Price prediction    Anomaly detection
```

---

## 2. Linear Regression

### Theory
```
Predicts continuous value (price, temperature)
Line: y = mx + c
Goal: Minimize error (MSE) between predictions and actual values

Equation: y = w₁x₁ + w₂x₂ + ... + b
```

### Simple Example
```python
import numpy as np
from sklearn.linear_model import LinearRegression
from sklearn.model_selection import train_test_split
from sklearn.metrics import mean_absolute_error, mean_squared_error, r2_score

# Dataset (experience → salary)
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
print(f"Coefficient (slope): {model.coef_[0]}")
print(f"Intercept: {model.intercept_}")

# Predict new values
print(f"Prediction for 12 years: {model.predict([[12]])[0]}")
```

### Multiple Feature Example (House Price)
```python
from sklearn.linear_model import LinearRegression
import pandas as pd

# Dataset: size, bedrooms, age → price
data = {
    'size': [1200, 1500, 1800, 2100, 2500, 3000],
    'bedrooms': [2, 3, 3, 4, 4, 5],
    'age': [10, 8, 5, 3, 2, 1],
    'price': [300000, 400000, 500000, 600000, 750000, 900000]
}
df = pd.DataFrame(data)

X = df[['size', 'bedrooms', 'age']]
y = df['price']

X_train, X_test, y_train, y_test = train_test_split(X, y, test_size=0.2, random_state=42)

model = LinearRegression()
model.fit(X_train, y_train)

print(f"Coefficients: {model.coef_}")
print(f"Intercept: {model.intercept_}")
print(f"R²: {r2_score(y_test, model.predict(X_test))}")
```

### Important Metrics
```
MAE: Mean Absolute Error (average of absolute differences)
MSE: Mean Squared Error (average of squared differences)
RMSE: Root Mean Squared Error (sqrt of MSE)
R²: Coefficient of determination (1 = perfect fit)

R² Interpretation:
R² = 1: Perfect prediction
R² = 0.8: 80% of variance explained
R² = 0: Model is no better than mean
```

### Assumptions of Linear Regression
```
1. Linearity: Relationship is linear
2. Independence: Observations are independent
3. Homoscedasticity: Constant variance of errors
4. Normality: Errors are normally distributed
5. No multicollinearity (for multiple features)
```

---

## 3. Logistic Regression

### Theory
```
Predicts probability of binary (or multi-class) outcome
Sigmoid function: 1 / (1 + e^(-z))
Output range: 0 to 1
Threshold: > 0.5 = 1 (positive), < 0.5 = 0 (negative)

z = w₁x₁ + w₂x₂ + ... + b
P(y=1) = sigmoid(z)
```

```python
from sklearn.linear_model import LogisticRegression
from sklearn.metrics import accuracy_score, classification_report, confusion_matrix

# Dataset (hours studied → passed)
X = np.array([[1], [2], [3], [4], [5], [6], [7], [8], [9], [10]])
y = np.array([0, 0, 0, 0, 0, 1, 1, 1, 1, 1])

X_train, X_test, y_train, y_test = train_test_split(X, y, test_size=0.2, random_state=42)

model = LogisticRegression()
model.fit(X_train, y_train)

predictions = model.predict(X_test)

# Evaluation
print(f"Accuracy: {accuracy_score(y_test, predictions)}")
print(classification_report(y_test, predictions))
print(f"Confusion Matrix:\n{confusion_matrix(y_test, predictions)}")

# Probability prediction
print(f"Probability of passing with 4 hours: {model.predict_proba([[4]])[0][1]:.2f}")
```

### Confusion Matrix
```
                Predicted
                Positive   Negative
Actual  Positive  TP         FN
        Negative  FP         TN

Accuracy = (TP + TN) / (TP + FP + FN + TN)
Precision = TP / (TP + FP)
Recall = TP / (TP + FN)
F1 Score = 2 * (Precision * Recall) / (Precision + Recall)
```

### When to use Logistic vs Linear
```
Use Linear Regression: Predict continuous values (price, age)
Use Logistic Regression: Predict categorical values (yes/no, pass/fail)
```

---

## 4. Decision Trees + Random Forest + XGBoost

### Decision Tree
```
Tree-like structure
Splits data based on features (best split = most information gain)
Leaves = predictions
Good for: Interpretable, handles non-linear relationships
Bad for: Overfitting, unstable
```

### Random Forest
```
Ensemble of decision trees
Each tree trained on random subset of data and features
Final prediction = majority vote (classification) or average (regression)
Advantages: Reduces overfitting, robust
```

### XGBoost
```
Gradient boosting (sequential ensemble)
Each tree corrects errors of previous tree
Handles missing values, regularization built-in
State-of-the-art for tabular data
```

```python
from sklearn.tree import DecisionTreeClassifier
from sklearn.ensemble import RandomForestClassifier
from xgboost import XGBClassifier

# Dataset: age, salary, years → loan approved
X = np.array([[25, 50000, 3], [30, 60000, 5], [35, 80000, 7], [40, 90000, 10], [45, 100000, 12]])
y = np.array([0, 0, 1, 1, 1])

X_train, X_test, y_train, y_test = train_test_split(X, y, test_size=0.2, random_state=42)

# Decision Tree
dt = DecisionTreeClassifier(max_depth=3)
dt.fit(X_train, y_train)
print(f"Decision Tree: {accuracy_score(y_test, dt.predict(X_test))}")
print(f"Feature Importances: {dt.feature_importances_}")

# Random Forest
rf = RandomForestClassifier(n_estimators=100, max_depth=3, random_state=42)
rf.fit(X_train, y_train)
print(f"Random Forest: {accuracy_score(y_test, rf.predict(X_test))}")

# XGBoost
xgb = XGBClassifier(n_estimators=100, max_depth=3, random_state=42)
xgb.fit(X_train, y_train)
print(f"XGBoost: {accuracy_score(y_test, xgb.predict(X_test))}")
```

### Which Algorithm to Choose?
```
Small dataset (< 10k): Decision Tree, Logistic Regression, SVM
Medium dataset (10k-100k): Random Forest, XGBoost
Large dataset (> 100k): Neural Networks, XGBoost
Tabular data: XGBoost usually best
Images: Neural Networks
Text: Transformer models
```

---

## 5. Feature Engineering

### What is Feature Engineering?
```
Creating/modifying features to improve model performance
Better features = Better predictions
```

```python
import pandas as pd
from sklearn.preprocessing import StandardScaler, LabelEncoder, MinMaxScaler

df = pd.DataFrame({
    'age': [25, 30, 35, 40, 45],
    'salary': [30000, 40000, 50000, 60000, 70000],
    'department': ['IT', 'HR', 'IT', 'Sales', 'HR'],
    'income': [1000, 2000, 3000, 4000, 5000]
})

# 1. Scaling (important for distance-based algorithms)
scaler = StandardScaler()
df['salary_scaled'] = scaler.fit_transform(df[['salary']])
df['income_minmax'] = MinMaxScaler().fit_transform(df[['income']])

# 2. Encoding categorical
le = LabelEncoder()
df['department_encoded'] = le.fit_transform(df['department'])

# 3. One-hot encoding
df_onehot = pd.get_dummies(df, columns=['department'])

# 4. Feature creation
df['salary_per_age'] = df['salary'] / df['age']
df['income_ratio'] = df['income'] / df['salary']

# 5. Binning
df['age_group'] = pd.cut(df['age'], bins=[0, 30, 40, 100], labels=['young', 'middle', 'old'])

# 6. Polynomial features
from sklearn.preprocessing import PolynomialFeatures
poly = PolynomialFeatures(degree=2, include_bias=False)
poly_features = poly.fit_transform(df[['age', 'salary']])

print(df)
```

### Feature Selection
```python
from sklearn.feature_selection import SelectKBest, mutual_info_classif, RFE

# Method 1: Mutual Information
selector = SelectKBest(mutual_info_classif, k=3)
X_selected = selector.fit_transform(X, y)
print(f"Selected features: {selector.get_support(indices=True)}")

# Method 2: Feature Importance (from tree models)
importance = rf.feature_importances_
for i, imp in enumerate(importance):
    print(f"Feature {i}: {imp:.3f}")

# Method 3: Recursive Feature Elimination
from sklearn.linear_model import LogisticRegression
rfe = RFE(LogisticRegression(), n_features_to_select=3)
rfe.fit(X, y)
print(f"RFE selected features: {rfe.support_}")
```

---

## 6. Cross-Validation + Hyperparameter Tuning

### Cross-Validation
```
Purpose: Better model evaluation than single split
K-Fold: Split into K parts, train on K-1, test on 1
Repeat K times (each part used once as test)
Average results for final score
```

```python
from sklearn.model_selection import cross_val_score, GridSearchCV, RandomizedSearchCV

# K-Fold Cross-Validation
scores = cross_val_score(rf, X, y, cv=5, scoring='accuracy')
print(f"CV Accuracy: {scores.mean():.4f} (+/- {scores.std()*2:.4f})")

# Grid Search (exhaustive)
param_grid = {
    'n_estimators': [50, 100, 200],
    'max_depth': [3, 5, 10],
    'min_samples_split': [2, 5, 10]
}

grid = GridSearchCV(RandomForestClassifier(), param_grid, cv=5, scoring='accuracy')
grid.fit(X, y)
print(f"Best params: {grid.best_params_}")
print(f"Best score: {grid.best_score_}")

# Randomized Search (faster for large spaces)
random_search = RandomizedSearchCV(RandomForestClassifier(), param_grid, n_iter=10, cv=5)
random_search.fit(X, y)
print(f"Random best params: {random_search.best_params_}")
```

### Hyperparameter Tuning Tips
```
1. Start with reasonable default values
2. Tune one parameter at a time initially
3. Use cross-validation for reliable results
4. Grid search for small spaces, randomized for large
5. Watch for overfitting (validate on unseen data)
```

---

## 7. Regularization

### Why Regularization?
```
Prevents overfitting by penalizing large coefficients
Helps with multicollinearity
Performs feature selection (Lasso)
```

### Ridge (L2 Regularization)
```python
from sklearn.linear_model import Ridge

ridge = Ridge(alpha=1.0)
ridge.fit(X_train, y_train)
predictions = ridge.predict(X_test)

# Shrinks coefficients but doesn't set to zero
print(f"Ridge coefficients: {ridge.coef_}")
```

### Lasso (L1 Regularization)
```python
from sklearn.linear_model import Lasso

lasso = Lasso(alpha=0.1)
lasso.fit(X_train, y_train)
predictions = lasso.predict(X_test)

# Sets some coefficients to zero (feature selection)
print(f"Lasso coefficients: {lasso.coef_}")
```

### ElasticNet (L1 + L2)
```python
from sklearn.linear_model import ElasticNet

elastic = ElasticNet(alpha=0.1, l1_ratio=0.5)
elastic.fit(X_train, y_train)
print(f"ElasticNet coefficients: {elastic.coef_}")
```

---

## 8. Complete ML Pipeline Example

```python
from sklearn.pipeline import Pipeline
from sklearn.preprocessing import StandardScaler
from sklearn.compose import ColumnTransformer
from sklearn.impute import SimpleImputer
from sklearn.ensemble import RandomForestRegressor
import pandas as pd
import numpy as np

# Create dataset with missing values
data = {
    'size': [1200, 1500, None, 2100, 2500, 3000],
    'bedrooms': [2, 3, 3, None, 4, 5],
    'age': [10, 8, 5, 3, 2, None],
    'price': [300000, 400000, 500000, 600000, 750000, 900000]
}
df = pd.DataFrame(data)

# Separate features and target
X = df.drop('price', axis=1)
y = df['price']

# 1. Handle missing values
X_train, X_test, y_train, y_test = train_test_split(X, y, test_size=0.3, random_state=42)

# 2. Create pipeline
pipeline = Pipeline([
    ('imputer', SimpleImputer(strategy='median')),
    ('scaler', StandardScaler()),  # Won't work directly on DataFrame
    ('model', RandomForestRegressor(n_estimators=100))
])

# Note: For full pipeline with ColumnTransformer
from sklearn.compose import ColumnTransformer

numeric_features = ['size', 'bedrooms', 'age']

preprocessor = ColumnTransformer([
    ('num', Pipeline([
        ('imputer', SimpleImputer(strategy='median')),
        ('scaler', StandardScaler())
    ]), numeric_features)
])

full_pipeline = Pipeline([
    ('preprocessor', preprocessor),
    ('model', RandomForestRegressor(n_estimators=100))
])

full_pipeline.fit(X_train, y_train)
predictions = full_pipeline.predict(X_test)
print(f"Predictions: {predictions}")
print(f"R²: {r2_score(y_test, predictions)}")
```

---

## 9. Interview Questions (30+)

### Q1: What is the difference between supervised and unsupervised learning?
**Answer:** Supervised uses labeled data (spam detection), unsupervised uses unlabeled data (customer clustering).

### Q2: Why use cross-validation?
**Answer:** Gives more reliable estimate of performance than a single train-test split. Reduces risk of overfitting to a specific split.

### Q3: What is overfitting?
**Answer:** Model learns training data too well including noise, performs poorly on unseen data.
**Solutions:** More data, regularization, simpler model, cross-validation.

### Q4: What is underfitting?
**Answer:** Model is too simple to capture patterns. High training and test error.
**Solutions:** More features, more complex model, less regularization.

### Q5: What is bias-variance tradeoff?
**Answer:** High bias = underfitting (too simple). High variance = overfitting (too complex). Find balance.

### Q6: How to handle missing data?
**Answer:**
- Remove rows/columns
- Impute with mean/median/mode
- Predict missing values using models
- Use algorithms that handle missing (XGBoost)

### Q7: How to handle imbalanced data?
**Answer:**
- Resampling (oversampling minority, undersampling majority)
- SMOTE
- Class weights
- Use metrics like precision/recall instead of accuracy

### Q8: What is the difference between bagging and boosting?
**Answer:**
- Bagging: Parallel, independent trees (Random Forest)
- Boosting: Sequential, each corrects previous (XGBoost)

### Q9: What is feature scaling and why is it needed?
**Answer:** Scaling features to similar ranges. Needed for distance-based algorithms (KNN, SVM) and gradient descent.

### Q10: What is the difference between accuracy and precision?
**Answer:** Accuracy = overall correctness. Precision = of positive predictions, how many were correct.

### Q11: What is R²?
**Answer:** Coefficient of determination = 1 - (SSE/SST). Proportion of variance explained.

### Q12: How does gradient descent work?
**Answer:** Iteratively updates parameters to minimize loss by moving in direction of steepest descent (negative gradient).

### Q13: What is the difference between regression and classification?
**Answer:** Regression predicts continuous values. Classification predicts discrete categories.

### Q14: How do you choose evaluation metrics?
**Answer:** Based on problem:
- Classification: accuracy, precision, recall, F1
- Regression: MAE, MSE, RMSE, R²
- Imbalanced: precision, recall, AUC

### Q15: What is a confusion matrix?
**Answer:** Table showing TP, FP, FN, TN. Basis for precision, recall, F1.

### Q16: What is the curse of dimensionality?
**Answer:** Performance degrades with too many features (data becomes sparse). Solutions: PCA, feature selection.

### Q17: What is the difference between KNN and K-means?
**Answer:** KNN is supervised (classification), K-means is unsupervised (clustering).

### Q18: What is PCA?
**Answer:** Principal Component Analysis - reduces dimensionality by finding orthogonal axes of maximum variance.

### Q19: How do you detect outliers?
**Answer:** Z-score, IQR, boxplot, isolation forest. Handle by removing or capping.

### Q20: What is the difference between training and validation data?
**Answer:** Training = used to fit model. Validation = for tuning. Test = final evaluation.

### Q21: What is feature importance?
**Answer:** Measures which features most influence predictions. From tree models, coefficients.

### Q22: Why XGBoost over Random Forest?
**Answer:** XGBoost often better for tabular data due to boosting, handles missing values, regularization built-in.

### Q23: What is the difference between L1 and L2 regularization?
**Answer:** L1 (Lasso) sets coefficients to zero (feature selection). L2 (Ridge) shrinks coefficients toward zero.

### Q24: What is the difference between batch and stochastic gradient descent?
**Answer:** Batch uses all data. Stochastic uses one sample at a time (faster, noisier).

---

## 10. Practical Exercises

### Exercise 1: House Price Prediction
```python
# Build a model to predict house prices
# Features: size, bedrooms, location
# Use: Linear Regression
# Evaluate: MAE, MSE, R²
```

### Exercise 2: Customer Churn Prediction
```python
# Build a model to predict if customer will churn
# Features: usage, complaints, tenure
# Use: XGBoost
# Evaluate: Precision, Recall, F1
```

### Exercise 3: Algorithm Comparison
```python
# Compare on same dataset:
# - Logistic Regression
# - Decision Tree
# - Random Forest
# - XGBoost
# Report which performs best and why
```

### Exercise 4: Feature Engineering
```python
# Take a dataset and:
# - Create 5 new features
# - Apply scaling and encoding
# - Compare model with/without feature engineering
```

### Exercise 5: Complete Pipeline
```python
# Build a complete ML pipeline:
# - Handle missing data
# - Feature engineering
# - Model training
# - Hyperparameter tuning
# - Evaluation
# - Save model for deployment
```

---

## 11. Summary

```
Topic               Key Points
────────────────────────────────────────────
Linear Regression   Predict continuous values
Logistic Regress    Predict binary outcomes
Decision Tree       Interpretable, prone to overfitting
Random Forest       Ensemble, reduces overfitting
XGBoost             Boosting, state-of-the-art tabular
Overfitting         Too complex, high variance
Underfitting        Too simple, high bias
Cross-Validation    Reliable performance estimate
Feature Engineering Better features = better model
```

---

## Next: Classification
We'll cover classification algorithms, evaluation metrics, and real-world applications.

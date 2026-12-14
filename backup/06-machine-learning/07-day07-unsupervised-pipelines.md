# Day 7 — Unsupervised Learning + Feature Engineering + ML Pipelines

---

## Learning Objectives
- Understand Supervised vs Unsupervised Learning
- Master K-Means Clustering
- Learn PCA for Dimensionality Reduction
- Master Feature Engineering techniques
- Learn Categorical Encoding
- Understand Handling Missing Values and Outliers
- Master ML Pipelines and ColumnTransformer
- Understand Data Leakage Prevention
- Practice with a real Customer ML project

---

## 1. Supervised vs Unsupervised Learning

### Supervised Learning
```
You have input X and known output y.

X → Model → y

Examples:
- House features → House price
- Customer data → Churn / No Churn
- Email → Spam / Not Spam
```

### Unsupervised Learning
```
There is no target y.

X → Model → Patterns

Examples:
- Customers → Customer groups
- Documents → Similar document groups
- Products → Product clusters
```

### Most Important Algorithms
```
Algorithm           Purpose                      Priority
─────────────────────────────────────────────────────────
K-Means             Clustering                   ⭐⭐⭐⭐⭐
PCA                 Dimensionality reduction      ⭐⭐⭐⭐
DBSCAN              Density-based clustering     ⭐⭐⭐
Hierarchical        Clustering                   ⭐⭐⭐
```

---

## 2. K-Means Clustering

### What is K-Means?
```
K-Means partitions data into K clusters based on
distance to cluster centroids.

Customer     Spending     Visits
─────────────────────────────────
A            500          2
B            600          3
C            5000         15
D            5500         18
E            300          1

No target variable.

K-Means finds:
- Group 1 → Low-value customers
- Group 2 → High-value customers
```

### Basic Code
```python
import numpy as np
from sklearn.cluster import KMeans

X = np.array([
    [500, 2],
    [600, 3],
    [5000, 15],
    [5500, 18],
    [300, 1]
])

model = KMeans(n_clusters=2, random_state=42, n_init="auto")
model.fit(X)

print(model.labels_)
# Output: [1 1 0 0 1]
```

### How K-Means Works
```
Step 1: Choose number of clusters (K = 2)
Step 2: Initialize cluster centers randomly
Step 3: Assign each data point to nearest center
Step 4: Calculate new centers (mean of assigned points)
Step 5: Repeat steps 3-4 until convergence

Points
  ↓
Nearest centroid
  ↓
Recalculate centroid
  ↓
Nearest centroid
  ↓
Repeat until stable
```

### Why Scaling Matters
```python
# WITHOUT scaling - Salary dominates distance
# Age = 25, Salary = 800000

from sklearn.preprocessing import StandardScaler

scaler = StandardScaler()
X_scaled = scaler.fit_transform(X)

# WITH scaling - Both features contribute equally
model = KMeans(n_clusters=3, random_state=42, n_init="auto")
model.fit(X_scaled)
```

**Interview Question:** Why scale before K-Means?
> Because K-Means uses distance calculations, and features with larger numerical scales dominate those distances.

---

## 3. Choosing K — Elbow Method

### Problem
```
How do you know if K=2, K=3, K=4, or K=5 is best?
```

### Solution: Elbow Method
```python
from sklearn.cluster import KMeans
import matplotlib.pyplot as plt

inertias = []

for k in range(1, 10):
    model = KMeans(
        n_clusters=k,
        random_state=42,
        n_init="auto"
    )
    model.fit(X_scaled)
    inertias.append(model.inertia_)

# Plot
plt.plot(range(1, 10), inertias, 'bo-')
plt.xlabel('Number of Clusters (K)')
plt.ylabel('Inertia')
plt.title('Elbow Method')
plt.show()
```

### Interpretation
```
Inertia
  |
  |\
  | \
  |  \
  |   \__    ← Elbow point (K=3)
  |      \__
  |___________
       K

The "elbow" where improvement slows down is the optimal K.
```

---

## 4. PCA (Principal Component Analysis)

### What is PCA?
```
PCA = Dimensionality Reduction

Used for:
- Visualization (2D/3D)
- Removing redundant information
- Reducing computational complexity
- Noise reduction

Example:
- 100 features → 10 principal components
- Retains most important variance
```

### Basic Code
```python
from sklearn.decomposition import PCA

# Original: 20 features
# Reduce to: 2 features

pca = PCA(n_components=2)
X_pca = pca.fit_transform(X_scaled)

print(f"Original shape: {X.shape}")      # (1000, 20)
print(f"Reduced shape: {X_pca.shape}")   # (1000, 2)
```

### Choosing Number of Components
```python
# Check variance explained
pca_full = PCA()
pca_full.fit(X_scaled)

cumulative_variance = np.cumsum(pca_full.explained_variance_ratio_)

# Plot
plt.plot(range(1, len(cumulative_variance) + 1), cumulative_variance, 'bo-')
plt.xlabel('Number of Components')
plt.ylabel('Cumulative Variance Explained')
plt.axhline(y=0.95, color='r', linestyle='--', label='95% variance')
plt.legend()
plt.show()

# Choose components that explain 95% variance
```

### Visualize Clusters
```python
import matplotlib.pyplot as plt

plt.scatter(X_pca[:, 0], X_pca[:, 1], c=labels, cmap='viridis')
plt.xlabel('Principal Component 1')
plt.ylabel('Principal Component 2')
plt.title('PCA Visualization')
plt.colorbar()
plt.show()
```

---

## 5. Feature Engineering

### What is Feature Engineering?
```
Creating or transforming input features to make them
more useful for a machine-learning model.

Raw data:
- date_of_birth
- monthly_salary
- joining_date
- total_purchases

Engineered features:
- age (from date_of_birth)
- years_with_company (from joining_date)
- average_order_value (total_purchases / number_of_orders)
```

### Common Techniques

#### 1. Create Interaction Features
```python
import pandas as pd

df = pd.DataFrame({
    'age': [25, 30, 35],
    'income': [30000, 40000, 50000]
})

# Interaction feature
df['income_per_age'] = df['income'] / df['age']
df['income_age_ratio'] = df['income'] * df['age']
```

#### 2. Create Polynomial Features
```python
from sklearn.preprocessing import PolynomialFeatures

poly = PolynomialFeatures(degree=2, include_bias=False)
X_poly = poly.fit_transform(df[['age', 'income']])

print(f"Original features: {df[['age', 'income']].shape[1]}")
print(f"Polynomial features: {X_poly.shape[1]}")
```

#### 3. Binning (Discretization)
```python
# Age bins
df['age_group'] = pd.cut(
    df['age'],
    bins=[0, 25, 35, 50, 100],
    labels=['young', 'adult', 'middle', 'senior']
)

# Income bins
df['income_level'] = pd.qcut(
    df['income'],
    q=3,
    labels=['low', 'medium', 'high']
)
```

#### 4. Log Transform (Skewed Data)
```python
import numpy as np

# skewed data
df['log_income'] = np.log1p(df['income'])
```

#### 5. Date Features
```python
df['date'] = pd.to_datetime(['2024-01-15', '2024-03-20', '2024-06-10'])

df['year'] = df['date'].dt.year
df['month'] = df['date'].dt.month
df['day'] = df['date'].dt.day
df['dayofweek'] = df['date'].dt.dayofweek
df['is_weekend'] = df['date'].dt.dayofweek >= 5
```

---

## 6. Categorical Encoding

### Why Encode?
```
ML models need numerical representations.

Department:
- IT
- HR
- Finance
- Sales
```

### One-Hot Encoding
```python
from sklearn.preprocessing import OneHotEncoder

encoder = OneHotEncoder(handle_unknown="ignore")

X_encoded = encoder.fit_transform(
    [["IT"], ["HR"], ["Finance"], ["Sales"]]
)

# Result:
# IT       → 1 0 0 0
# HR       → 0 1 0 0
# Finance  → 0 0 1 0
# Sales    → 0 0 0 1
```

### Don't Do This
```python
# WRONG - implies ordering
IT = 1
HR = 2
Finance = 3
Sales = 4
```

### Label Encoding (For Ordinal Data)
```python
from sklearn.preprocessing import LabelEncoder

le = LabelEncoder()
df['department_encoded'] = le.fit_transform(df['department'])

# Only use for ordinal data:
# Low=0, Medium=1, High=2
```

---

## 7. Handling Missing Values

### Example
```python
Age
25
30
NaN
28
```

### Using SimpleImputer
```python
from sklearn.impute import SimpleImputer

imputer = SimpleImputer(strategy="mean")
X_clean = imputer.fit_transform(X)
```

### Common Strategies
```python
# Mean (for normal distribution)
imputer = SimpleImputer(strategy="mean")

# Median (for skewed data or outliers)
imputer = SimpleImputer(strategy="median")

# Most frequent (for categorical)
imputer = SimpleImputer(strategy="most_frequent")

# Constant
imputer = SimpleImputer(strategy="constant", fill_value=0)
```

---

## 8. Outliers

### Example
```python
Salary:
30k, 35k, 40k, 42k, 45k, 50k, 5,000,000

The last value is potentially an outlier.
```

### Detection Methods

#### IQR Method
```python
Q1 = df['column'].quantile(0.25)
Q3 = df['column'].quantile(0.75)
IQR = Q3 - Q1

lower_bound = Q1 - 1.5 * IQR
upper_bound = Q3 + 1.5 * IQR

outliers = df[(df['column'] < lower_bound) | (df['column'] > upper_bound)]
```

#### Z-Score Method
```python
from scipy import stats

z_scores = np.abs(stats.zscore(df['column']))
outliers = df[z_scores > 3]
```

### Handling Outliers
```python
# 1. Remove
df_clean = df[(df['column'] >= lower_bound) & (df['column'] <= upper_bound)]

# 2. Cap (Winsorize)
df['column'] = df['column'].clip(lower=lower_bound, upper=upper_bound)

# 3. Transform
df['log_column'] = np.log1p(df['column'])
```

### Important Question
```
Don't blindly delete every outlier.

Ask: Is this actually an error, or is it a legitimate rare observation?
```

---

## 9. ML Pipelines

### Why Use Pipelines?
```
Instead of manually doing:

Data
 ↓
Fill missing values
 ↓
Scale
 ↓
Encode
 ↓
Train model

You create a Pipeline that chains everything together.
```

### Basic Pipeline
```python
from sklearn.pipeline import Pipeline
from sklearn.impute import SimpleImputer
from sklearn.preprocessing import StandardScaler
from sklearn.linear_model import LogisticRegression

pipeline = Pipeline([
    ("imputer", SimpleImputer(strategy="median")),
    ("scaler", StandardScaler()),
    ("model", LogisticRegression())
])

pipeline.fit(X_train, y_train)
predictions = pipeline.predict(X_test)
```

### Benefits
```
1. Prevents data leakage
2. Organizes workflow
3. Easy reproducibility
4. Clean code
5. Easy deployment
```

---

## 10. ColumnTransformer

### Real Datasets Have Mixed Column Types
```
age          → numerical
salary       → numerical
department   → categorical
city         → categorical
```

### Solution: ColumnTransformer
```python
from sklearn.compose import ColumnTransformer
from sklearn.pipeline import Pipeline
from sklearn.preprocessing import StandardScaler, OneHotEncoder
from sklearn.impute import SimpleImputer

# Define features
numeric_features = ["age", "salary"]
categorical_features = ["department", "city"]

# Numeric pipeline
numeric_pipeline = Pipeline([
    ("imputer", SimpleImputer(strategy="median")),
    ("scaler", StandardScaler())
])

# Categorical pipeline
categorical_pipeline = Pipeline([
    ("imputer", SimpleImputer(strategy="most_frequent")),
    ("encoder", OneHotEncoder(handle_unknown="ignore"))
])

# Combine
preprocessor = ColumnTransformer([
    ("num", numeric_pipeline, numeric_features),
    ("cat", categorical_pipeline, categorical_features)
])

# Full model
model = Pipeline([
    ("preprocessor", preprocessor),
    ("classifier", LogisticRegression())
])

model.fit(X_train, y_train)
predictions = model.predict(X_test)
```

---

## 11. Data Leakage

### What is Data Leakage?
```
When information from outside the training data
influences model training.

Result: Inflated performance metrics that don't
generalize to new data.
```

### Bad Example
```python
# WRONG
X_scaled = scaler.fit_transform(X)  # Uses test data!
X_train, X_test, y_train, y_test = train_test_split(X_scaled, y, test_size=0.2)
```

### Correct Example
```python
# CORRECT
X_train, X_test, y_train, y_test = train_test_split(X, y, test_size=0.2, random_state=42)

scaler.fit(X_train)
X_train_scaled = scaler.transform(X_train)
X_test_scaled = scaler.transform(X_test)
```

### Best Solution: Use Pipeline
```python
# Pipeline prevents data leakage automatically
pipeline = Pipeline([
    ('scaler', StandardScaler()),
    ('classifier', LogisticRegression())
])

pipeline.fit(X_train, y_train)  # scaler.fit_transform(X_train) only
predictions = pipeline.predict(X_test)  # scaler.transform(X_test)
```

### Interview Answer
> Data leakage occurs when information from outside the training data, especially the validation or test set, influences model training or preprocessing.

---

## 12. Saving Models

### Using joblib
```python
import joblib

# Save
joblib.dump(model, "model.pkl")

# Load
model = joblib.load("model.pkl")

# Use
predictions = model.predict(X_new)
```

### Production Architecture
```
Laravel Application
       |
       | HTTP
       ↓
Python FastAPI
       |
       ↓
ML Model (model.pkl)
       |
       ↓
Prediction
       |
       ↓
JSON Response

POST /predict-churn
Request:  {"age": 30, "salary": 45000, ...}
Response: {"churn_probability": 0.18, "prediction": "No Churn"}
```

---

## 13. Complete Example

```python
import numpy as np
import pandas as pd
from sklearn.model_selection import train_test_split, cross_val_score
from sklearn.pipeline import Pipeline
from sklearn.compose import ColumnTransformer
from sklearn.preprocessing import StandardScaler, OneHotEncoder
from sklearn.impute import SimpleImputer
from sklearn.linear_model import LogisticRegression
from sklearn.ensemble import RandomForestClassifier
from sklearn.metrics import accuracy_score, classification_report
import joblib

# 1. Create dataset
np.random.seed(42)
n_samples = 500

df = pd.DataFrame({
    'age': np.random.randint(18, 65, n_samples),
    'salary': np.random.randint(20000, 100000, n_samples),
    'department': np.random.choice(['IT', 'HR', 'Sales', 'Marketing'], n_samples),
    'months_with_company': np.random.randint(1, 60, n_samples),
    'support_calls': np.random.randint(0, 10, n_samples)
})

# Target
churn_prob = (df['support_calls'] / 10) * 0.4 + (1 - df['months_with_company'] / 60) * 0.3
df['churn'] = (churn_prob + np.random.random(n_samples) * 0.3 > 0.5).astype(int)

# 2. Split
X = df.drop('churn', axis=1)
y = df['churn']
X_train, X_test, y_train, y_test = train_test_split(X, y, test_size=0.2, random_state=42)

# 3. Define features
numeric_features = ['age', 'salary', 'months_with_company', 'support_calls']
categorical_features = ['department']

# 4. Create preprocessor
numeric_pipeline = Pipeline([
    ("imputer", SimpleImputer(strategy="median")),
    ("scaler", StandardScaler())
])

categorical_pipeline = Pipeline([
    ("imputer", SimpleImputer(strategy="most_frequent")),
    ("encoder", OneHotEncoder(handle_unknown="ignore"))
])

preprocessor = ColumnTransformer([
    ("num", numeric_pipeline, numeric_features),
    ("cat", categorical_pipeline, categorical_features)
])

# 5. Create model
model = Pipeline([
    ("preprocessor", preprocessor),
    ("classifier", RandomForestClassifier(n_estimators=100, random_state=42))
])

# 6. Train
model.fit(X_train, y_train)

# 7. Evaluate
predictions = model.predict(X_test)
print(f"Accuracy: {accuracy_score(y_test, predictions):.4f}")
print("\nClassification Report:")
print(classification_report(y_test, predictions))

# 8. Cross-validation
cv_scores = cross_val_score(model, X, y, cv=5)
print(f"CV Accuracy: {cv_scores.mean():.4f} (+/- {cv_scores.std()*2:.4f})")

# 9. Save model
joblib.dump(model, "churn_model.pkl")
print("Model saved!")

# 10. Load and predict
loaded_model = joblib.load("churn_model.pkl")

new_customer = pd.DataFrame({
    'age': [30],
    'salary': [45000],
    'department': ['IT'],
    'months_with_company': [24],
    'support_calls': [3]
})

prediction = loaded_model.predict(new_customer)
probability = loaded_model.predict_proba(new_customer)

print(f"\nPrediction: {'Churn' if prediction[0] == 1 else 'No Churn'}")
print(f"Probability: {probability[0][1]:.2%}")
```

---

## 14. Interview Questions

### Q1: What is unsupervised learning?
**Answer:** Learning patterns or structures from data without labeled target values.

### Q2: What is K-Means?
**Answer:** A clustering algorithm that partitions data into K clusters based on distance to cluster centroids.

### Q3: Why is scaling important for K-Means?
**Answer:** Because K-Means relies on distance, and large-scale features can dominate the distance calculation.

### Q4: What is PCA?
**Answer:** A dimensionality-reduction technique that transforms correlated features into a smaller set of principal components while preserving as much variance as possible.

### Q5: What is feature engineering?
**Answer:** Creating or transforming input features to make them more useful for a machine-learning model.

### Q6: What is data leakage?
**Answer:** When information that should be unavailable during training influences the model, resulting in overly optimistic evaluation.

### Q7: Why use Pipeline?
**Answer:** To combine preprocessing and model steps consistently and reduce preprocessing mistakes and data leakage.

### Q8: Why use ColumnTransformer?
**Answer:** To apply different preprocessing operations to different column types, such as scaling numerical columns and one-hot encoding categorical columns.

### Q9: How to choose K in K-Means?
**Answer:** Use the Elbow Method - plot inertia vs K and look for the "elbow" where improvement slows down.

### Q10: When to use median vs mean imputation?
**Answer:** Median when data has outliers, mean when data is normally distributed.

---

## 15. Day 7 Assignment

### Create Project Structure
```
customer_ml/
├── data/
│   └── customers.csv
├── train.py
├── predict.py
├── model.pkl
└── requirements.txt
```

### Dataset
```
age, salary, department, months_with_company, support_calls, churn
25, 30000, IT, 12, 1, 0
40, 60000, HR, 3, 8, 1
...
```

### Tasks

**Task 1:** Load CSV with Pandas

**Task 2:** Identify:
- Missing values
- Numerical columns
- Categorical columns

**Task 3:** Create:
- SimpleImputer
- StandardScaler
- OneHotEncoder
- ColumnTransformer
- Pipeline

**Task 4:** Train:
- LogisticRegression
- RandomForestClassifier

**Task 5:** Compare:
- Accuracy
- Precision
- Recall
- F1

**Task 6:** Save the best pipeline:
```python
joblib.dump(model, "model.pkl")
```

**Task 7:** Load it and predict a new customer

---

## 16. Next: Day 8

We'll cover:
- Deep Learning with PyTorch
- Neural Networks
- Perceptron → Layers → Activation Functions
- Forward Propagation → Loss Function → Backpropagation
- Gradient Descent → Training a Neural Network

Then: CNN → RNN/LSTM → Transformers → Hugging Face → LLMs → RAG → AI Agents → MCP → Production AI

# Day 7 — Unsupervised Learning + Feature Engineering + ML Pipelines

---

## 1. Unsupervised Learning

### What is Unsupervised Learning?
```
No labels/targets
Input → Model → Patterns/Structure

Examples:
- Customer segmentation
- Anomaly detection
- Data compression
- Feature learning
```

### Supervised vs Unsupervised
```
Supervised:
- Has labels (y)
- Learn mapping: X → y
- Classification, Regression

Unsupervised:
- No labels
- Find patterns in X
- Clustering, Dimensionality Reduction
```

---

## 2. K-Means Clustering

### How It Works
```
1. Choose K (number of clusters)
2. Initialize K centroids randomly
3. Assign points to nearest centroid
4. Update centroids to mean of assigned points
5. Repeat steps 3-4 until convergence
```

### Python Implementation
```python
import numpy as np
from sklearn.cluster import KMeans
import matplotlib.pyplot as plt

# Generate sample data
np.random.seed(42)
X = np.vstack([
    np.random.randn(100, 2) + [0, 0],
    np.random.randn(100, 2) + [5, 5],
    np.random.randn(100, 2) + [10, 0]
])

# K-Means
kmeans = KMeans(n_clusters=3, random_state=42)
kmeans.fit(X)

# Get clusters and centroids
labels = kmeans.labels_
centroids = kmeans.cluster_centers_

# Visualize
plt.scatter(X[:, 0], X[:, 1], c=labels, cmap='viridis', alpha=0.6)
plt.scatter(centroids[:, 0], centroids[:, 1], c='red', marker='x', s=200)
plt.title('K-Means Clustering')
plt.show()
```

### Choosing K (Elbow Method)
```python
inertias = []
K_range = range(1, 11)

for k in K_range:
    kmeans = KMeans(n_clusters=k, random_state=42)
    kmeans.fit(X)
    inertias.append(kmeans.inertia_)

plt.plot(K_range, inertias, 'bo-')
plt.xlabel('Number of Clusters (K)')
plt.ylabel('Inertia')
plt.title('Elbow Method')
plt.show()

# Look for the "elbow" where inertia stops decreasing rapidly
```

### When to Use K-Means
```
Use when:
- You know number of clusters
- Clusters are spherical
- Data is numerical

Don't use when:
- Clusters have irregular shapes
- You don't know K
- Data has many outliers
```

---

## 3. Dimensionality Reduction (PCA)

### Why Reduce Dimensions?
```
- Visualization (2D/3D)
- Speed up training
- Remove noise
- Avoid curse of dimensionality
```

### How PCA Works
```
1. Find directions of maximum variance
2. Project data onto these directions
3. Keep top K components

Original (100 features) → PCA → Reduced (10 features)
```

### Python Implementation
```python
from sklearn.decomposition import PCA
from sklearn.preprocessing import StandardScaler

# Scale data
scaler = StandardScaler()
X_scaled = scaler.fit_transform(X)

# Apply PCA
pca = PCA(n_components=2)  # Reduce to 2 dimensions
X_pca = pca.fit_transform(X_scaled)

print(f"Original shape: {X.shape}")
print(f"Reduced shape: {X_pca.shape}")
print(f"Explained variance ratio: {pca.explained_variance_ratio_}")
print(f"Total variance explained: {sum(pca.explained_variance_ratio_):.2f}")

# Visualize
plt.scatter(X_pca[:, 0], X_pca[:, 1], c=labels, cmap='viridis')
plt.title('PCA Visualization')
plt.show()
```

### Choosing Number of Components
```python
# Explained variance by each component
pca_full = PCA()
pca_full.fit(X_scaled)

cumulative_variance = np.cumsum(pca_full.explained_variance_ratio_)

plt.plot(range(1, len(cumulative_variance) + 1), cumulative_variance, 'bo-')
plt.xlabel('Number of Components')
plt.ylabel('Cumulative Variance Explained')
plt.title('Variance Explained by Components')
plt.axhline(y=0.95, color='r', linestyle='--', label='95% variance')
plt.legend()
plt.show()

# Choose number of components that explain 95% variance
```

---

## 4. Feature Engineering

### What is Feature Engineering?
```
Creating new features from existing data
to improve model performance.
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

## 5. Encoding Categorical Variables

### Label Encoding
```python
from sklearn.preprocessing import LabelEncoder

le = LabelEncoder()
df['department_encoded'] = le.fit_transform(df['department'])

# Result: IT=1, HR=0, Sales=2
```

### One-Hot Encoding
```python
# Pandas
df_onehot = pd.get_dummies(df, columns=['department'])

# Sklearn
from sklearn.preprocessing import OneHotEncoder

ohe = OneHotEncoder(sparse=False)
department_encoded = ohe.fit_transform(df[['department']])
```

### Target Encoding
```python
# For high-cardinality categorical features
target_mean = df.groupby('city')['price'].mean()
df['city_encoded'] = df['city'].map(target_mean)
```

### When to Use What?
```
Label Encoding:
- Ordinal data (low < medium < high)
- Tree-based models

One-Hot Encoding:
- Nominal data (no order)
- Linear models, neural networks

Target Encoding:
- High cardinality (many categories)
- When categories have different target means
```

---

## 6. Handling Outliers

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

---

## 7. Feature Selection

### Why Select Features?
```
- Reduce overfitting
- Improve accuracy
- Reduce training time
- Better interpretability
```

### Methods

#### 1. Correlation Analysis
```python
import seaborn as sns

# Correlation matrix
corr_matrix = df.corr()

# Visualize
plt.figure(figsize=(10, 8))
sns.heatmap(corr_matrix, annot=True, cmap='coolwarm')
plt.title('Correlation Matrix')
plt.show()

# Remove highly correlated features (>0.9)
def remove_correlated_features(df, threshold=0.9):
    corr_matrix = df.corr().abs()
    upper = corr_matrix.where(
        np.triu(np.ones(corr_matrix.shape), k=1).astype(bool)
    )
    to_drop = [column for column in upper.columns if any(upper[column] > threshold)]
    return df.drop(to_drop, axis=1)
```

#### 2. Feature Importance (Tree-based)
```python
from sklearn.ensemble import RandomForestClassifier

rf = RandomForestClassifier(n_estimators=100)
rf.fit(X_train, y_train)

importances = rf.feature_importances_
feature_names = X.columns

# Plot
plt.figure(figsize=(10, 6))
plt.barh(feature_names, importances)
plt.xlabel('Importance')
plt.title('Feature Importance')
plt.show()

# Select top K features
top_k = 10
top_features = feature_names[np.argsort(importances)[-top_k:]]
```

#### 3. Recursive Feature Elimination (RFE)
```python
from sklearn.feature_selection import RFE

rfe = RFE(estimator=rf, n_features_to_select=10)
rfe.fit(X_train, y_train)

selected_features = feature_names[rfe.support_]
print(f"Selected features: {selected_features}")
```

#### 4. Mutual Information
```python
from sklearn.feature_selection import mutual_info_classif

mi_scores = mutual_info_classif(X_train, y_train)
mi_scores = pd.Series(mi_scores, index=feature_names)
mi_scores.sort_values(ascending=False).plot(kind='bar')
plt.title('Mutual Information Scores')
plt.show()
```

---

## 8. Feature Scaling

### Why Scale Features?
```
Distance-based algorithms (KNN, SVM, Neural Networks)
need features on the same scale.

Example:
- Age: 25-65
- Salary: 30000-100000

Without scaling, salary dominates distance calculations.
```

### Methods

#### StandardScaler (Z-score)
```python
from sklearn.preprocessing import StandardScaler

scaler = StandardScaler()
X_scaled = scaler.fit_transform(X_train)

# Result: mean=0, std=1
```

#### MinMaxScaler
```python
from sklearn.preprocessing import MinMaxScaler

scaler = MinMaxScaler()
X_scaled = scaler.fit_transform(X_train)

# Result: values between 0 and 1
```

#### RobustScaler (Outliers)
```python
from sklearn.preprocessing import RobustScaler

scaler = RobustScaler()
X_scaled = scaler.fit_transform(X_train)

# Uses median and IQR, robust to outliers
```

### When to Use What?
```
StandardScaler:
- Normally distributed data
- No outliers

MinMaxScaler:
- Bounded range needed
- No outliers

RobustScaler:
- Data with outliers
```

---

## 9. ML Pipelines

### Why Pipelines?
```
- Prevent data leakage
- Organize workflow
- Easy reproducibility
- Clean code
```

### Basic Pipeline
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

### Column Transformer (Different preprocessing for different columns)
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

### Complete ML Pipeline Example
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

## 10. Data Leakage Prevention

### What is Data Leakage?
```
When information from outside the training dataset
is used to create the model.

Result: Inflated performance metrics that don't
generalize to new data.
```

### Common Sources

#### 1. Scaling Before Splitting
```python
# WRONG
scaler.fit_transform(X)  # Uses test data statistics
X_train, X_test = train_test_split(X)

# CORRECT
X_train, X_test = train_test_split(X)
scaler.fit_transform(X_train)  # Only training data
scaler.transform(X_test)
```

#### 2. Feature Engineering Before Splitting
```python
# WRONG
df['mean_income'] = df.groupby('department')['income'].transform('mean')
X_train, X_test = train_test_split(df)

# CORRECT
X_train, X_test = train_test_split(df)
mean_income = X_train.groupby('department')['income'].mean()
X_train['mean_income'] = X_train['department'].map(mean_income)
X_test['mean_income'] = X_test['department'].map(mean_income)
```

#### 3. Target Leakage
```python
# WRONG - features that wouldn't be available at prediction time
df['future_purchase'] = df['future_activity'].apply(lambda x: 1 if x > 0 else 0)

# CORRECT - only use features available at prediction time
```

### Prevention with Pipelines
```python
# Pipelines prevent data leakage automatically
pipeline = Pipeline([
    ('scaler', StandardScaler()),  # fit_transform on train, transform on test
    ('classifier', LogisticRegression())
])

pipeline.fit(X_train, y_train)  # scaler.fit_transform(X_train) only
predictions = pipeline.predict(X_test)  # scaler.transform(X_test)
```

---

## 11. Model Persistence

### Save and Load Models

#### Using Joblib
```python
import joblib

# Save
joblib.dump(pipeline, 'model_pipeline.pkl')

# Load
loaded_pipeline = joblib.load('model_pipeline.pkl')

# Use
predictions = loaded_pipeline.predict(X_new)
```

#### Using Pickle
```python
import pickle

# Save
with open('model.pkl', 'wb') as f:
    pickle.dump(pipeline, f)

# Load
with open('model.pkl', 'rb') as f:
    loaded_pipeline = pickle.load(f)
```

### Version Control for Models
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

## 12. Complete ML Project Template

```python
"""
Complete ML Project Template
"""
import numpy as np
import pandas as pd
from sklearn.model_selection import train_test_split, cross_val_score
from sklearn.pipeline import Pipeline
from sklearn.compose import ColumnTransformer
from sklearn.preprocessing import StandardScaler, OneHotEncoder
from sklearn.ensemble import RandomForestClassifier
from sklearn.metrics import accuracy_score, classification_report
import joblib

# 1. Load Data
def load_data(path):
    """Load dataset"""
    return pd.read_csv(path)

# 2. EDA
def explore_data(df):
    """Basic EDA"""
    print("Shape:", df.shape)
    print("\nInfo:")
    print(df.info())
    print("\nDescribe:")
    print(df.describe())
    print("\nMissing values:")
    print(df.isnull().sum())

# 3. Feature Engineering
def engineer_features(df):
    """Create new features"""
    return df

# 4. Preprocessing
def create_preprocessor(numerical_features, categorical_features):
    """Create column transformer"""
    return ColumnTransformer(
        transformers=[
            ('num', StandardScaler(), numerical_features),
            ('cat', OneHotEncoder(drop='first'), categorical_features)
        ]
    )

# 5. Create Pipeline
def create_pipeline(preprocessor, classifier):
    """Create ML pipeline"""
    return Pipeline([
        ('preprocessor', preprocessor),
        ('classifier', classifier)
    ])

# 6. Train and Evaluate
def train_and_evaluate(pipeline, X_train, y_train, X_test, y_test):
    """Train model and evaluate"""
    pipeline.fit(X_train, y_train)
    predictions = pipeline.predict(X_test)
    
    print("Accuracy:", accuracy_score(y_test, predictions))
    print("\nClassification Report:")
    print(classification_report(y_test, predictions))
    
    return pipeline

# 7. Save Model
def save_model(pipeline, path):
    """Save pipeline to disk"""
    joblib.dump(pipeline, path)
    print(f"Model saved to {path}")

# Main
if __name__ == "__main__":
    # Load
    df = load_data('data.csv')
    
    # Explore
    explore_data(df)
    
    # Feature engineering
    df = engineer_features(df)
    
    # Split
    X = df.drop('target', axis=1)
    y = df['target']
    X_train, X_test, y_train, y_test = train_test_split(X, y, test_size=0.2, random_state=42)
    
    # Define features
    numerical = ['num1', 'num2']
    categorical = ['cat1', 'cat2']
    
    # Create pipeline
    preprocessor = create_preprocessor(numerical, categorical)
    pipeline = create_pipeline(preprocessor, RandomForestClassifier())
    
    # Train
    pipeline = train_and_evaluate(pipeline, X_train, y_train, X_test, y_test)
    
    # Save
    save_model(pipeline, 'model.pkl')
```

---

## 13. Interview Questions

1. **What is K-Means?**
   - Partitioning algorithm that assigns points to nearest centroid

2. **How to choose K?**
   - Elbow method, silhouette score, domain knowledge

3. **What is PCA?**
   - Dimensionality reduction by projecting onto principal components

4. **When to use PCA?**
   - High-dimensional data, visualization, speed

5. **What is feature engineering?**
   - Creating new features from existing data

6. **What is data leakage?**
   - Using test data during training

7. **Why use pipelines?**
   - Prevent data leakage, organize workflow, reproducibility

8. **What is ColumnTransformer?**
   - Apply different preprocessing to different columns

9. **How to handle outliers?**
   - Detect (IQR, Z-score), remove, cap, or transform

10. **What is feature selection?**
    - Selecting most relevant features

---

## 14. Exercises

1. Implement K-Means with different K values
2. Apply PCA and visualize results
3. Create interaction features
4. Build a complete pipeline with ColumnTransformer
5. Implement feature selection using multiple methods

---

## 15. Next: Day 8

We'll cover:
- Model Evaluation Metrics
- Advanced Classification
- Time Series Basics
- Model Interpretability

# Day 6 — Classification & Core ML Algorithms

---

## Learning Objectives
- Understand the difference between Regression and Classification
- Master Logistic Regression for classification
- Learn evaluation metrics: Confusion Matrix, Precision, Recall, F1
- Master Decision Trees, Random Forest, XGBoost
- Learn KNN and SVM basics
- Understand Feature Scaling and Cross-Validation
- Practice with a real Customer Churn project

---

## 1. Regression vs Classification

### Regression (Predicting Numbers)
```
Input → Model → Number

Examples:
- House → ₹50 lakh
- Experience → ₹80,000 salary
- Temperature → 32°C
```

### Classification (Predicting Categories)
```
Input → Model → Category

Examples:
- Email → Spam / Not Spam
- Transaction → Fraud / Normal
- Customer → Buy / Don't Buy
- Image → Cat / Dog
```

### Key Difference
```
Regression: Continuous output (numbers)
Classification: Discrete output (categories)
```

---

## 2. Logistic Regression

Despite its name, Logistic Regression is a classification algorithm.

### How It Works
```
Hours studied → Pass / Fail

The model produces a probability:
- 0.95 → Pass
- 0.20 → Fail

Typically:
- probability >= 0.5 → class 1
- probability < 0.5  → class 0
```

### Basic Code
```python
import numpy as np
from sklearn.linear_model import LogisticRegression
from sklearn.model_selection import train_test_split
from sklearn.metrics import accuracy_score

X = np.array([
    [1], [2], [3], [4], [5],
    [6], [7], [8], [9], [10]
])

# 0 = Fail, 1 = Pass
y = np.array([0, 0, 0, 0, 1, 1, 1, 1, 1, 1])

X_train, X_test, y_train, y_test = train_test_split(
    X, y, test_size=0.2, random_state=42
)

model = LogisticRegression()
model.fit(X_train, y_train)

predictions = model.predict(X_test)
accuracy = accuracy_score(y_test, predictions)

print("Predictions:", predictions)
print("Accuracy:", accuracy)
```

### Probability Prediction
```python
# Get probabilities instead of just class
probabilities = model.predict_proba(X_test)
print(probabilities)

# Output:
# [
#     [0.10, 0.90],  → 90% chance of class 1 (Pass)
#     [0.80, 0.20]   → 80% chance of class 0 (Fail)
# ]

# Column 0: Probability of class 0 (Fail)
# Column 1: Probability of class 1 (Pass)
```

---

## 3. Confusion Matrix

Accuracy alone isn't enough. Imagine fraud detection:
- 1000 transactions
- 990 normal
- 10 fraud

A model that predicts everything as normal gets 99% accuracy but detects zero fraud.

### Code
```python
from sklearn.metrics import confusion_matrix

cm = confusion_matrix(y_test, predictions)
print(cm)
```

### Layout
```
                    Predicted
                  Negative  Positive

Actual Negative      TN       FP

Actual Positive      FN       TP

TP = True Positive (correctly predicted positive)
TN = True Negative (correctly predicted negative)
FP = False Positive (incorrectly predicted positive) → Type I Error
FN = False Negative (incorrectly predicted negative) → Type II Error
```

---

## 4. Precision

```
Precision = TP / (TP + FP)
```

**Question:** Of everything the model predicted as positive, how much was actually positive?

```python
from sklearn.metrics import precision_score

precision = precision_score(y_test, predictions)
print(f"Precision: {precision:.4f}")
```

**Example:**
- Model says: 100 transactions are fraud
- Actually: 80 are fraud, 20 are normal
- Precision: 80/100 = 0.80 (80%)

---

## 5. Recall

```
Recall = TP / (TP + FN)
```

**Question:** Of all actual positive cases, how many did the model find?

```python
from sklearn.metrics import recall_score

recall = recall_score(y_test, predictions)
print(f"Recall: {recall:.4f}")
```

**Example:**
- Actual fraud = 100
- Model detected = 80
- Recall: 80%

---

## 6. Precision vs Recall (Interview Question)

### High Precision (Few False Positives)
```
Use when: False positives are costly

Examples:
- Email spam detection
  (Don't want legitimate emails marked as spam)
- Movie recommendations
  (Don't want irrelevant recommendations)
```

### High Recall (Few False Negatives)
```
Use when: False negatives are costly

Examples:
- Cancer screening
  (Don't want to miss cancer)
- Fraud detection
  (Don't want to miss fraud)
- Security threats
  (Don't want to miss threats)
```

### The Trade-off
```
High Precision → Low Recall
High Recall → Low Precision

You can't have both perfect precision and perfect recall.
You must choose based on the problem.
```

---

## 7. F1 Score

F1 combines precision and recall.

```
F1 = 2 × (Precision × Recall) / (Precision + Recall)
```

```python
from sklearn.metrics import f1_score

f1 = f1_score(y_test, predictions)
print(f"F1 Score: {f1:.4f}")
```

**When to use F1:**
- Classes are imbalanced
- You want balance between precision and recall
- Accuracy is misleading

---

## 8. Decision Tree

Decision trees make decisions using conditions.

### How It Works
```
             Experience > 2?
                 /       \
               Yes        No
               /           \
          Salary > 30k     Reject
             /    \
           Yes     No
           /        \
        Hire       Reject
```

### Code
```python
from sklearn.tree import DecisionTreeClassifier

model = DecisionTreeClassifier(random_state=42)
model.fit(X_train, y_train)
predictions = model.predict(X_test)
```

### Advantages
- Easy to understand and visualize
- Handles nonlinear relationships
- Little preprocessing required
- Works with numerical and categorical data

### Disadvantages
- Can easily overfit
- Unstable (small data changes → different tree)
- Biased toward features with more levels

---

## 9. Random Forest

Instead of one decision tree, Random Forest builds many trees and combines predictions.

### How It Works
```
Data
 ↓
Tree 1 → Prediction 1
Tree 2 → Prediction 2
Tree 3 → Prediction 3
...
Tree 100 → Prediction 100
 ↓
Majority Vote
 ↓
Final Prediction
```

### Code
```python
from sklearn.ensemble import RandomForestClassifier

model = RandomForestClassifier(
    n_estimators=100,  # Number of trees
    random_state=42
)
model.fit(X_train, y_train)
predictions = model.predict(X_test)
```

### Why It's Better Than Single Tree
- Reduces overfitting
- More accurate
- More stable
- Handles noise better

---

## 10. K-Nearest Neighbors (KNN)

KNN predicts based on nearby data points.

### How It Works
```
New point arrives
   ↓
Find K nearest points
   ↓
Majority vote
   ↓
Predict class

Example (K=3):
- 2 nearest are Class A
- 1 nearest is Class B
- Prediction: Class A
```

### Code
```python
from sklearn.neighbors import KNeighborsClassifier

model = KNeighborsClassifier(n_neighbors=3)
model.fit(X_train, y_train)
predictions = model.predict(X_test)
```

### Choosing K
- Small K (e.g., 1): Sensitive to noise
- Large K (e.g., 10): Smoother boundaries
- Typical: 3, 5, 7

---

## 11. Support Vector Machine (SVM)

SVM finds the best boundary separating classes.

### How It Works
```
● ● ● ● | ○ ○ ○ ○
● ● ● ● | ○ ○ ○ ○
● ● ● ● | ○ ○ ○ ○
         ↑
     boundary (hyperplane)

Maximize the margin between classes
Support vectors = points closest to boundary
```

### Code
```python
from sklearn.svm import SVC

model = SVC(kernel='rbf')  # rbf, linear, poly
model.fit(X_train, y_train)
predictions = model.predict(X_test)
```

### Kernels
- **linear**: Straight line boundary
- **rbf**: Curved boundary (most common)
- **poly**: Polynomial boundary

---

## 12. XGBoost

XGBoost is a powerful gradient boosting algorithm.

### How It Works
```
Data
 ↓
Tree 1 → Predictions
 ↓
Errors from Tree 1
 ↓
Tree 2 → Try to fix errors
 ↓
Errors from Tree 2
 ↓
Tree 3 → Try to fix errors
 ↓
Final prediction = Sum of all trees
```

### Code
```python
from xgboost import XGBClassifier

model = XGBClassifier(
    n_estimators=100,
    max_depth=3,
    learning_rate=0.1
)
model.fit(X_train, y_train)
predictions = model.predict(X_test)
```

### Why XGBoost is Popular
- Often wins ML competitions
- Very fast
- Handles missing values
- Built-in regularization
- Works well with tabular data

---

## 13. Feature Scaling

Some algorithms work better when features are on the same scale.

### Code
```python
from sklearn.preprocessing import StandardScaler

# Scale features
scaler = StandardScaler()
X_train_scaled = scaler.fit_transform(X_train)
X_test_scaled = scaler.transform(X_test)  # Don't fit on test!
```

### When to Scale
```
Need scaling:
- KNN (distance-based)
- SVM (distance-based)
- Neural Networks
- Linear/Logistic Regression (with regularization)

Don't need scaling:
- Decision Trees
- Random Forest
- XGBoost
```

### Important: Data Leakage
```python
# WRONG - causes data leakage
scaler.fit_transform(X_test)

# CORRECT - fit only on training data
scaler.fit(X_train)
X_train_scaled = scaler.transform(X_train)
X_test_scaled = scaler.transform(X_test)
```

---

## 14. Cross Validation

Instead of one train/test split, use multiple folds.

### Code
```python
from sklearn.model_selection import cross_val_score

scores = cross_val_score(model, X, y, cv=5)
print(scores)        # [0.85, 0.90, 0.88, 0.92, 0.87]
print(scores.mean()) # 0.884
```

### How It Works
```
Dataset
   ↓
Fold 1: Train on 2-5, Test on 1 → Score 1
Fold 2: Train on 1,3-5, Test on 2 → Score 2
Fold 3: Train on 1-2,4-5, Test on 3 → Score 3
Fold 4: Train on 1-3,5, Test on 4 → Score 4
Fold 5: Train on 1-4, Test on 5 → Score 5
   ↓
Average score = More robust estimate
```

---

## 15. Hyperparameter Tuning

Parameters learned by the model vs hyperparameters you choose.

### Grid Search
```python
from sklearn.model_selection import GridSearchCV

# Define parameter grid
param_grid = {
    "n_estimators": [50, 100, 200],
    "max_depth": [3, 5, 10],
    "learning_rate": [0.01, 0.1, 0.2]
}

# Grid search
grid = GridSearchCV(
    XGBClassifier(),
    param_grid,
    cv=5,
    scoring='accuracy'
)
grid.fit(X_train, y_train)

print(grid.best_params_)
print(grid.best_score_)
```

---

## 16. Complete Classification Pipeline

```python
import numpy as np
import pandas as pd
from sklearn.model_selection import train_test_split, cross_val_score
from sklearn.preprocessing import StandardScaler
from sklearn.linear_model import LogisticRegression
from sklearn.tree import DecisionTreeClassifier
from sklearn.ensemble import RandomForestClassifier
from xgboost import XGBClassifier
from sklearn.metrics import accuracy_score, precision_score, recall_score, f1_score

# Create dataset
np.random.seed(42)
n_samples = 200

X = np.column_stack([
    np.random.randint(18, 65, n_samples),      # age
    np.random.randint(100, 2000, n_samples),    # monthly_spending
    np.random.randint(1, 60, n_samples),        # months_with_company
    np.random.randint(0, 10, n_samples)         # support_calls
])

# Create target (churn)
churn_probability = (X[:, 3] / 10) * 0.4 + (1 - X[:, 2] / 60) * 0.3 + np.random.random(n_samples) * 0.3
y = (churn_probability > 0.5).astype(int)

# Split
X_train, X_test, y_train, y_test = train_test_split(
    X, y, test_size=0.2, random_state=42
)

# Scale features
scaler = StandardScaler()
X_train_scaled = scaler.fit_transform(X_train)
X_test_scaled = scaler.transform(X_test)

# Models
models = {
    "Logistic Regression": LogisticRegression(),
    "Decision Tree": DecisionTreeClassifier(random_state=42),
    "Random Forest": RandomForestClassifier(n_estimators=100, random_state=42),
    "XGBoost": XGBClassifier(n_estimators=100, random_state=42)
}

# Compare models
results = []
for name, model in models.items():
    # Train
    model.fit(X_train_scaled, y_train)
    
    # Predict
    predictions = model.predict(X_test_scaled)
    
    # Evaluate
    results.append({
        "Model": name,
        "Accuracy": accuracy_score(y_test, predictions),
        "Precision": precision_score(y_test, predictions),
        "Recall": recall_score(y_test, predictions),
        "F1": f1_score(y_test, predictions)
    })

# Display results
df_results = pd.DataFrame(results)
print(df_results.to_string(index=False))
```

---

## 17. Model Comparison

| Algorithm | Type | Pros | Cons | When to Use |
|-----------|------|------|------|-------------|
| Logistic Regression | Classification | Simple, interpretable | Linear boundaries | Baseline model |
| Decision Tree | Both | Easy to understand | Overfits easily | When explainability matters |
| Random Forest | Both | Robust, accurate | Less interpretable | General purpose |
| XGBoost | Both | Very accurate, fast | Complex | Tabular data, competitions |
| KNN | Both | Simple, no training | Slow prediction | Small datasets |
| SVM | Both | Good with high dimensions | Slow on large data | Text classification |

---

## 18. Interview Questions

### Q1: Regression vs classification?
**Answer:** Regression predicts numbers, classification predicts categories.

### Q2: Why isn't accuracy always enough?
**Answer:** Class imbalance, different costs of errors.

### Q3: Precision vs recall?
**Answer:**
- Precision: Of predicted positives, how many correct?
- Recall: Of actual positives, how many found?

### Q4: What is overfitting?
**Answer:** Model memorizes training data, performs poorly on new data.

### Q5: Random Forest vs Decision Tree?
**Answer:** Random Forest reduces overfitting by combining many trees.

### Q6: Random Forest vs XGBoost?
**Answer:**
- Random Forest: parallel, robust
- XGBoost: sequential, often more accurate

### Q7: What is feature scaling?
**Answer:** Making features on same scale for distance-based algorithms.

### Q8: What is data leakage?
**Answer:** Using test data during training, leading to inflated performance.

### Q9: What is cross-validation?
**Answer:** Multiple train/test splits for robust evaluation.

### Q10: Parameter vs hyperparameter?
**Answer:**
- Parameters: learned by model
- Hyperparameters: set before training

---

## 19. Exercises

1. Build a spam classifier
2. Build a customer churn predictor
3. Compare all algorithms on the same dataset
4. Implement cross-validation
5. Perform hyperparameter tuning with GridSearchCV

---

## 20. Day 6 Assignment

Build a customer churn classifier:

```python
# Dataset
X = [
    [25, 500, 12, 1],
    [40, 1500, 3, 8],
    [30, 700, 24, 2],
    [50, 2000, 2, 10],
    ...
]

# Features: age, monthly_spending, months_with_company, support_calls
# Target: churn (0=stays, 1=leaves)

# Tasks:
# 1. Train Logistic Regression
# 2. Train Decision Tree
# 3. Train Random Forest
# 4. Train XGBoost
# 5. Compare: Accuracy, Precision, Recall, F1
```

---

## Next: Day 7

We'll cover:
- Unsupervised Learning (K-Means, PCA)
- Feature Engineering
- ML Pipelines
- Data Leakage Prevention
- Model Persistence

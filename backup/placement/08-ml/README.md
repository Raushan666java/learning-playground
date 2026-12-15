# 08 — Machine Learning (10 chapters)

## Algorithms to Implement From Scratch

| Algorithm | File | Key Concept |
|-----------|------|-------------|
| Linear Regression | `practice/linear-regression.py` | Normal equation, gradient descent |
| Logistic Regression | `practice/logistic-regression.py` | Sigmoid, cross-entropy |
| Decision Tree | `practice/decision-tree.py` | Gini impurity, entropy |
| SVM | `practice/svm.py` | Hinge loss, kernel trick |
| K-Means | `practice/kmeans.py` | Expectation-Maximization |
| PCA | `practice/pca.py` | Eigenvalues, variance |

## Quick Reference

```python
from sklearn.linear_model import LinearRegression
model = LinearRegression()
model.fit(X_train, y_train)
y_pred = model.predict(X_test)
```

## Practice

```powershell
cd placement/08-ml/practice
python linear-regression.py
# Compare your implementation with sklearn
```

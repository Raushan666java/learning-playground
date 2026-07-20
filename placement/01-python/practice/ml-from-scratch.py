"""
ML Algorithms from Scratch — Practice Template
Implement each algorithm without using sklearn
"""

import math
import random

# === 1. Linear Regression ===
class LinearRegression:
    def __init__(self, learning_rate=0.01, epochs=1000):
        self.lr = learning_rate
        self.epochs = epochs
        self.weights = None
        self.bias = None
    
    def fit(self, X, y):
        n_samples, n_features = len(X), len(X[0])
        self.weights = [0.0] * n_features
        self.bias = 0.0
        
        for _ in range(self.epochs):
            # TODO: Implement gradient descent
            # 1. Predict: y_pred = X @ weights + bias
            # 2. Compute error: y_pred - y
            # 3. Update: weights -= lr * (1/n) * X.T @ error
            # 4. Update: bias -= lr * (1/n) * sum(error)
            pass
    
    def predict(self, X):
        # TODO: Return X @ weights + bias
        pass

# === 2. Logistic Regression ===
class LogisticRegression:
    def __init__(self, learning_rate=0.01, epochs=1000):
        self.lr = learning_rate
        self.epochs = epochs
        self.weights = None
        self.bias = None
    
    def _sigmoid(self, z):
        return 1 / (1 + math.exp(-z))
    
    def fit(self, X, y):
        # TODO: Implement gradient descent for logistic regression
        # Use sigmoid for prediction, cross-entropy loss
        pass
    
    def predict(self, X, threshold=0.5):
        # TODO: Return 0 or 1 based on threshold
        pass

# === 3. K-Means Clustering ===
class KMeans:
    def __init__(self, k=3, max_iters=100):
        self.k = k
        self.max_iters = max_iters
        self.centroids = []
    
    def _distance(self, a, b):
        return math.sqrt(sum((x - y) ** 2 for x, y in zip(a, b)))
    
    def fit(self, X):
        # TODO:
        # 1. Initialize k random centroids
        # 2. Assign each point to nearest centroid
        # 3. Update centroids to mean of assigned points
        # 4. Repeat until convergence
        pass
    
    def predict(self, X):
        # TODO: Return cluster assignments
        pass

# === Test ===
if __name__ == "__main__":
    # Linear Regression Test
    X = [[1], [2], [3], [4], [5]]
    y = [2, 4, 6, 8, 10]
    model = LinearRegression()
    model.fit(X, y)
    print(f"Predict(6) = {model.predict([[6]])}")  # Should be ~12
    
    # Logistic Regression Test
    X = [[1], [2], [3], [10], [11], [12]]
    y = [0, 0, 0, 1, 1, 1]
    model = LogisticRegression()
    model.fit(X, y)
    print(f"Predict(5) = {model.predict([[5]])}")  # Should be 0
    print(f"Predict(15) = {model.predict([[15]])}")  # Should be 1
    
    # K-Means Test
    X = [(1, 1), (2, 1), (1, 2), (10, 10), (11, 10), (10, 11)]
    model = KMeans(k=2)
    model.fit(X)
    print(f"Cluster for (0, 0): {model.predict([(0, 0)])}")
    print(f"Cluster for (20, 20): {model.predict([(20, 20)])}")

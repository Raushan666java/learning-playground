"""
Linear Regression — From Scratch + sklearn Comparison
"""
import numpy as np

class LinearRegressionScratch:
    """Linear Regression using Normal Equation"""
    
    def fit(self, X, y):
        # Add bias term (column of 1s)
        X_b = np.c_[np.ones((X.shape[0], 1)), X]
        # Normal Equation: theta = (X^T * X)^-1 * X^T * y
        theta = np.linalg.inv(X_b.T @ X_b) @ X_b.T @ y
        self.intercept_ = theta[0]
        self.coef_ = theta[1:]
        return self
    
    def predict(self, X):
        X_b = np.c_[np.ones((X.shape[0], 1)), X]
        return X_b @ np.r_[self.intercept_, self.coef_]


class LinearRegressionGD(LinearRegressionScratch):
    """Linear Regression using Gradient Descent"""
    
    def __init__(self, learning_rate=0.01, n_iters=1000):
        self.lr = learning_rate
        self.n_iters = n_iters
    
    def fit(self, X, y):
        n_samples, n_features = X.shape
        self.coef_ = np.zeros(n_features)
        self.intercept_ = 0
        
        for _ in range(self.n_iters):
            y_pred = self.predict(X)
            error = y_pred - y
            
            # Gradient descent
            self.coef_ -= self.lr * (2/n_samples) * (X.T @ error)
            self.intercept_ -= self.lr * (2/n_samples) * np.sum(error)
        
        return self


# === Test ===
if __name__ == "__main__":
    from sklearn.linear_model import LinearRegression as SklearnLR
    from sklearn.metrics import mean_squared_error
    
    # Generate sample data
    np.random.seed(42)
    X = 2 * np.random.rand(100, 1)
    y = 4 + 3 * X + np.random.randn(100, 1)
    
    # Scratch (Normal Equation)
    lr1 = LinearRegressionScratch().fit(X, y)
    pred1 = lr1.predict(X)
    
    # Scratch (Gradient Descent)
    lr2 = LinearRegressionGD(lr=0.1, n_iters=1000).fit(X, y)
    pred2 = lr2.predict(X)
    
    # sklearn
    lr3 = SklearnLR().fit(X, y)
    pred3 = lr3.predict(X)
    
    print(f"Normal Eq:   MSE={mean_squared_error(y, pred1):.6f}, w={lr1.coef_[0][0]:.4f}, b={lr1.intercept_[0]:.4f}")
    print(f"Grad Desc:   MSE={mean_squared_error(y, pred2):.6f}, w={lr2.coef_[0][0]:.4f}, b={lr2.intercept_:.4f}")
    print(f"sklearn:     MSE={mean_squared_error(y, pred3):.6f}, w={lr3.coef_[0][0]:.4f}, b={lr3.intercept_:.4f}")

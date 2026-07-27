"""
Logistic Regression — From Scratch + sklearn Comparison
Binary classification using gradient descent with sigmoid activation.
Cross-entropy loss optimized via batch gradient descent.
No external dependencies beyond numpy and sklearn for evaluation.
"""

import numpy as np

class LogisticRegressionScratch:
    """
    Logistic Regression implementation using Gradient Descent.
    Uses sigmoid function to squash linear outputs into [0,1] probability range.
    Cross-entropy (log) loss is minimized during training.
    """

    def __init__(self, learning_rate=0.01, n_iters=1000, verbose=True):
        self.lr = learning_rate
        self.n_iters = n_iters
        self.verbose = verbose
        self.coef_ = None
        self.intercept_ = None
        self.loss_history = []

    def _sigmoid(self, z):
        return 1 / (1 + np.exp(-np.clip(z, -500, 500)))

    def _binary_cross_entropy(self, y_true, y_pred):
        eps = 1e-8
        return -np.mean(y_true * np.log(y_pred + eps) + (1 - y_true) * np.log(1 - y_pred + eps))

    def fit(self, X, y):
        n_samples, n_features = X.shape
        self.coef_ = np.zeros(n_features)
        self.intercept_ = 0.0

        for i in range(self.n_iters):
            linear = X @ self.coef_ + self.intercept_
            y_pred = self._sigmoid(linear)
            error = y_pred - y
            dw = (1 / n_samples) * (X.T @ error)
            db = (1 / n_samples) * np.sum(error)
            self.coef_ -= self.lr * dw
            self.intercept_ -= self.lr * db

            loss = self._binary_cross_entropy(y, y_pred)
            self.loss_history.append(loss)
            if self.verbose and i % 200 == 0:
                print(f"  Iter {i:4d}, Loss: {loss:.6f}")

        return self

    def predict_proba(self, X):
        linear = X @ self.coef_ + self.intercept_
        return self._sigmoid(linear)

    def predict(self, X, threshold=0.5):
        return (self.predict_proba(X) >= threshold).astype(int)

    def score(self, X, y):
        return np.mean(self.predict(X) == y)


if __name__ == "__main__":
    from sklearn.linear_model import LogisticRegression as SklearnLR
    from sklearn.metrics import (
        accuracy_score, precision_score, recall_score, f1_score,
        roc_auc_score, confusion_matrix,
    )
    from sklearn.model_selection import train_test_split
    from sklearn.preprocessing import StandardScaler

    print("=" * 60)
    print("  Logistic Regression — From Scratch Demo")
    print("=" * 60)

    np.random.seed(42)
    n_samples = 1000

    # Generate two clusters for binary classification
    X1 = np.random.randn(n_samples // 2, 3) + np.array([1.5, 1.5, 1.0])
    X2 = np.random.randn(n_samples // 2, 3) + np.array([-1.5, -1.5, -1.0])
    X = np.vstack([X1, X2])
    y = np.hstack([np.ones(n_samples // 2), np.zeros(n_samples // 2)])

    # Split and standardize
    X_train, X_test, y_train, y_test = train_test_split(X, y, test_size=0.25, random_state=42)
    scaler = StandardScaler()
    X_train = scaler.fit_transform(X_train)
    X_test = scaler.transform(X_test)

    print(f"\nDataset: {n_samples} samples, 3 features")
    print(f"  Train size: {len(X_train)}, Test size: {len(X_test)}")

    # Scratch implementation
    print("\n--- Training: Scratch Logistic Regression ---")
    lr_scratch = LogisticRegressionScratch(learning_rate=0.1, n_iters=1000, verbose=True)
    lr_scratch.fit(X_train, y_train)
    pred_scratch = lr_scratch.predict(X_test)
    proba_scratch = lr_scratch.predict_proba(X_test)

    # sklearn implementation
    print("\n--- Training: sklearn Logistic Regression ---")
    lr_sk = SklearnLR(max_iter=1000, C=1.0, solver='lbfgs', random_state=42)
    lr_sk.fit(X_train, y_train)
    pred_sk = lr_sk.predict(X_test)
    proba_sk = lr_sk.predict_proba(X_test)[:, 1]

    # Evaluation
    print(f"\n{'=' * 60}")
    print(f"{'Metric':<20} {'Scratch':>12} {'sklearn':>12} {'Match':>10}")
    print(f"{'-' * 54}")
    acc_s = accuracy_score(y_test, pred_scratch)
    acc_sk = accuracy_score(y_test, pred_sk)
    prec_s = precision_score(y_test, pred_scratch)
    prec_sk = precision_score(y_test, pred_sk)
    rec_s = recall_score(y_test, pred_scratch)
    rec_sk = recall_score(y_test, pred_sk)
    f1_s = f1_score(y_test, pred_scratch)
    f1_sk = f1_score(y_test, pred_sk)
    auc_s = roc_auc_score(y_test, proba_scratch)
    auc_sk = roc_auc_score(y_test, proba_sk)

    print(f"{'Accuracy':<20} {acc_s:>12.4f} {acc_sk:>12.4f} {'✓' if abs(acc_s - acc_sk) < 0.05 else '✗':>10}")
    print(f"{'Precision':<20} {prec_s:>12.4f} {prec_sk:>12.4f} {'✓' if abs(prec_s - prec_sk) < 0.05 else '✗':>10}")
    print(f"{'Recall':<20} {rec_s:>12.4f} {rec_sk:>12.4f} {'✓' if abs(rec_s - rec_sk) < 0.05 else '✗':>10}")
    print(f"{'F1-Score':<20} {f1_s:>12.4f} {f1_sk:>12.4f} {'✓' if abs(f1_s - f1_sk) < 0.05 else '✗':>10}")
    print(f"{'ROC-AUC':<20} {auc_s:>12.4f} {auc_sk:>12.4f} {'✓' if abs(auc_s - auc_sk) < 0.05 else '✗':>10}")
    print(f"{'=' * 60}")

    # Confusion matrices
    cm_s = confusion_matrix(y_test, pred_scratch)
    cm_sk = confusion_matrix(y_test, pred_sk)
    print(f"\nConfusion Matrix (Scratch):")
    print(f"  TN={cm_s[0,0]:3d}  FP={cm_s[0,1]:3d}")
    print(f"  FN={cm_s[1,0]:3d}  TP={cm_s[1,1]:3d}")
    print(f"\nConfusion Matrix (sklearn):")
    print(f"  TN={cm_sk[0,0]:3d}  FP={cm_sk[0,1]:3d}")
    print(f"  FN={cm_sk[1,0]:3d}  TP={cm_sk[1,1]:3d}")

    # Learned parameters
    print(f"\nLearned Weights (scratch):")
    for i, w in enumerate(lr_scratch.coef_):
        print(f"  w{i}: {w:.4f}")
    print(f"  bias: {lr_scratch.intercept_:.4f}")

    print(f"\nLearned Weights (sklearn):")
    for i, w in enumerate(lr_sk.coef_[0]):
        print(f"  w{i}: {w:.4f}")
    print(f"  bias: {lr_sk.intercept_[0]:.4f}")

    # Prediction demo
    sample = np.array([[0.5, -0.3, 0.8]])
    sample_scaled = scaler.transform(sample)
    print(f"\nSample prediction: {sample[0]}")
    print(f"  Scratch: P(y=1) = {lr_scratch.predict_proba(sample_scaled)[0]:.4f}, class = {lr_scratch.predict(sample_scaled)[0]}")
    print(f"  sklearn: P(y=1) = {lr_sk.predict_proba(sample_scaled)[0][1]:.4f}, class = {lr_sk.predict(sample_scaled)[0]}")

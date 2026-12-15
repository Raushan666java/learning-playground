"""
Support Vector Machine — From Scratch + sklearn Comparison
Linear SVM trained via subgradient descent on the Hinge loss function.
L2 regularization included to maximize the margin between classes.
"""

import numpy as np


class SVMScratch:
    """
    Linear Support Vector Machine using Subgradient Descent.
    Minimizes: lambda/2 * ||w||^2 + mean(max(0, 1 - y * (X.w + b)))
    First term = L2 regularization (margin maximization)
    Second term = Hinge loss (classification error)
    """

    def __init__(self, learning_rate=0.001, lambda_param=0.01, n_iters=1000, verbose=True):
        self.lr = learning_rate
        self.lambda_param = lambda_param
        self.n_iters = n_iters
        self.verbose = verbose
        self.coef_ = None
        self.intercept_ = None
        self.loss_history = []

    def _hinge_loss(self, margins):
        losses = np.maximum(0, 1 - margins)
        return np.mean(losses)

    def _objective(self, y, X):
        margins = y * (X @ self.coef_ + self.intercept_)
        reg = 0.5 * self.lambda_param * (self.coef_ @ self.coef_)
        return reg + self._hinge_loss(margins)

    def fit(self, X, y):
        n_samples, n_features = X.shape
        self.coef_ = np.zeros(n_features)
        self.intercept_ = 0.0

        # Convert labels: {0,1} -> {-1,+1}
        y_ = np.where(y <= 0, -1.0, 1.0)

        for i in range(self.n_iters):
            margins = y_ * (X @ self.coef_ + self.intercept_)
            misclassified = margins < 1.0

            # Subgradients
            dw = self.lambda_param * self.coef_
            dw -= (1.0 / n_samples) * (X[misclassified] * y_[misclassified][:, None]).sum(axis=0)
            db = -(1.0 / n_samples) * np.sum(y_[misclassified])

            self.coef_ -= self.lr * dw
            self.intercept_ -= self.lr * db

            loss = self._objective(y_, X)
            self.loss_history.append(loss)

            if self.verbose and i % 200 == 0:
                margin_count = np.sum(misclassified)
                print(f"  Iter {i:4d}, Loss: {loss:.6f}, Misclassified: {margin_count}/{n_samples}")

        return self

    def decision_function(self, X):
        return X @ self.coef_ + self.intercept_

    def predict(self, X):
        return np.where(self.decision_function(X) >= 0, 1, 0)

    def score(self, X, y):
        return np.mean(self.predict(X) == y)

    def margin_width(self):
        return 2.0 / np.linalg.norm(self.coef_) if np.linalg.norm(self.coef_) > 0 else 0.0


if __name__ == "__main__":
    from sklearn.svm import SVC
    from sklearn.metrics import (
        accuracy_score, precision_score, recall_score, f1_score,
        confusion_matrix, classification_report,
    )
    from sklearn.model_selection import train_test_split
    from sklearn.preprocessing import StandardScaler

    print("=" * 60)
    print("  SVM — From Scratch Demo (Linear Kernel)")
    print("=" * 60)

    np.random.seed(42)
    n_samples = 400

    # Two well-separated clusters for linear separability
    X1 = np.random.randn(n_samples // 2, 3) * 0.8 + np.array([1.5, 1.5, 1.0])
    X2 = np.random.randn(n_samples // 2, 3) * 0.8 + np.array([-1.5, -1.5, -1.0])
    X = np.vstack([X1, X2])
    y = np.hstack([np.ones(n_samples // 2), np.zeros(n_samples // 2)])

    X_train, X_test, y_train, y_test = train_test_split(X, y, test_size=0.2, random_state=42)

    scaler = StandardScaler()
    X_train_scaled = scaler.fit_transform(X_train)
    X_test_scaled = scaler.transform(X_test)

    print(f"\nDataset: {n_samples} samples, 3 features")
    print(f"  Train: {len(X_train)} samples, Test: {len(X_test)} samples")

    # Scratch
    print("\n--- Training: Scratch SVM ---")
    svm_scratch = SVMScratch(learning_rate=0.01, lambda_param=0.01, n_iters=1000, verbose=True)
    svm_scratch.fit(X_train_scaled, y_train)
    pred_scratch = svm_scratch.predict(X_test_scaled)

    # sklearn (linear kernel for fair comparison)
    print("\n--- Training: sklearn SVM ---")
    svm_sk = SVC(kernel='linear', C=1.0, random_state=42)
    svm_sk.fit(X_train_scaled, y_train)
    pred_sk = svm_sk.predict(X_test_scaled)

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

    print(f"{'Accuracy':<20} {acc_s:>12.4f} {acc_sk:>12.4f} {'✓' if abs(acc_s - acc_sk) < 0.05 else '✗':>10}")
    print(f"{'Precision':<20} {prec_s:>12.4f} {prec_sk:>12.4f} {'✓' if abs(prec_s - prec_sk) < 0.05 else '✗':>10}")
    print(f"{'Recall':<20} {rec_s:>12.4f} {rec_sk:>12.4f} {'✓' if abs(rec_s - rec_sk) < 0.05 else '✗':>10}")
    print(f"{'F1-Score':<20} {f1_s:>12.4f} {f1_sk:>12.4f} {'✓' if abs(f1_s - f1_sk) < 0.05 else '✗':>10}")
    print(f"{'=' * 60}")

    # Confusion matrices
    cm_s = confusion_matrix(y_test, pred_scratch)
    cm_sk = confusion_matrix(y_test, pred_sk)
    print(f"\nConfusion Matrix (Scratch):")
    print(f"  TN={cm_s[0,0]:3d}  FP={cm_s[0,1]:3d}")
    print(f"  FN={cm_s[1,0]:3d}  TP={cm_s[1,1]:3d}")
    print(f"Confusion Matrix (sklearn):")
    print(f"  TN={cm_sk[0,0]:3d}  FP={cm_sk[0,1]:3d}")
    print(f"  FN={cm_sk[1,0]:3d}  TP={cm_sk[1,1]:3d}")

    # Margins
    print(f"\nMargin width (scratch): {svm_scratch.margin_width():.4f}")
    print(f"Support vectors (sklearn): {svm_sk.n_support_}")

    # Learned weights
    print(f"\nWeight vector (scratch): {svm_scratch.coef_}")
    print(f"Weight vector (sklearn):  {svm_sk.coef_[0]}")
    print(f"Bias (scratch): {svm_scratch.intercept_:.4f}")
    print(f"Bias (sklearn):  {svm_sk.intercept_:.4f}")

    # Loss curve summary
    print(f"\nLoss trajectory: {svm_scratch.loss_history[0]:.4f} → {svm_scratch.loss_history[-1]:.4f}")

    # Classification report
    print(f"\n--- Classification Report (Scratch SVM) ---")
    print(classification_report(y_test, pred_scratch, target_names=["Class 0", "Class 1"]))

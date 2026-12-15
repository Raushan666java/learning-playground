"""
Decision Tree — From Scratch + sklearn Comparison
Classification tree using entropy/Gini impurity with recursive splitting,
pre-pruning (max_depth, min_samples_split), and full tree traversal.
"""

import numpy as np
from collections import Counter


class Node:
    """
    A single node in the decision tree.
    Internal nodes store split information; leaf nodes store predicted class.
    """
    def __init__(self, feature=None, threshold=None, left=None, right=None, value=None, gain=None):
        self.feature = feature
        self.threshold = threshold
        self.left = left
        self.right = right
        self.value = value
        self.gain = gain

    def is_leaf(self):
        return self.value is not None


class DecisionTreeScratch:
    """
    Decision Tree for Classification.
    Supports Gini impurity or entropy for split quality measurement.
    Implements recursive binary splitting with configurable stopping criteria.
    """

    def __init__(self, max_depth=5, min_samples_split=2, min_impurity=1e-7, criterion='gini'):
        self.max_depth = max_depth
        self.min_samples_split = min_samples_split
        self.min_impurity = min_impurity
        self.criterion = criterion
        self.tree_ = None
        self.n_features_ = None
        self.n_classes_ = None

    def _impurity(self, y):
        if len(y) == 0:
            return 0.0
        _, counts = np.unique(y, return_counts=True)
        probs = counts / len(y)
        if self.criterion == 'gini':
            return 1.0 - np.sum(probs ** 2)
        elif self.criterion == 'entropy':
            probs = probs[probs > 0]
            return -np.sum(probs * np.log2(probs))
        else:
            raise ValueError(f"Unknown criterion: {self.criterion}")

    def _information_gain(self, y, y_left, y_right):
        parent_imp = self._impurity(y)
        n = len(y)
        n_l, n_r = len(y_left), len(y_right)
        if n_l == 0 or n_r == 0:
            return 0.0
        weighted = (n_l / n) * self._impurity(y_left) + (n_r / n) * self._impurity(y_right)
        return parent_imp - weighted

    def _best_split(self, X, y):
        best_gain = -1.0
        best_feature = None
        best_threshold = None

        for feature in range(self.n_features_):
            values = X[:, feature]
            unique_values = np.unique(values)
            if len(unique_values) <= 1:
                continue
            values_sorted = np.sort(unique_values)
            thresholds = (values_sorted[:-1] + values_sorted[1:]) / 2.0

            for threshold in thresholds:
                left_mask = values <= threshold
                right_mask = ~left_mask
                if np.sum(left_mask) == 0 or np.sum(right_mask) == 0:
                    continue
                gain = self._information_gain(y, y[left_mask], y[right_mask])
                if gain > best_gain:
                    best_gain = gain
                    best_feature = feature
                    best_threshold = threshold

        return best_feature, best_threshold, best_gain

    def _build_tree(self, X, y, depth=0):
        n_samples = len(y)
        n_classes = len(np.unique(y))

        if (depth >= self.max_depth
                or n_samples < self.min_samples_split
                or n_classes == 1
                or self._impurity(y) < self.min_impurity):
            leaf_value = Counter(y).most_common(1)[0][0]
            return Node(value=leaf_value)

        feature, threshold, gain = self._best_split(X, y)
        if feature is None or gain <= 0:
            leaf_value = Counter(y).most_common(1)[0][0]
            return Node(value=leaf_value)

        left_mask = X[:, feature] <= threshold
        right_mask = ~left_mask

        left_subtree = self._build_tree(X[left_mask], y[left_mask], depth + 1)
        right_subtree = self._build_tree(X[right_mask], y[right_mask], depth + 1)

        return Node(feature=feature, threshold=threshold, left=left_subtree, right=right_subtree, gain=gain)

    def fit(self, X, y):
        self.n_features_ = X.shape[1]
        self.n_classes_ = len(np.unique(y))
        self.tree_ = self._build_tree(X, y)
        return self

    def _traverse(self, x, node):
        if node.is_leaf():
            return node.value
        if x[node.feature] <= node.threshold:
            return self._traverse(x, node.left)
        return self._traverse(x, node.right)

    def predict(self, X):
        return np.array([self._traverse(x, self.tree_) for x in X])

    def predict_proba(self, X):
        predictions = self.predict(X)
        n_classes = self.n_classes_
        proba = np.zeros((len(X), n_classes))
        for i, pred in enumerate(predictions):
            proba[i, int(pred)] = 1.0
        return proba

    def score(self, X, y):
        return np.mean(self.predict(X) == y)

    def _tree_depth(self, node):
        if node.is_leaf():
            return 0
        return 1 + max(self._tree_depth(node.left), self._tree_depth(node.right))

    def _count_nodes(self, node):
        if node.is_leaf():
            return 1
        return 1 + self._count_nodes(node.left) + self._count_nodes(node.right)

    def _print_tree(self, node, indent=""):
        if node.is_leaf():
            print(f"{indent}→ class={node.value}")
        else:
            print(f"{indent}[X{node.feature} <= {node.threshold:.3f}] (gain={node.gain:.4f})")
            print(f"{indent}  ├─ True:")
            self._print_tree(node.left, indent + "  │  ")
            print(f"{indent}  └─ False:")
            self._print_tree(node.right, indent + "     ")

    def print_tree(self):
        self._print_tree(self.tree_)


if __name__ == "__main__":
    from sklearn.tree import DecisionTreeClassifier as SklearnDT
    from sklearn.metrics import accuracy_score, precision_score, recall_score, f1_score, classification_report
    from sklearn.model_selection import train_test_split

    print("=" * 60)
    print("  Decision Tree — From Scratch Demo")
    print("=" * 60)

    np.random.seed(42)

    # Generate synthetic classification data with non-linear boundary
    X = np.random.randn(500, 5)
    y = ((X[:, 0] ** 2 + X[:, 1] * X[:, 2] - X[:, 3] + 0.5 * X[:, 4]) > 0).astype(int)

    X_train, X_test, y_train, y_test = train_test_split(X, y, test_size=0.2, random_state=42)

    print(f"\nDataset: 500 samples, 5 features (non-linear boundary)")
    print(f"  Train: {len(X_train)} samples, Test: {len(X_test)} samples")
    print(f"  Classes: {np.unique(y)}")

    # Scratch implementation
    print("\n--- Training: Scratch Decision Tree ---")
    dt_scratch = DecisionTreeScratch(max_depth=4, min_samples_split=5, criterion='gini')
    dt_scratch.fit(X_train, y_train)
    pred_scratch = dt_scratch.predict(X_test)
    depth_s = dt_scratch._tree_depth(dt_scratch.tree_)
    nodes_s = dt_scratch._count_nodes(dt_scratch.tree_)

    # sklearn implementation
    print("\n--- Training: sklearn Decision Tree ---")
    dt_sk = SklearnDT(max_depth=4, min_samples_split=5, criterion='gini', random_state=42)
    dt_sk.fit(X_train, y_train)
    pred_sk = dt_sk.predict(X_test)

    # Evaluation
    print(f"\n{'=' * 60}")
    print(f"{'Metric':<20} {'Scratch':>12} {'sklearn':>12} {'Agree':>10}")
    print(f"{'-' * 54}")
    acc_s = accuracy_score(y_test, pred_scratch)
    acc_sk = accuracy_score(y_test, pred_sk)
    prec_s = precision_score(y_test, pred_scratch, zero_division=0)
    prec_sk = precision_score(y_test, pred_sk, zero_division=0)
    rec_s = recall_score(y_test, pred_scratch, zero_division=0)
    rec_sk = recall_score(y_test, pred_sk, zero_division=0)
    f1_s = f1_score(y_test, pred_scratch, zero_division=0)
    f1_sk = f1_score(y_test, pred_sk, zero_division=0)

    print(f"{'Accuracy':<20} {acc_s:>12.4f} {acc_sk:>12.4f} {'✓' if abs(acc_s - acc_sk) < 0.05 else '✗':>10}")
    print(f"{'Precision':<20} {prec_s:>12.4f} {prec_sk:>12.4f} {'✓' if abs(prec_s - prec_sk) < 0.05 else '✗':>10}")
    print(f"{'Recall':<20} {rec_s:>12.4f} {rec_sk:>12.4f} {'✓' if abs(rec_s - rec_sk) < 0.05 else '✗':>10}")
    print(f"{'F1-Score':<20} {f1_s:>12.4f} {f1_sk:>12.4f} {'✓' if abs(f1_s - f1_sk) < 0.05 else '✗':>10}")
    print(f"{'=' * 60}")
    print(f"{'Tree Depth':<20} {depth_s:>12} {dt_sk.get_depth():>12}")
    print(f"{'Leaf Nodes':<20} {nodes_s:>12} {dt_sk.get_n_leaves():>12}")

    # Compare predictions agreement
    agreement = np.mean(pred_scratch == pred_sk)
    print(f"\nPrediction agreement: {agreement:.2%}")

    # Detailed report
    print(f"\n--- Classification Report (Scratch) ---")
    print(classification_report(y_test, pred_scratch, target_names=["Class 0", "Class 1"]))

    # Print the tree structure
    print(f"\n--- Trained Tree Structure ---")
    dt_scratch.print_tree()

    # Hyperparameter sensitivity
    print(f"\n--- Depth Impact on Accuracy ---")
    for depth in range(1, 8):
        dt = DecisionTreeScratch(max_depth=depth, min_samples_split=5)
        dt.fit(X_train, y_train)
        train_acc = dt.score(X_train, y_train)
        test_acc = dt.score(X_test, y_test)
        n_nodes = dt._count_nodes(dt.tree_)
        print(f"  depth={depth}: train_acc={train_acc:.4f}, test_acc={test_acc:.4f}, nodes={n_nodes}")

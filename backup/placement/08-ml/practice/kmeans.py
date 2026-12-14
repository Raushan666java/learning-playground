"""
K-Means Clustering — From Scratch + sklearn Comparison
Unsupervised learning using Euclidean distance, random centroid initialization,
multiple restarts, and elbow method for optimal k selection.
"""

import numpy as np


class KMeansScratch:
    """
    K-Means Clustering from scratch.
    Algorithm:
      1. Initialize k centroids randomly from the data
      2. Assign each point to nearest centroid (expectation step)
      3. Recompute centroids as mean of assigned points (maximization step)
      4. Repeat steps 2-3 until convergence or max iterations
    Uses multiple random restarts (n_init) to avoid local optima.
    """

    def __init__(self, n_clusters=3, max_iters=300, n_init=10, tol=1e-4, random_state=None):
        self.n_clusters = n_clusters
        self.max_iters = max_iters
        self.n_init = n_init
        self.tol = tol
        self.random_state = random_state
        self.centroids = None
        self.labels_ = None
        self.inertia_ = None
        self.n_iter_ = 0

    def _euclidean(self, a, b):
        return np.sqrt(np.sum((a - b) ** 2))

    def _compute_distances(self, X, centroids):
        return np.array([[self._euclidean(x, c) for c in centroids] for x in X])

    def _init_centroids(self, X):
        rng = np.random.default_rng(self.random_state)
        indices = rng.choice(X.shape[0], self.n_clusters, replace=False)
        return X[indices].copy()

    def _assign_clusters(self, X, centroids):
        distances = self._compute_distances(X, centroids)
        labels = np.argmin(distances, axis=1)
        inertia = np.sum(np.min(distances, axis=1) ** 2)
        return labels, inertia

    def _update_centroids(self, X, labels):
        centroids = np.zeros((self.n_clusters, X.shape[1]))
        for k in range(self.n_clusters):
            mask = labels == k
            if np.any(mask):
                centroids[k] = np.mean(X[mask], axis=0)
            else:
                centroids[k] = X[np.random.randint(0, len(X))]
        return centroids

    def _run_kmeans(self, X):
        centroids = self._init_centroids(X)
        for iteration in range(self.max_iters):
            labels, inertia = self._assign_clusters(X, centroids)
            new_centroids = self._update_centroids(X, labels)
            shift = np.mean([self._euclidean(new_centroids[i], centroids[i]) for i in range(self.n_clusters)])
            centroids = new_centroids
            if shift < self.tol:
                break
        return centroids, labels, inertia, iteration + 1

    def fit(self, X):
        best_inertia = float('inf')
        best_centroids = None
        best_labels = None
        best_iters = 0

        for init in range(self.n_init):
            centroids, labels, inertia, n_iter = self._run_kmeans(X)
            if inertia < best_inertia:
                best_inertia = inertia
                best_centroids = centroids
                best_labels = labels
                best_iters = n_iter
            if self.random_state is not None:
                self.random_state += 1

        self.centroids = best_centroids
        self.labels_ = best_labels
        self.inertia_ = best_inertia
        self.n_iter_ = best_iters
        return self

    def predict(self, X):
        labels, _ = self._assign_clusters(X, self.centroids)
        return labels

    def fit_predict(self, X):
        self.fit(X)
        return self.labels_

    def cluster_centers_(self):
        return self.centroids


def elbow_method(X, max_k=10, n_init=5, random_state=42):
    """
    Compute inertia for k=1..max_k to identify the optimal number of clusters.
    The "elbow" is the point where adding more clusters yields diminishing returns.
    """
    inertias = []
    for k in range(1, max_k + 1):
        km = KMeansScratch(n_clusters=k, max_iters=200, n_init=n_init, random_state=random_state)
        km.fit(X)
        inertias.append(km.inertia_)
        print(f"  k={k:2d}, inertia={km.inertia_:.4f}, iterations={km.n_iter_}")
    return inertias


def find_elbow(inertias):
    """Simple heuristic: find the point of maximum curvature"""
    deltas = np.diff(inertias)
    accelerations = np.diff(deltas)
    return np.argmax(np.abs(accelerations)) + 2  # +2 because of double diff


if __name__ == "__main__":
    from sklearn.cluster import KMeans as SklearnKMeans
    from sklearn.metrics import adjusted_rand_score, silhouette_score, pairwise_distances

    print("=" * 60)
    print("  K-Means Clustering — From Scratch Demo")
    print("=" * 60)

    np.random.seed(42)

    # Generate 4 spherical clusters
    centers = [[3, 3], [-3, 3], [3, -3], [-3, -3]]
    X = np.vstack([np.random.randn(80, 2) + c for c in centers])

    print(f"\nDataset: {X.shape[0]} samples, {X.shape[1]} features, 4 true clusters")

    # Scratch K-Means
    print("\n--- Training: Scratch K-Means (k=4) ---")
    km_scratch = KMeansScratch(n_clusters=4, max_iters=300, n_init=10, random_state=42)
    km_scratch.fit(X)
    pred_scratch = km_scratch.labels_

    # sklearn K-Means
    print("\n--- Training: sklearn K-Means (k=4) ---")
    km_sk = SklearnKMeans(n_clusters=4, n_init=10, random_state=42)
    km_sk.fit(X)
    pred_sk = km_sk.labels_

    # Evaluation
    print(f"\n{'=' * 60}")
    print(f"{'Metric':<30} {'Scratch':>12} {'sklearn':>12}")
    print(f"{'-' * 54}")

    ari = adjusted_rand_score(pred_scratch, pred_sk)
    sil_s = silhouette_score(X, pred_scratch)
    sil_sk = silhouette_score(X, pred_sk)

    print(f"{'Inertia (SSE)':<30} {km_scratch.inertia_:>12.4f} {km_sk.inertia_:>12.4f}")
    print(f"{'Silhouette Score':<30} {sil_s:>12.4f} {sil_sk:>12.4f}")
    print(f"{'Adjusted Rand Index':<30} {ari:>12.4f} {'1.0000':>12}")
    print(f"{'Iterations':<30} {km_scratch.n_iter_:>12} {km_sk.n_iter_:>12}")
    print(f"{'=' * 60}")

    # Centroids
    print(f"\nCentroids (scratch):")
    for i, c in enumerate(km_scratch.centroids):
        print(f"  Cluster {i}: ({c[0]:.4f}, {c[1]:.4f})")
    print(f"Centroids (sklearn):")
    for i, c in enumerate(km_sk.cluster_centers_):
        print(f"  Cluster {i}: ({c[0]:.4f}, {c[1]:.4f})")

    # Cluster sizes
    print(f"\nCluster sizes (scratch):")
    for i in range(km_scratch.n_clusters):
        print(f"  Cluster {i}: {np.sum(km_scratch.labels_ == i)} points")

    # Elbow method
    print(f"\n--- Elbow Method ---")
    inertias = elbow_method(X, max_k=8, n_init=5, random_state=42)
    suggested_k = find_elbow(inertias)
    print(f"\nSuggested k (elbow): {suggested_k}")

    # Within-cluster sum of squares verification
    distances = np.array([[np.linalg.norm(x - c) for c in km_scratch.centroids] for x in X])
    min_dist = np.min(distances, axis=1)
    print(f"\nVerification SSE (scratch): {km_scratch.inertia_:.4f}")
    print(f"Verification SSE (manual): {np.sum(min_dist ** 2):.4f}")

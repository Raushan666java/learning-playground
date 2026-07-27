"""
Principal Component Analysis — From Scratch + sklearn Comparison
Dimensionality reduction via eigenvalue decomposition of the covariance matrix.
Includes explained variance ratio, reconstruction error, and component loadings.
"""

import numpy as np


class PCAScratch:
    """
    Principal Component Analysis from scratch.
    Steps:
      1. Center the data (subtract mean)
      2. Compute the covariance matrix
      3. Perform eigenvalue decomposition
      4. Sort eigenvectors by descending eigenvalues
      5. Select top-k components for projection
    Uses np.linalg.eigh which is faster and more stable than eig for symmetric matrices.
    """

    def __init__(self, n_components=None):
        self.n_components = n_components
        self.components_ = None
        self.explained_variance_ratio_ = None
        self.explained_variance_ = None
        self.mean_ = None
        self.covariance_ = None
        self.eigenvalues_ = None
        self.eigenvectors_ = None

    def fit(self, X):
        self.mean_ = np.mean(X, axis=0)
        X_centered = X - self.mean_
        n_samples = X.shape[0]

        # Covariance matrix (p x p)
        self.covariance_ = (X_centered.T @ X_centered) / (n_samples - 1)

        # Eigenvalue decomposition (returns sorted ascending by default)
        eigenvalues, eigenvectors = np.linalg.eigh(self.covariance_)

        # Sort descending by eigenvalue
        idx = np.argsort(eigenvalues)[::-1]
        eigenvalues = eigenvalues[idx]
        eigenvectors = eigenvectors[:, idx]

        self.eigenvalues_ = eigenvalues
        self.eigenvectors_ = eigenvectors

        if self.n_components is None:
            self.n_components = X.shape[1]

        self.components_ = eigenvectors[:, :self.n_components]
        total_var = np.sum(eigenvalues)
        self.explained_variance_ = eigenvalues[:self.n_components]
        self.explained_variance_ratio_ = eigenvalues[:self.n_components] / total_var

        return self

    def transform(self, X):
        X_centered = X - self.mean_
        return X_centered @ self.components_

    def fit_transform(self, X):
        self.fit(X)
        return self.transform(X)

    def inverse_transform(self, X_transformed):
        return X_transformed @ self.components_.T + self.mean_

    def reconstruct(self, X_transformed):
        return self.inverse_transform(X_transformed)

    def cumulative_variance(self, k=None):
        if k is None:
            k = self.n_components
        return np.sum(self.explained_variance_ratio_[:k])

    def n_components_for_variance(self, variance_threshold=0.95):
        cumsum = np.cumsum(self.explained_variance_ratio_)
        return int(np.searchsorted(cumsum, variance_threshold) + 1)


if __name__ == "__main__":
    from sklearn.decomposition import PCA as SklearnPCA
    from sklearn.datasets import load_digits, load_iris
    from sklearn.metrics import mean_squared_error

    print("=" * 60)
    print("  PCA — From Scratch Demo")
    print("=" * 60)

    # Use Iris dataset (small, well-known)
    data = load_iris()
    X = data.data
    y = data.target
    feature_names = data.feature_names
    target_names = data.target_names

    print(f"\nDataset: Iris ({X.shape[0]} samples, {X.shape[1]} features)")
    print(f"Features: {feature_names}")
    print(f"Classes: {target_names}")

    # Full decomposition (n_components = n_features for full picture)
    print("\n--- Full Eigenvalue Decomposition ---")
    pca_full = PCAScratch(n_components=None).fit(X)
    for i, (ev, evr) in enumerate(zip(pca_full.explained_variance_, pca_full.explained_variance_ratio_)):
        print(f"  PC{i+1}: eigenvalue={ev:.4f}, var_ratio={evr:.4f}, cumulative={pca_full.cumulative_variance(i+1):.4f}")

    # Reduce to 2 components for visualization
    n_components = 2
    print(f"\n--- Reducing to {n_components} components ---")

    # Scratch PCA
    pca_scratch = PCAScratch(n_components=n_components).fit(X)
    X_reduced = pca_scratch.transform(X)
    X_reconstructed = pca_scratch.reconstruct(X_reduced)

    # sklearn PCA
    pca_sk = SklearnPCA(n_components=n_components).fit(X)
    X_reduced_sk = pca_sk.transform(X)
    X_reconstructed_sk = pca_sk.inverse_transform(X_reduced_sk)

    # Comparison
    print(f"\n{'=' * 60}")
    print(f"{'Metric':<30} {'Scratch':>12} {'sklearn':>12}")
    print(f"{'-' * 54}")

    for i in range(n_components):
        print(f"{f'Explained Variance PC{i+1}':<30} {pca_scratch.explained_variance_ratio_[i]:>12.4f} {pca_sk.explained_variance_ratio_[i]:>12.4f}")

    print(f"{'Cumulative Variance':<30} {pca_scratch.cumulative_variance():>12.4f} {np.sum(pca_sk.explained_variance_ratio_):>12.4f}")

    recon_err_s = mean_squared_error(X, X_reconstructed)
    recon_err_sk = mean_squared_error(X, X_reconstructed_sk)
    print(f"{'Reconstruction MSE':<30} {recon_err_s:>12.6f} {recon_err_sk:>12.6f}")
    print(f"{'=' * 60}")

    # Component loadings (feature contributions to each PC)
    print(f"\nPrincipal Component Loadings:")
    print(f"{'Feature':<20}", end="")
    for i in range(n_components):
        print(f"{f'PC{i+1}':>10}", end="")
    print()
    print("-" * (20 + 10 * n_components))
    for j, fname in enumerate(feature_names):
        print(f"{fname:<20}", end="")
        for i in range(n_components):
            print(f"{pca_scratch.components_[j, i]:>10.4f}", end="")
        print()

    # How many components to retain 95% variance
    k_95 = pca_scratch.n_components_for_variance(0.95)
    print(f"\nComponents needed for 95% variance: {k_95}")

    # Reconstruct with increasing components to show quality
    print(f"\n--- Reconstruction Quality vs Components ---")
    for k in range(1, X.shape[1] + 1):
        pca_k = PCAScratch(n_components=k).fit(X)
        X_rec = pca_k.reconstruct(pca_k.transform(X))
        mse = mean_squared_error(X, X_rec)
        cumvar = pca_k.cumulative_variance()
        print(f"  k={k}: MSE={mse:.6f}, cum_var={cumvar:.4f}")

    # Verify eigenvectors are orthonormal
    print(f"\n--- Verification: Components Orthonormality ---")
    for i in range(n_components):
        for j in range(n_components):
            dot = pca_scratch.components_[:, i] @ pca_scratch.components_[:, j]
            expected = 1.0 if i == j else 0.0
            if abs(dot - expected) > 1e-10:
                print(f"  PC{i+1}·PC{j+1} = {dot:.4f} (expected {expected}) — MISMATCH")

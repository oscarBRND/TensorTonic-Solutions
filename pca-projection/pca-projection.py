import numpy as np

def pca_projection(X: list, k: int) -> list:
    """
    Returns the centered data projected onto the top k components.
    """
    X = np.asarray(X, dtype=float)
    n = X.shape[0]
    X_center = X - X.mean(axis=0)
    C = (X_center.T @ X_center) / (n - 1)

    eigenvalues, eigenvectors = np.linalg.eigh(C)
    ordre = np.argsort(eigenvalues)[::-1]   # ordre décroissant
    W = eigenvectors[:, ordre[:k]]          # colonnes = composantes

    return (X_center @ W).tolist()
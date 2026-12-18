import numpy as np

def ridge_regression(X: list, y: list, lam: float) -> list:
    """
    Returns the ridge-regression weight vector.
    """
    n = len(X[0])
    X = np.asarray(X)
    y = np.asarray(y)
    I = np.eye(n)

    return (np.linalg.inv((X.T @ X + lam*I))@X.T)@y
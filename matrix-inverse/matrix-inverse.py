import numpy as np

def matrix_inverse(A: list) -> np.ndarray | None:
    """
    Returns the inverse as a NumPy array, or None.
    """
    A = np.asarray(A)
    if np.linalg.det(A) != 0:
        return np.linalg.inv(np.asarray(A))
    else:
        return None
        

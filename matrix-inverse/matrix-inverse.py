import numpy as np

def matrix_inverse(A: list) -> np.ndarray | None:
    """
    Returns the inverse as a NumPy array, or None.
    """

    A = np.asarray(A, dtype=float)

    if A.ndim != 2 or A.shape[0] != A.shape[1]:
        return None

    n, m = A.shape

    aug = np.concatenate((A, np.eye(n)), axis=1)

    r = 0
    for j in range(m):
        k = None
        max_a_kj = 0.0
        for i in range(r, n):
            if abs(aug[i, j]) > max_a_kj:
                max_a_kj = abs(aug[i, j])
                k = i

        # Singular matrix
        if k is None:
            return None

        # Swap pivot
        if k != r:
            aug[[r, k]] = aug[[k, r]]
        # Normalisation of pivot
        aug[r] = aug[r] / aug[r, j]

        # Simplification of other rows
        for i in range(n):
            if i != r:
                aug[i] = aug[i] - aug[i, j] * aug[r]

        r += 1

    return aug[:, n:]
            
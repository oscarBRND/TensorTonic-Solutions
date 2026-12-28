import numpy as np

def info_nce_loss(Z1: list, Z2: list, temperature: float = 0.1) -> float:
    """
    Returns the loss as a float.
    """
    Z1, Z2 = np.asarray(Z1, dtype=float), np.asarray(Z2, dtype=float)
    S = (Z1 @ Z2.T)/temperature
    N = len(Z1)
    L = 0
    temp = []
    m = []
    for elem in S:
        m.append(np.max(elem))
        temp.append(np.sum(np.exp(elem-m[-1])))
    for i in range(N):
        L += np.log((np.exp(S[i][i] - m[i]))/temp[i])
    return -(1/N) * L
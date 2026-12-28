import numpy as np

def q_learning_update(Q: list, s: int, a: int, r: float, s_next: int, alpha: float, gamma: float) -> np.ndarray:
    """
    Returns a NumPy array with the same shape as Q.
    """
    Q = np.asarray(Q, dtype=float)
    y = r + gamma * max(Q[s_next])
    new_Q = Q
    new_Q[s][a] += alpha * (y - Q[s][a])
    return new_Q
    
    
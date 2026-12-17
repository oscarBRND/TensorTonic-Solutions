import math
import numpy as np

def gelu(x: list) -> np.ndarray:
    """
    Returns a NumPy array with the same shape as x.
    """
    _erf = np.vectorize(math.erf)
    x = np.asarray(x, dtype=float)
    return (x/2) * ( 1 + _erf(x/math.sqrt(2)))
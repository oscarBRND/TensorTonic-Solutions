import math
import numpy as np
from scipy.special import erf

# def gelu(x: list) -> np.ndarray:
#     """
#     Returns a NumPy array with the same shape as x.
#     """
#     _erf = np.vectorize(math.erf)
#     x = np.asarray(x, dtype=float)
#     return (x/2) * ( 1 + _erf(x/math.sqrt(2)))

def gelu(x: list) -> np.ndarray:
    """
    Returns a NumPy array with the same shape as x.
    """
    x = np.asarray(x, dtype = float)
    #erf = np.vectorize(math.erf)
    return x*0.5*(1+erf(x/np.sqrt(2)))
    
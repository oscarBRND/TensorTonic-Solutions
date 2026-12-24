import numpy as np

def entropy_node(y: list[int]) -> float:
    """
    Returns the Shannon entropy as a Python float.
    """
    y = np.asarray(y)
    p = np.unique(y, return_counts=True)[1] / y.size
    
    return - np.sum(p * np.log2(p))
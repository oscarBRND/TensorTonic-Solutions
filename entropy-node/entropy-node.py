import numpy as np

def entropy_node(y: list[int]) -> float:
    """
    Returns the Shannon entropy as a Python float.
    """
    p = np.unique(y, return_counts=True)[1] / len(y)
    
    return - np.sum(p * np.log2(p))
import numpy as np

def recalibrate_after_downsampling(p: list, negative_keep_rate: float) -> np.ndarray:
    """
    Returns the corrected probabilities for a model trained after keeping only a fraction of the negatives.
    """
    return (np.asarray(p)) / (np.asarray(p) + (1-np.asarray(p))/negative_keep_rate)

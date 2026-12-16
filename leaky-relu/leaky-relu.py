import numpy as np

def leaky_relu(x: list | float, alpha: float = 0.01) -> np.ndarray:
    """
    Returns elementwise Leaky ReLU values as a NumPy array matching the input shape.
    """
    result = []
    for elem in x:
        if elem >= 0:
            result.append(elem)
        else:
            result.append(alpha*elem)
    return np.asarray(result)
import numpy as np

def cosine_similarity(a: list, b: list) -> float:
    """
    Returns the cosine similarity as a Python float.
    """
    dot = 0
    norm_a = 0
    norm_b = 0
    for i in range(len(a)):
        norm_a += a[i]**2
        norm_b += b[i]**2
        dot += a[i]*b[i]
    norm_a = np.sqrt(norm_a)
    norm_b = np.sqrt(norm_b)
    if norm_a==0 or norm_b==0:
        return 0.0

    return dot/(norm_a*norm_b)
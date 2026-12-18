import math

def selu(x: list) -> list:
    """
    Returns SELU values. Rounding to four decimal places is optional.
    """
    result = []
    lam = 1.0507
    alpha = 1.6733
    for elem in x:
        if elem>0:
            result.append(lam*elem)
        else:
            result.append(lam*alpha*(math.exp(elem)-1))
    return result
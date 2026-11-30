import numpy as np

def t_test_one_sample(x: list, mu0: float) -> float:
    """
    Returns the t-statistic as a float.
    """
    x = np.asarray(x, float)
    x_mean = np.mean(x)
    x_standard = np.std(x, ddof=1)

    t = (x_mean - mu0)/(x_standard/np.sqrt(len(x)))
    return t 
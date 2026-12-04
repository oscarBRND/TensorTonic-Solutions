import math

def average_pooling_2d(X: list, pool_size: int) -> list:
    """
    Returns non-overlapping average-pooled windows.
    """
    H, W = len(X), len(X[0])
    h_out = math.floor(H/pool_size)
    w_out = math.floor(W/pool_size)

    matrice = [[0 for _ in range(w_out)] for _ in range(h_out)]
    

    for i in range(h_out):
        for j in range(w_out):
            matrice_ij = 0 
            for a in range(pool_size):
                for b in range(pool_size):
                    matrice_ij+=X[i*pool_size + a][j*pool_size + b]
            matrice[i][j] = matrice_ij/(pool_size**2)
    return matrice
        
def simple_moving_average(values: list, window_size: int) -> list:
    """
    Returns the mean of every complete sliding window.
    """
    smooth_serie = []
    n = len(values)
    for i in range(0, n-window_size + 1):
        avg = 0
        for j in range(window_size):
            avg += values[i+j]
        smooth_serie.append(avg/window_size)
    return smooth_serie
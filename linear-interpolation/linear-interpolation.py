def linear_interpolation(values: list) -> list:
    """
    Returns a copy with every missing value interpolated.
    """
    result = []
    for i in range(len(values)):
        if values[i] == None:
            lower, higher = find_known_values(values, i)
            result.append(values[lower] + ((i-lower)/(higher-lower))*(values[higher]-values[lower]))
        else:
            result.append(values[i])
    return result

def find_known_values(values: list, i: int) -> tuple[int]:
    lower = None
    higher = None
    for j in range(i-1, -1, -1):
        if values[j] != None:
            lower = j
            break
    for j in range(i+1, len(values)):
        if values[j] != None:
            higher = j
            break
    return (lower, higher)
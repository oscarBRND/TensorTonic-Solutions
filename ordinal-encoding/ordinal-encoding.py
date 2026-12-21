def ordinal_encoding(values: list, ordering: list) -> list:
    """
    Returns the ordinal index of every input value.
    """
    ordering_dict = {}
    for i, elem in enumerate(ordering):
        ordering_dict[elem] = i

    output = []
    for elem in values:
        output.append(ordering_dict[elem])
    return output
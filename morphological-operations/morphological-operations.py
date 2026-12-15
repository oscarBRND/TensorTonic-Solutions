def morphological_op(image: list, kernel: list, operation: str) -> list:
    """
    Returns the eroded or dilated binary image.
    """
    result = [[0 for _ in range(len(image[0]))] for _ in range(len(image))]
    
    for i in range(len(result)):
        for j in range(len(result[0])):
            conv = apply_kernel(image, kernel, (i, j))
            if operation == "erode":
                result[i][j] = int(all(conv))
            elif operation == "dilate":
                result[i][j] = int(any(conv))
    return result

def apply_kernel(image: list, kernel: list, position: tuple):
    i, j = position
    a, b = len(image), len(image[0])
    padding_width = len(kernel[0])//2
    padding_height = len(kernel)//2

    result = []

    for k in range(len(kernel)):
        for l in range(len(kernel[0])):
            if kernel[k][l] == 0:
                continue
            else:
                if i-padding_height + k < 0 or j-padding_width + l < 0 or i-padding_height + k > a-1 or j-padding_width + l > b-1:
                    result.append(False)
                elif image[i-padding_height + k][j-padding_width + l] == 1:
                    result.append(True)
                else:
                    result.append(False)
    return result 
    
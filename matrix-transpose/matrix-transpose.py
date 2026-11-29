import numpy as np

def matrix_transpose(A: list) -> np.ndarray:
    """
    Returns the transposed matrix as a NumPy array.
    """
    a = len(A)
    b = len(A[0])
    arr = [[0] * a for _ in range(b)]
    for i in range(a):
        for j in range(b):
            arr[j][i] = A[i][j]

    return arr
    pass

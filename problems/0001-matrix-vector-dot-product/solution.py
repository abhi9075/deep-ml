def matrix_dot_vector(a: list[list[int|float]], b: list[int|float]) -> list[int|float]:
    import numpy as np
    if len(a)==len(b):
        result = np.matmul(a,b)
        return result
    else:
        return -1
import numpy as np


def matrix_padding(matrix: list):

    longest_row = 0
    for row in matrix:
        if len(row) > longest_row:
            longest_row = len(row)

    for i in range(len(matrix)):
        k = len(matrix[i])
        for n in range(k, longest_row):
            matrix[i].append(np.NAN)

    return matrix

def mean(vec: list):

    vec_np = np.array(vec)
    avg = vec_np.mean()

    return avg
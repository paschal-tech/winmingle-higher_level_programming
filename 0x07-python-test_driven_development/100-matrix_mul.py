#!/usr/bin/python3
"""Module that defines a function to multiply two matrices.

Validates both matrices in strict order before computing the standard
matrix product (m_a x m_b).
"""

def _validate_matrix(matrix, name):
    """Validate a single matrix according to task specifications."""
    if not isinstance(matrix, list):
        raise TypeError("{} must be a list".format(name))

    if not all(isinstance(row, list) for row in matrix):
        raise TypeError("{} must be a list of lists".format(name))

    if len(matrix) == 0 or any(len(row) == 0 for row in matrix):
        raise ValueError("{} can't be empty".format(name))

    if not all(
            isinstance(elem, (int, float)) and not isinstance(elem, bool)
            for row in matrix
            for elem in row
            ):
            raise TypeError(
                "{} should contain only integers or floats".format(name)
                )
    row_len = len(matrix[0])
    if not all(len(row) == row_len for row in matrix):
        raise ValueError(
                "each row of {} must be of the same size".format(name)
                )

def matrix_mul(m_a, m_b):
    """Multiply two matrices m_a and m_b and return the resulting matrix.

    Args:
    m_a (list): First matrix (list of lists of integers/floats).
    m_b (list): Second matrix (list of lists of integers/floats).

Returns:
    list: Resulting matrix product of dimensions len(m_a) x len(m_b[0]).
    """
    _validate_matrix(m_a, "m_a")
    _validate_matrix(m_b, "m_b")

    if len(m_a[0]) != len(m_b):
        raise ValueError("m_a and m_b can't be multiplied")

    cols_b = len(m_b[0])
    return [
            [
                sum(m_a[i][k] * m_b[k][j] for k in range(len(m_b)))
                for j in range(cols_b)
                ]
            for i in range(len(m_a))
            ]

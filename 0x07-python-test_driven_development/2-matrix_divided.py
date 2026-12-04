#!/usr/bin/python3
"""Module that defines a function to divide all elements of a matrix.

Validates matrix structure, uniform row lengths, and divisor type/value
before returning a new matrix with values rounded to two decimal places.
"""


def matrix_divided(matrix, div):
    """Divide all elements of a matrix by a number, rounded to 2 decimals.

    Args:
        matrix (list): A list of lists of integers or floats.

        div (int or float): Non-zero number used to divide matrix elements.

    Returns:
        list: A new matrix with each element divided by div and rounded to 2
        decimal places.
        """

    matrix_err = "matrix must be a matrix (list of lists) of integers/floats"

    if (
        not isinstance(matrix, list)
        or len(matrix) == 0
        or not all(isinstance(row, list) and len(row) > 0 for row in matrix)
        or not all(
            isinstance(item, (int, float)) and not isinstance(item, bool)
            for row in matrix
            for item in row
            )
        ):
        raise TypeError(matrix_err)
    row_size = len(matrix[0])
    if not all(len(row) == row_size for row in matrix):
        raise TypeError("Each row of the matrix must have the same size")

    if not isinstance(div, (int, float)) or isinstance(div, bool):
        raise TypeError("div must be a number")

    if div == 0:
        raise ZeroDivisionError("division by zero")

    return [[round(item / div, 2) for item in row] for row in matrix]

#!/usr/bin/python3
"""Module that defines a function to print a square with '#' characters.

Validates that size is a non-negative integer before printing size rows
of size '#' characters each.
"""


def print_square(size):
    """Print a square of '#' characters of length size.

    Args:
        size (int): Width and height of the square; must be greater than or
        equal to 0.

    Raises:
        TypeError: If size is not an integer (including floats or booleans).
        ValueError: If size is less than 0.
        """
    if not isinstance(size, int) or isinstance(size, bool):
        raise TypeError("size must be an integer")

    if size < 0:
        raise ValueError("size must be >= 0")

    for _ in range(size):
        print("#" * size)

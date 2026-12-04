#!/usr/bin/python3
"""This module contains an integer addition function."""


def add_integer(a, b=98):
    """Add two integers or floats and return an integer."""

    if type(a) not in (int, float):
        raise TypeError("a must be an integer")

    if type(b) not in (int, float):
        raise TypeError("b must be an integer")

    a = int(a)
    b = int(b)

    return a + b


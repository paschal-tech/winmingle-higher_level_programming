#!/usr/bin/python3
"""Module that defines a function to multiply two matrices using NumPy."""
import numpy as np


def lazy_matrix_mul(m_a, m_b):
        """Multiply two matrices m_a and m_b using NumPy.

        Args:
            m_a (list): First matrix.
            m_b (list): Second matrix.

        Returns:
        numpy.ndarray: Matrix product of m_a and m_b.
        """
        return np.matmul(m_a, m_b)

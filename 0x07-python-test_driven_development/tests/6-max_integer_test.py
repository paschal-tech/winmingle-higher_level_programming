#!/usr/bin/python3
"""Unittest for max_integer([..])
"""
import unittest
max_integer = __import__('6-max_integer').max_integer


class TestMaxInteger(unittest.TestCase):
    """Test cases for the max_integer function."""

    def test_ordered_list(self):
        """Test a list in ascending order."""
        self.assertEqual(max_integer([1, 2, 3, 4]), 4)

    def test_unordered_list(self):
        """Test a list in unsorted order."""
        self.assertEqual(max_integer([1, 3, 4, 2]), 4)

    def test_max_at_beginning(self):
        """Test when the maximum integer is at index 0."""
        self.assertEqual(max_integer([10, 4, 2, 1]), 10)

    def test_max_at_end(self):
        """Test when the maximum integer is at the last index."""
        self.assertEqual(max_integer([1, 2, 5, 99]), 99)

    def test_single_element(self):
        """Test a list containing a single element."""
        self.assertEqual(max_integer([42]), 42)
        self.assertEqual(max_integer([-7]), -7)

    def test_empty_list(self):
        """Test an empty list returns None."""
        self.assertIsNone(max_integer([]))

    def test_default_argument(self):
        """Test calling max_integer with no arguments returns None."""
        self.assertIsNone(max_integer())

    def test_negative_numbers(self):
        """Test a list of negative integers."""
        self.assertEqual(max_integer([-10, -3, -50, -1]), -1)

    def test_mixed_positive_and_negative(self):
        """Test a list with both positive and negative numbers."""
        self.assertEqual(max_integer([-15, 0, 25, -8, 12]), 25)

    def test_duplicate_max_values(self):
        """Test a list where the maximum value appears multiple times."""
        self.assertEqual(max_integer([7, 2, 7, 3, 7]), 7)

    def test_all_identical_elements(self):
        """Test a list where all elements are identical."""
        self.assertEqual(max_integer([5, 5, 5, 5]), 5)

    def test_floats_and_ints(self):
        """Test a list containing floats and integers."""
        self.assertEqual(max_integer([1, 3.5, 2.5, 0]), 3.5)

    def test_string_input(self):
        """Test a string returns the character with highest ASCII value."""
        self.assertEqual(max_integer("abcde"), "e")

    def test_list_of_strings(self):
        """Test a list of strings compares lexicographically."""
        self.assertEqual(max_integer(["apple", "banana", "cherry"]), "cherry")

    def test_invalid_non_iterable(self):
        """Test passing a non-iterable raises TypeError."""
        with self.assertRaises(TypeError):
            max_integer(123)

    def test_invalid_element_type_comparison(self):
        """Test incomparable types in list raise TypeError."""
        with self.assertRaises(TypeError):
            max_integer([1, "two", 3])

if __name__ == "__main__":
    unittest.main()

#!/usr/bin/python3
"""Module that defines a function to print a formatted name.

Validates that both first_name and last_name are strings before
printing the greeting message.
"""

def say_my_name(first_name, last_name=""):
    """Print 'My name is <first_name> <last_name>'.


    Args:
        first_name (str): First name to display.
        last_name (str): Optional last name to display (defaults to "").
    
    Raises:
        TypeError: If first_name or last_name is not a string.
        """
    if not isinstance(first_name, str):
        raise TypeError("first_name must be a string")
    if not isinstance(last_name, str):
        raise TypeError("last_name must be a string")

    print("My name is {} {}".format(first_name, last_name))

#!/usr/bin/python3
"""Module that defines a function to print indented/spaced text.

Inserts two new lines after each '.', '?', and ':' character while
stripping leading and trailing spaces from each resulting line.
"""


def text_indentation(text):
    """Print text with two new lines after each '.', '?', and ':'.

    Args:
        text (str): Input string to format and print.

    Raises:
        TypeError: If text is not a string.
    """
    if not isinstance(text, str):
        raise TypeError("text must be a string")

    delimiters = {".", "?", ":"}
    lines = []
    current = []

    for ch in text:
        current.append(ch)
        if ch in delimiters:
            lines.append("".join(current).strip())
            current = []

    if current:
        lines.append("".join(current).strip())

    for idx, line in enumerate(lines):
        if not line:
            continue
        ends_with_delim = line[-1] in delimiters
        if ends_with_delim:
            print(line)
            if idx < len(lines) - 1:
                print()
            else:
                print(line, end="")

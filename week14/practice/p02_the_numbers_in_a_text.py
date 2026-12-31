# Week 14 Practice - Problem 2 - Fundamental (about 8 minutes)
# Check the examples:  python3 -m doctest p02_the_numbers_in_a_text.py

"""
# The Numbers in a Text

Write `numbers_in(text)`. The string `text` is a row of words with spaces
between them, so `text.split()` gives the list of the words. The function
returns the list of the numbers that the words show, in the order of the
text:

- a word that `int` accepts gives the integer `int(word)`;
- any other word that `float` accepts gives the number `float(word)`;
- a word that neither of them accepts gives nothing.

The function raises no exception, whatever the words are.

Do not look at the characters of a word to decide which of the three
cases it is. The way to find out whether `int` accepts a word is to call
it, and to handle the exception with which it refuses.
"""


def numbers_in(text):
    """Return the list of the numbers that the words of the string text show.

    >>> numbers_in("3 apples and 2.5 pears")
    [3, 2.5]
    >>> numbers_in("no number here")
    []
    >>> numbers_in("-7 +4 1e3 x9 12.")
    [-7, 4, 1000.0, 12.0]
    """
    "*** YOUR CODE HERE ***"

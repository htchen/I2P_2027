# Week 14 Practice - Problem 4 - Fundamental (about 8 minutes)
# Check the examples:  python3 -m doctest p04_how_deep.py

"""
# How Deep?

Write `depth(text)`. The string `text` may have the parentheses `(` and
`)` among its characters; all the other characters do not matter. Read
from left to right, a `(` opens a parenthesis, and a `)` closes the one
that was opened last and is still open. The function returns the largest
number of parentheses that are open at one time: 0 for a text without
parentheses, and 2 for `"(+ 1 (* 2 3))"`.

If the parentheses do not match, the function raises a `ValueError`:

- with the message `"unexpected )"`, at a `)` that comes when no
  parenthesis is open;
- with the message `"missing )"`, if a parenthesis is still open at the
  end of the text.

The text is read from left to right, so for a text with both mistakes the
first of the two messages is the right one.

The text may be long, and its parentheses may be nested many thousand
deep.
"""


def depth(text):
    """Return how deep the parentheses of the string text are nested.

    >>> depth("(+ 1 (* 2 3))")
    2
    >>> depth("7")
    0
    >>> depth("(+ 1 (* 2 3)")
    Traceback (most recent call last):
        ...
    ValueError: missing )
    >>> depth("(+ 1 2))")
    Traceback (most recent call last):
        ...
    ValueError: unexpected )
    """
    "*** YOUR CODE HERE ***"

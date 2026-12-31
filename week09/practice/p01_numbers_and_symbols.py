# Week 9 Practice - Problem 1 - Fundamental (about 7 minutes)
# Check the examples:  python3 -m doctest p01_numbers_and_symbols.py

"""
# Numbers and Symbols

The items of a list are numbers and symbols in any order: integers, floats,
and strings that are used as names. The function `atoms` of the lecture
returns such a list for an expression.

Write three functions.

- `numbers_of(items)` returns the list of the numbers of `items`, in the
  order in which they stand there.
- `symbols_of(items)` returns the list of the symbols of `items`, in the
  order in which they stand there.
- `scaled(items, factor)` returns a list like `items` in which every number
  is multiplied by the number `factor`. The symbols stay as they are.

An item that occurs twice in `items` occurs twice in the result. A string
is a symbol whatever its characters are: `"3"` is a symbol, and `3` is a
number.
"""


def numbers_of(items):
    """Return the list of the numbers of the list items.

    >>> numbers_of(["x", 3, "y", 4.5, "x"])
    [3, 4.5]
    >>> numbers_of(["3", 3])
    [3]
    """
    "*** YOUR CODE HERE ***"


def symbols_of(items):
    """Return the list of the symbols of the list items.

    >>> symbols_of(["x", 3, "y", 4.5, "x"])
    ['x', 'y', 'x']
    >>> symbols_of([1, 2])
    []
    """
    "*** YOUR CODE HERE ***"


def scaled(items, factor):
    """Return the list items with every number multiplied by factor.

    >>> scaled(["x", 3, "y", 4.5, "x"], 2)
    ['x', 6, 'y', 9.0, 'x']
    >>> scaled(["a", "b"], 10)
    ['a', 'b']
    """
    "*** YOUR CODE HERE ***"

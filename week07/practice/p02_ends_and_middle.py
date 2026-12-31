# Week 7 Practice - Problem 2 - Fundamental (about 8 minutes)
# Check the examples:  python3 -m doctest p02_ends_and_middle.py

"""
# Ends and Middle

Write three functions that take a list apart with indices and slices. None
of them needs a loop.

- `middle(s)` returns the list `s` without its first item and without its
  last item. `s` has at least two items.
- `swap_ends(s)` returns the list `s` with its first item and its last item
  exchanged. `s` has at least two items.
- `halves(s)` returns a tuple of two lists: the first half of `s` and the
  second half. If the number of items is odd, the first half is the shorter
  one.

Each function returns new lists. None of them changes `s`.

## Restrictions

- Do not use loops or comprehensions.
"""


def middle(s):
    """Return the list s without its first and its last item.

    >>> middle([3, 1, 4, 1, 5])
    [1, 4, 1]
    >>> middle([3, 1])
    []
    """
    "*** YOUR CODE HERE ***"


def swap_ends(s):
    """Return the list s with its first and its last item exchanged.

    >>> swap_ends([3, 1, 4, 1, 5])
    [5, 1, 4, 1, 3]
    >>> swap_ends([3, 1])
    [1, 3]
    """
    "*** YOUR CODE HERE ***"


def halves(s):
    """Return the first half and the second half of the list s, as a tuple.

    >>> halves([3, 1, 4, 1])
    ([3, 1], [4, 1])
    >>> halves([3, 1, 4, 1, 5])
    ([3, 1], [4, 1, 5])
    >>> halves([])
    ([], [])
    """
    "*** YOUR CODE HERE ***"

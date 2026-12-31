# Week 12 Practice - Problem 1 - Fundamental (about 8 minutes)
# Check the examples:  python3 -m doctest p01_the_item_at_a_position.py

"""
# The Item at a Position

Write `nth(iterable, k)`, which returns the item at position `k` of an
iterable. Positions are counted from 0, as the indices of a list are. If
the iterable has no item at that position, the function returns `None`.

The argument may be any iterable: a list, a string, a range, a dictionary,
or an iterator such as a generator. An iterator cannot be indexed, and it
may have no end, so walk to the item with `iter` and `next`, or with a
`for` statement. Ask the iterable for no more than `k + 1` items. When the
argument is an iterator, the items after position `k` are still in it
after the call.

`k` is an integer that is not negative.

## Restrictions

- Do not use indexing or slicing.
- Do not import anything.
"""


def nth(iterable, k):
    """Return the item at position k of the iterable, or None if there is none.

    >>> nth([10, 20, 30], 2)
    30
    >>> nth("python", 3)
    'h'
    >>> letters = iter("abcdef")
    >>> nth(letters, 1)
    'b'
    >>> list(letters)
    ['c', 'd', 'e', 'f']
    >>> print(nth([10, 20, 30], 3))
    None
    """
    "*** YOUR CODE HERE ***"

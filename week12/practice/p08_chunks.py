# Week 12 Practice - Problem 8 - Standard (about 15 minutes)
# Check the examples:  python3 -m doctest p08_chunks.py

"""
# Chunks

Write the generator function `chunks(iterable, size)`. The generator cuts
the series of items into pieces of `size` items and yields each piece as a
list: the first `size` items, then the next `size` items, and so on. The
last list holds the items that are left, so it may be shorter. The
generator never yields an empty list.

`size` is an integer that is at least 1. Every list that the generator
yields is a new list.

The iterable may be an iterator without end. The generator asks for the
items of a piece only when that piece is wanted: when it has yielded `m`
lists it has asked the iterable for no more than `m * size + 1` items.

## Restrictions

- Do not import anything.
"""


def chunks(iterable, size):
    """Yield lists of size items of the iterable; the last list may be shorter.

    >>> list(chunks([1, 2, 3, 4, 5, 6, 7], 3))
    [[1, 2, 3], [4, 5, 6], [7]]
    >>> list(chunks("abcdef", 2))
    [['a', 'b'], ['c', 'd'], ['e', 'f']]
    >>> pairs = chunks((k * k for k in range(10 ** 9)), 2)
    >>> next(pairs), next(pairs)
    ([0, 1], [4, 9])
    """
    "*** YOUR CODE HERE ***"

# Week 12 Practice - Problem 3 - Fundamental (about 8 minutes)
# Check the examples:  python3 -m doctest p03_every_other_item.py

"""
# Every Other Item

Write the generator function `every_other(iterable)`. Its generator yields
the items at the positions 0, 2, 4, and so on of the iterable: the first
item, the third, the fifth. The items in between are left out.

The argument may be any iterable, also an iterator that has no end. So the
generator works one item at a time: to yield its first `m` items it asks
the iterable for no more than `2 * m` items.

## Restrictions

- Do not use indexing or slicing.
- Do not import anything.
"""


def every_other(iterable):
    """Yield the items at the positions 0, 2, 4, ... of the iterable.

    >>> list(every_other([1, 2, 3, 4, 5]))
    [1, 3, 5]
    >>> list(every_other("abcdef"))
    ['a', 'c', 'e']
    >>> squares = every_other(k * k for k in range(10 ** 9))
    >>> next(squares), next(squares), next(squares)
    (0, 4, 16)
    """
    "*** YOUR CODE HERE ***"

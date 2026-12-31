# Week 12 Practice - Problem 11 - Intermediate (about 20 minutes)
# Check the examples:  python3 -m doctest p11_merge_sorted_iterators.py

"""
# Merge Sorted Iterators

Write the generator function `merge(a, b)`. `a` and `b` are iterables whose
items come in increasing order: no item is smaller than the item before
it. The generator yields all the items of both, in increasing order. An
item that appears several times is yielded that many times. When an item
of `a` and an item of `b` are equal, the item of `a` comes first.

Each of the two may be an iterator without end, so the generator may not
collect the items first. It keeps at most one item of each iterable that
it has not yielded yet: when it has yielded `m` items it has asked the two
iterables together for no more than `m + 2` items. When one iterable has
no more items, the items of the other one follow.

Plan before you write: what does the generator have to know to decide
which item comes next, and how does it notice that an iterator is
finished?

## Restrictions

- Do not import anything.
"""


def merge(a, b):
    """Yield the items of two iterables in increasing order; each is in order already.

    >>> list(merge([1, 4, 6], [2, 3, 7, 9]))
    [1, 2, 3, 4, 6, 7, 9]
    >>> list(merge("acf", "bde"))
    ['a', 'b', 'c', 'd', 'e', 'f']
    >>> list(merge([1, 3, 3], [2, 3]))
    [1, 2, 3, 3, 3]
    >>> both = merge((3 * k for k in range(10 ** 9)), (5 * k for k in range(10 ** 9)))
    >>> [next(both) for _ in range(8)]
    [0, 0, 3, 5, 6, 9, 10, 12]
    """
    "*** YOUR CODE HERE ***"

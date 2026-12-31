# Week 12 Practice - Problem 13 - Intermediate (about 20 minutes)
# Check the examples:  python3 -m doctest p13_a_sliding_window.py

"""
# A Sliding Window

Write the generator function `windows(iterable, size)`. A *window* is a
tuple of `size` items that stand next to each other in the iterable. The
generator yields every window, from left to right: the items at the
positions 0 to `size - 1`, then the items at the positions 1 to `size`,
and so on. Each window begins one position after the window before it.

If the iterable has fewer than `size` items, the generator yields nothing.
`size` is an integer that is at least 1.

The iterable may be an iterator without end, so the generator cannot index
it. It keeps the items of the current window and no others: when it has
yielded `m` windows it has asked the iterable for `m + size - 1` items.

## Restrictions

- Do not import anything.
"""


def windows(iterable, size):
    """Yield every tuple of size neighbouring items of the iterable.

    >>> list(windows([1, 2, 3, 4, 5], 3))
    [(1, 2, 3), (2, 3, 4), (3, 4, 5)]
    >>> list(windows("abcd", 2))
    [('a', 'b'), ('b', 'c'), ('c', 'd')]
    >>> list(windows([1, 2], 3))
    []
    >>> [b - a for a, b in windows([1, 4, 9, 16, 25], 2)]
    [3, 5, 7, 9]
    """
    "*** YOUR CODE HERE ***"

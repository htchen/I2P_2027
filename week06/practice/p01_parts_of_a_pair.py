# Week 6 Practice - Problem 1 - Fundamental (about 6 minutes)
# Check the examples:  python3 -m doctest p01_parts_of_a_pair.py

"""
# The Parts of a Pair

Write two functions that take pairs apart and build new pairs. Use `pair`,
`first`, and `rest` from the module `sicp`.

- `swap(p)` returns a pair with the two parts of the pair `p` in the other
  order: the rest of `p` becomes the first part, and the first part of `p`
  becomes the rest. A part of `p` may be any value, also a pair; `swap` does
  not look inside the parts.
- `add_pairs(p, q)` takes two pairs whose parts are numbers. It returns the
  pair whose first part is the sum of the two first parts and whose rest is
  the sum of the two rests.
"""


from sicp import pair, first, rest


def swap(p):
    """Return a pair with the two parts of the pair p in the other order.

    >>> swap(pair(1, 2))
    pair(2, 1)
    >>> swap(pair(pair(1, 2), 3))
    pair(3, pair(1, 2))
    """
    "*** YOUR CODE HERE ***"


def add_pairs(p, q):
    """Return the pair of first(p) + first(q) and rest(p) + rest(q).

    >>> add_pairs(pair(1, 2), pair(10, 20))
    pair(11, 22)
    >>> add_pairs(pair(0.5, -1), pair(0.5, 1))
    pair(1.0, 0)
    """
    "*** YOUR CODE HERE ***"

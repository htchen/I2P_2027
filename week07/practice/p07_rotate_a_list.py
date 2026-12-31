# Week 7 Practice - Problem 7 - Standard (about 10 minutes)
# Check the examples:  python3 -m doctest p07_rotate_a_list.py

"""
# Rotate a List

`rotate(s, k)` returns the list `s` rotated to the left by `k` positions:
the first `k` items move to the end, and they keep their order.

- If `k` is negative, the list is rotated to the right by -`k` positions:
  the last items move to the front.
- `k` may be larger than the number of items. Rotating a list of `n` items
  by `n` positions gives the list as it was, so rotating by `n` + 1
  positions is the same as rotating by 1.

The function returns a new list and does not change `s`. `k` may be a very
large integer.
"""


def rotate(s, k):
    """Return the list s rotated to the left by k positions.

    >>> rotate([1, 2, 3, 4, 5], 2)
    [3, 4, 5, 1, 2]
    >>> rotate([1, 2, 3, 4, 5], -1)
    [5, 1, 2, 3, 4]
    >>> rotate([1, 2, 3], 7)
    [2, 3, 1]
    >>> rotate([], 3)
    []
    """
    "*** YOUR CODE HERE ***"

# Week 6 Practice - Problem 12 - Intermediate (about 20 minutes)
# Check the examples:  python3 -m doctest p12_a_pair_in_one_number.py

"""
# A Pair in One Number

Two non-negative integers `a` and `b` can be stored in one integer: the
product of 2 to the power `a` and 3 to the power `b`. The pair of 2 and 3 is
the number 4 * 27 = 108. Because 2 and 3 are prime numbers, every such
product can be taken apart again in exactly one way: `a` is the number of
times that 2 divides the product, and `b` is the number of times that 3
divides it.

Write the three functions of this representation of pairs. Nothing may be
imported.

- `number_pair(a, b)` returns the integer that stands for the pair of the
  non-negative integers `a` and `b`.
- `number_first(p)` returns `a`, and `number_rest(p)` returns `b`, for an
  integer `p` that `number_pair(a, b)` could have returned.

The functions keep the promise of pairs: `number_first(number_pair(a, b))`
is `a`, and `number_rest(number_pair(a, b))` is `b`. A pair of this kind is
a non-negative integer itself, so it can be a part of another pair.

Plan before you write. The two selectors do the same work with different
numbers; one helper function serves both.

## Restrictions

- Do not import anything.
"""


# Define your helper functions here.


def number_pair(a, b):
    """Return the integer 2**a * 3**b, which stands for the pair of a and b.

    >>> number_pair(2, 3)
    108
    >>> number_pair(0, 0)
    1
    """
    "*** YOUR CODE HERE ***"


def number_first(p):
    """Return the first part of the pair that the integer p stands for.

    >>> number_first(108)
    2
    >>> number_first(number_pair(5, 7))
    5
    """
    "*** YOUR CODE HERE ***"


def number_rest(p):
    """Return the rest of the pair that the integer p stands for.

    >>> number_rest(108)
    3
    >>> number_rest(number_pair(5, 7))
    7
    """
    "*** YOUR CODE HERE ***"

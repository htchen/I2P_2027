# Week 5 Practice - Problem 6 - Standard (about 10 minutes)
# Check the examples:  python3 -m doctest p06_general_summation.py

"""
# General Summation

The `summation` of the lecture always uses the indices 1, 2, ..., `n`. Write
the general form, `general_sum(term, a, step, b)`, in which the indices are
chosen by a function.

- Start with the index `a`.
- As long as the index is not greater than `b`, add `term(index)` to the
  sum, and replace the index by `step(index)`.
- Return the sum. If `a` is greater than `b`, the sum is 0.

`term` and `step` are functions of one number. `step` always returns a
number that is greater than its argument. For example, with a `step` that
adds 2, the indices from 1 to 9 are 1, 3, 5, 7, 9.

The sum may have 100000 terms, so use a loop.
"""


def general_sum(term, a, step, b):
    """Return the sum of term(k) for k = a, step(a), step(step(a)), ..., up to b.

    >>> general_sum(lambda k: k * k * k, 1, lambda k: k + 1, 4)
    100
    >>> general_sum(lambda k: k, 1, lambda k: k + 2, 9)
    25
    >>> general_sum(lambda k: k, 1, lambda k: 2 * k, 100)
    127
    """
    "*** YOUR CODE HERE ***"

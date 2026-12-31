# Week 5 Practice - Problem 12 - Intermediate (about 20 minutes)
# Check the examples:  python3 -m doctest p12_half_interval_method.py

"""
# The Half-Interval Method

Let `f` be a function whose graph has no jumps, and let `low` and `high` be
numbers, `low` smaller than `high`, for which `f(low)` and `f(high)` have
opposite signs: one of them is negative and the other one is positive. Then
`f` has a zero somewhere between `low` and `high`. The half-interval method
finds it.

- Let `middle` be the average of `low` and `high`.
- If `f(middle)` is 0, `middle` is a zero.
- Otherwise `f(middle)` has the same sign as the value at one end of the
  interval. Replace that end by `middle`. The zero is still between `low`
  and `high`, and the interval is half as long as before.
- Repeat this until the interval is shorter than `tolerance`. Every number
  in it is then closer than `tolerance` to a zero.

Write `find_zero(f, low, high, tolerance=0.001)`, which returns a number
that differs from a zero of `f` by less than `tolerance`. The parameter
`tolerance` is a positive number with the default value 0.001.

The interval may be a million times longer than the tolerance. Halving
handles that in a few dozen steps. Walking through the interval in small
steps does not.

## Restrictions

- Do not import anything.
"""


def find_zero(f, low, high, tolerance=0.001):
    """Return a number within tolerance of a zero of f between low and high.

    >>> abs(find_zero(lambda x: x * x - 2, 1.0, 2.0) - 1.41421356) < 0.001
    True
    >>> abs(find_zero(lambda x: 10 - 2 * x, 0.0, 8.0, tolerance=0.00001) - 5) < 0.00001
    True
    """
    "*** YOUR CODE HERE ***"

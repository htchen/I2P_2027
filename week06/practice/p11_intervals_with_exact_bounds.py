# Week 6 Practice - Problem 11 - Intermediate (about 22 minutes)
# Check the examples:  python3 -m doctest p11_intervals_with_exact_bounds.py

"""
# Intervals with Exact Bounds

The interval arithmetic of the lecture computed with floats. In this problem
the bounds of an interval are rational numbers, so every result is exact.
Two data types are given below.

- Rational numbers: `make_rat`, `numer`, and `denom`, with the operations
  `add_rat`, `sub_rat`, `mul_rat`, and `less_rat`.
- Intervals: `make_interval(low, high)`, `lower_bound`, and `upper_bound`.
  Both bounds are rational numbers, and `low` is not greater than `high`.

Write four operations on intervals.

- `add_interval(i, j)` returns the interval of all sums of a number in `i`
  and a number in `j`.
- `mul_interval(i, j)` returns the interval of all products of a number in
  `i` and a number in `j`. Bounds may be negative, so the smallest product
  can come from any of the four pairs of bounds.
- `width(i)` returns half of the distance between the two bounds of `i`, as
  a rational number.
- `contains(i, x)` returns `True` if the rational number `x` lies in the
  interval `i`, and `False` otherwise. The bounds belong to the interval.

Your functions stand above two abstraction barriers. They may not use
`pair`, `first`, or `rest`. Some of the hidden tests replace the
constructors and selectors of both types by other representations.

Plan before you write. The built-in `min` and `max` cannot compare rational
numbers; two small helper functions that can are worth their lines.

## Restrictions

- Respect the abstraction barrier: only `make_rat`, `numer`, `denom`,
  `make_interval`, `lower_bound`, and `upper_bound` may use `pair`, `first`,
  or `rest`.
"""


from sicp import pair, first, rest


def gcd(a, b):
    """Return the greatest common divisor of the non-negative integers a and b."""
    while b != 0:
        a, b = b, a % b
    return a


def make_rat(n, d):
    """Return the rational number n/d, for integers n and d with d not 0."""
    assert d != 0, "the denominator of a rational number cannot be 0"
    g = gcd(abs(n), abs(d))
    if d < 0:
        g = -g
    return pair(n // g, d // g)


def numer(x):
    """Return the numerator of the rational number x."""
    return first(x)


def denom(x):
    """Return the denominator of the rational number x; it is positive."""
    return rest(x)


def add_rat(x, y):
    """Return the sum of the rational numbers x and y."""
    return make_rat(numer(x) * denom(y) + numer(y) * denom(x),
                    denom(x) * denom(y))


def sub_rat(x, y):
    """Return the difference x - y of the rational numbers x and y."""
    return make_rat(numer(x) * denom(y) - numer(y) * denom(x),
                    denom(x) * denom(y))


def mul_rat(x, y):
    """Return the product of the rational numbers x and y."""
    return make_rat(numer(x) * numer(y), denom(x) * denom(y))


def less_rat(x, y):
    """Return True if the rational number x is smaller than y."""
    return numer(x) * denom(y) < numer(y) * denom(x)


def make_interval(low, high):
    """Return the interval from the rational number low to the rational number high."""
    return pair(low, high)


def lower_bound(i):
    """Return the lower bound of the interval i, a rational number."""
    return first(i)


def upper_bound(i):
    """Return the upper bound of the interval i, a rational number."""
    return rest(i)


# Define your helper functions here.


def add_interval(i, j):
    """Return the interval of all sums a + b, for a in i and b in j.

    >>> s = add_interval(make_interval(make_rat(1, 2), make_rat(2, 3)),
    ...                  make_interval(make_rat(1, 3), make_rat(1, 2)))
    >>> numer(lower_bound(s))
    5
    >>> denom(lower_bound(s))
    6
    >>> numer(upper_bound(s))
    7
    """
    "*** YOUR CODE HERE ***"


def mul_interval(i, j):
    """Return the interval of all products a * b, for a in i and b in j.

    >>> p = mul_interval(make_interval(make_rat(-1, 2), make_rat(1, 3)),
    ...                  make_interval(make_rat(1, 2), make_rat(3, 1)))
    >>> numer(lower_bound(p))
    -3
    >>> denom(lower_bound(p))
    2
    >>> numer(upper_bound(p))
    1
    """
    "*** YOUR CODE HERE ***"


def width(i):
    """Return half of the distance between the bounds of the interval i.

    >>> w = width(make_interval(make_rat(1, 3), make_rat(1, 2)))
    >>> numer(w)
    1
    >>> denom(w)
    12
    """
    "*** YOUR CODE HERE ***"


def contains(i, x):
    """Return True if the rational number x lies in the interval i.

    >>> third_to_half = make_interval(make_rat(1, 3), make_rat(1, 2))
    >>> contains(third_to_half, make_rat(2, 5))
    True
    >>> contains(third_to_half, make_rat(3, 5))
    False
    >>> contains(third_to_half, make_rat(1, 2))
    True
    """
    "*** YOUR CODE HERE ***"

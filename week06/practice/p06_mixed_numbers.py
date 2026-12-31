# Week 6 Practice - Problem 6 - Standard (about 12 minutes)
# Check the examples:  python3 -m doctest p06_mixed_numbers.py

"""
# Mixed Numbers

A mixed number such as 3 1/2 writes a fraction as an integer plus a fraction
between 0 and 1. The rational numbers of the lecture are given below:
`make_rat`, `numer`, and `denom`, with a result in lowest terms and a
positive denominator. Write three functions above the abstraction barrier.

- `floor_rat(x)` returns the largest integer that is not greater than the
  rational number `x`. The result is an integer, not a rational number.
- `fraction_part(x)` returns the rational number `x` minus `floor_rat(x)`.
  It is at least 0 and less than 1, also for a negative `x`.
- `round_rat(x)` returns the integer that is nearest to `x`. A number that
  lies exactly halfway between two integers is rounded up: 5/2 becomes 3,
  and -5/2 becomes -2.

Numerators and denominators may have more than 30 digits, so compute with
integers, not with floats. Some of the hidden tests replace `make_rat`,
`numer`, and `denom` by functions that store a rational number in another
way, and then call your three functions.

## Restrictions

- Respect the abstraction barrier: only `make_rat`, `numer`, and `denom` may
  use `pair`, `first`, or `rest`.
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


def floor_rat(x):
    """Return the largest integer that is not greater than the rational number x.

    >>> floor_rat(make_rat(7, 2))
    3
    >>> floor_rat(make_rat(-7, 2))
    -4
    """
    "*** YOUR CODE HERE ***"


def fraction_part(x):
    """Return the rational number x - floor_rat(x), which is in [0, 1).

    >>> f = fraction_part(make_rat(7, 2))
    >>> numer(f)
    1
    >>> denom(f)
    2
    >>> numer(fraction_part(make_rat(-7, 3)))
    2
    """
    "*** YOUR CODE HERE ***"


def round_rat(x):
    """Return the integer nearest to the rational number x; halves go up.

    >>> round_rat(make_rat(7, 3))
    2
    >>> round_rat(make_rat(5, 2))
    3
    >>> round_rat(make_rat(-5, 2))
    -2
    """
    "*** YOUR CODE HERE ***"

# Week 6 Practice - Problem 5 - Fundamental (about 6 minutes)
# Check the examples:  python3 -m doctest p05_fix_the_subtraction.py

"""
# Fix the Subtraction

Rational numbers are represented as in the lecture. `make_rat(n, d)` returns
a rational number in lowest terms with a positive denominator, and `numer`
and `denom` are its selectors. Every rational number in a program must keep
that promise, because other functions rely on it.

`sub_rat(x, y)` should return the difference `x` - `y`. The function below
computes the right fraction, but some of its results break the promise, and
its docstring examples fail. Find the mistake and repair it. Change only
`sub_rat`.
"""


from sicp import pair, first, rest


def gcd(a, b):
    """Return the greatest common divisor of the non-negative integers a and b."""
    while b != 0:
        a, b = b, a % b
    return a


def make_rat(n, d):
    """Return the rational number n/d, for integers n and d with d not 0.

    The numerator and the denominator of the result have no common factor,
    and the denominator is positive.
    """
    assert d != 0, "the denominator of a rational number cannot be 0"
    g = gcd(abs(n), abs(d))
    if d < 0:
        g = -g
    return pair(n // g, d // g)


def numer(x):
    """Return the numerator of the rational number x."""
    return first(x)


def denom(x):
    """Return the denominator of the rational number x."""
    return rest(x)


def sub_rat(x, y):
    """Return the difference x - y of the rational numbers x and y.

    >>> d = sub_rat(make_rat(3, 4), make_rat(1, 4))
    >>> numer(d)
    1
    >>> denom(d)
    2
    >>> numer(sub_rat(make_rat(1, 2), make_rat(1, 3)))
    1
    """
    return pair(numer(x) * denom(y) - numer(y) * denom(x),
                denom(x) * denom(y))

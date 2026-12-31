# Week 6 Practice - Problem 15 - Challenging (about 30 minutes)
# Check the examples:  python3 -m doctest p15_the_closest_fraction.py

"""
# The Closest Fraction

How well can a number be approximated by a fraction with a small
denominator? Among all fractions with a denominator of at most 10, the
closest one to 3.14159265358979 is 22/7. With denominators up to 113 it is
355/113, which is right to six decimal places.

The rational numbers of the lecture are given below: `make_rat`, `numer`,
`denom`, `sub_rat`, and `less_rat`. Write `closest_rat(x, limit)`.

- `x` is a rational number. It may be negative, and it may be an integer.
- `limit` is a positive integer.
- Look at all rational numbers whose denominator, in lowest terms, is at
  most `limit`. Return the one that is closest to `x`. If two of them are
  equally close to `x`, return the smaller one.

For example, with the limit 3 the candidates near 5/12 are 1/3 and 1/2. Both
differ from 5/12 by 1/12, so the result is 1/3.

A float cannot tell such cases apart: compute with rational numbers. The
hidden tests use limits up to 400, so the function may try every denominator
from 1 to `limit`; think about which numerators are worth trying for one
denominator. `closest_rat` must work above the abstraction barrier: some of
the hidden tests replace `make_rat`, `numer`, and `denom` by another
representation.

Plan before you write. A helper function that chooses between two candidates
keeps the loop short.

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


def sub_rat(x, y):
    """Return the difference x - y of the rational numbers x and y."""
    return make_rat(numer(x) * denom(y) - numer(y) * denom(x),
                    denom(x) * denom(y))


def less_rat(x, y):
    """Return True if the rational number x is smaller than y."""
    return numer(x) * denom(y) < numer(y) * denom(x)


# Define your helper functions here.


def closest_rat(x, limit):
    """Return the rational number closest to x with a denominator of at most limit.

    >>> pi = make_rat(314159265358979, 100000000000000)
    >>> best = closest_rat(pi, 10)
    >>> numer(best)
    22
    >>> denom(best)
    7
    >>> numer(closest_rat(make_rat(5, 12), 3))
    1
    >>> denom(closest_rat(make_rat(5, 12), 3))
    3
    """
    "*** YOUR CODE HERE ***"

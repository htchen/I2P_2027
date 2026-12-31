# Week 6 Practice - Problem 3 - Fundamental (about 8 minutes)
# Check the examples:  python3 -m doctest p03_above_the_barrier.py

"""
# Above the Barrier

The rational numbers of the lecture are given below: `make_rat(n, d)` builds
the rational number `n`/`d`, and `numer` and `denom` return its numerator
and its denominator, in lowest terms and with a positive denominator. The
operations `add_rat` and `mul_rat` are given as well.

Write three more operations. They must work above the abstraction barrier:
with the given functions, and without `pair`, `first`, or `rest`.

- `rat_from_int(n)` returns the rational number that equals the integer `n`.
- `abs_rat(x)` returns the absolute value of the rational number `x`.
- `average_rat(x, y)` returns the rational number that lies halfway between
  the rational numbers `x` and `y`.

Some of the hidden tests replace `make_rat`, `numer`, and `denom` by
functions that store a rational number in another way, and then call your
three functions.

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


def add_rat(x, y):
    """Return the sum of the rational numbers x and y."""
    return make_rat(numer(x) * denom(y) + numer(y) * denom(x),
                    denom(x) * denom(y))


def mul_rat(x, y):
    """Return the product of the rational numbers x and y."""
    return make_rat(numer(x) * numer(y), denom(x) * denom(y))


def rat_from_int(n):
    """Return the rational number that equals the integer n.

    >>> seven = rat_from_int(7)
    >>> numer(seven)
    7
    >>> denom(seven)
    1
    """
    "*** YOUR CODE HERE ***"


def abs_rat(x):
    """Return the absolute value of the rational number x.

    >>> a = abs_rat(make_rat(-3, 4))
    >>> numer(a)
    3
    >>> denom(a)
    4
    """
    "*** YOUR CODE HERE ***"


def average_rat(x, y):
    """Return the rational number halfway between the rational numbers x and y.

    >>> m = average_rat(make_rat(1, 2), make_rat(1, 3))
    >>> numer(m)
    5
    >>> denom(m)
    12
    """
    "*** YOUR CODE HERE ***"

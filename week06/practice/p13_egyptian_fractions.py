# Week 6 Practice - Problem 13 - Intermediate (about 25 minutes)
# Check the examples:  python3 -m doctest p13_egyptian_fractions.py

"""
# Egyptian Fractions

The mathematicians of ancient Egypt wrote a fraction between 0 and 1 as a
sum of different *unit fractions*, which are fractions with the numerator 1:
4/13 = 1/4 + 1/18 + 1/468.

The *greedy method* finds such a sum for every rational number `x` with
0 < `x` < 1. Take the largest unit fraction that is not greater than `x`.
Subtract it from `x`. Repeat with the difference until the difference is 0.
For 4/13 the method takes 1/4, which leaves 3/52; then 1/18, which leaves
1/468; then 1/468, which leaves 0.

The rational numbers of the lecture are given below: `make_rat`, `numer`,
`denom`, and `sub_rat`. Write three functions above the abstraction barrier.

- `largest_unit(x)` returns the denominator of the largest unit fraction
  that is not greater than `x`, for a rational number `x` with
  0 < `x` <= 1. For `n`/`d` it is `d` divided by `n`, rounded up.
- `egyptian_count(x)` returns the number of unit fractions in the sum that
  the greedy method finds for `x`, for 0 < `x` < 1.
- `egyptian_last(x)` returns the denominator of the last unit fraction of
  that sum, which is the smallest one.

The denominators grow fast: the last one for 5/121 has 25 digits. Compute
with integers and rational numbers, not with floats. Some of the hidden
tests replace `make_rat`, `numer`, and `denom` by another representation.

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


def largest_unit(x):
    """Return the denominator of the largest unit fraction that is not greater than x.

    >>> largest_unit(make_rat(4, 13))
    4
    >>> largest_unit(make_rat(3, 52))
    18
    >>> largest_unit(make_rat(1, 5))
    5
    """
    "*** YOUR CODE HERE ***"


def egyptian_count(x):
    """Return the number of unit fractions in the greedy sum for x, 0 < x < 1.

    >>> egyptian_count(make_rat(4, 13))
    3
    >>> egyptian_count(make_rat(3, 4))
    2
    """
    "*** YOUR CODE HERE ***"


def egyptian_last(x):
    """Return the denominator of the last unit fraction in the greedy sum for x.

    >>> egyptian_last(make_rat(4, 13))
    468
    >>> egyptian_last(make_rat(3, 4))
    4
    """
    "*** YOUR CODE HERE ***"

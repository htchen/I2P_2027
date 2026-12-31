# Week 6 Practice - Problem 10 - Standard (about 12 minutes)
# Check the examples:  python3 -m doctest p10_find_and_fix_equal_fractions.py

"""
# Find and Fix: Equal Fractions

In this program a rational number is stored as it is given: `make_rat` does
not reduce the fraction, and it does not move a sign.

```python
def make_rat(n, d):
    return pair(n, d)

def numer(x):
    return first(x)

def denom(x):
    return rest(x)

def equal_rat(x, y):
    return numer(x) == numer(y) and denom(x) == denom(y)
```

`equal_rat(x, y)` is supposed to return `True` if the rational numbers `x`
and `y` are equal as numbers, and `False` otherwise. It has a bug.

Do two things.

1. Bind the names `n1`, `d1`, `n2`, and `d2` to four integers for which
   `equal_rat(make_rat(n1, d1), make_rat(n2, d2))` returns the wrong answer.
   Neither denominator may be 0. For many fractions the function is right,
   so choose with care.
2. Write `fixed_equal_rat(x, y)`, which returns the correct answer for all
   rational numbers `x` and `y`. A numerator may be zero or negative, and a
   denominator may be negative. Leave `make_rat`, `numer`, and `denom` as
   they are, and repair the comparison above the abstraction barrier: some
   of the hidden tests replace the three functions by another
   representation.

## Restrictions

- Respect the abstraction barrier: only `make_rat`, `numer`, and `denom` may
  use `pair`, `first`, or `rest`.
"""


from sicp import pair, first, rest


def make_rat(n, d):
    """Return the rational number n/d, stored as it is given."""
    return pair(n, d)


def numer(x):
    """Return the numerator of the rational number x, as it was given."""
    return first(x)


def denom(x):
    """Return the denominator of the rational number x, as it was given."""
    return rest(x)


n1, d1 = 1, 2
n2, d2 = 1, 3


def fixed_equal_rat(x, y):
    """Return True if the rational numbers x and y are equal as numbers.

    >>> fixed_equal_rat(make_rat(1, 2), make_rat(3, 6))
    True
    >>> fixed_equal_rat(make_rat(1, 2), make_rat(1, 3))
    False
    >>> fixed_equal_rat(make_rat(1, -2), make_rat(-2, 4))
    True
    """
    "*** YOUR CODE HERE ***"

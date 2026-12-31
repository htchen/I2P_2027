# Week 5 Practice - Problem 11 - Intermediate (about 20 minutes)
# Check the examples:  python3 -m doctest p11_simpsons_rule.py

"""
# Simpson's Rule

The integral of a function `f` between `a` and `b` is the area under its
graph. Simpson's rule approximates it from the values of `f` at `n` + 1
points, for an even positive integer `n`.

Let `h` be `(b - a) / n`, and let `y(k)` be `f(a + k * h)`. Then the
approximation is

```text
h / 3 * (y(0) + 4 * y(1) + 2 * y(2) + 4 * y(3) + 2 * y(4) + ... + 4 * y(n - 1) + y(n))
```

The first value and the last value have the factor 1. Between them, the
values with an odd `k` have the factor 4, and the values with an even `k`
have the factor 2.

Write `simpson(f, a, b, n)`, which returns this approximation. `f` takes a
number and returns a number, and `a` and `b` are numbers. `n` may be as
large as 100000, so use a loop.

## Restrictions

- Do not import anything.
"""


def simpson(f, a, b, n):
    """Return the approximation of the integral of f from a to b by Simpson's rule.

    >>> round(simpson(lambda x: x * x * x, 0, 1, 100), 6)
    0.25
    >>> round(simpson(lambda x: x, 0, 4, 2), 6)
    8.0
    >>> round(simpson(lambda x: 3 * x * x, 1, 2, 10), 6)
    7.0
    """
    "*** YOUR CODE HERE ***"

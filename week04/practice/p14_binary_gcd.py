# Week 4 Practice - Problem 14 - Intermediate (about 25 minutes)
# Check the examples:  python3 -m doctest p14_binary_gcd.py

"""
# Binary GCD

Euclid's algorithm needs remainders. A machine that can only halve, double,
subtract, and test whether a number is even can still compute the greatest
common divisor (GCD) of two non-negative integers. These rules are enough:

1. The GCD of `a` and 0 is `a`, and the GCD of 0 and `b` is `b`.
2. If `a` and `b` are both even, their GCD is twice the GCD of `a` / 2 and
   `b` / 2.
3. If only `a` is even, the GCD is that of `a` / 2 and `b`. If only `b` is
   even, it is that of `a` and `b` / 2.
4. If both are odd and `a` >= `b`, the GCD is that of (`a` - `b`) / 2 and
   `b`. If both are odd and `a` < `b`, it is that of `a` and
   (`b` - `a`) / 2.

Write a recursive function `binary_gcd(a, b)` that returns the GCD of `a`
and `b` by these rules. Use the given function `is_even`.

`a` and `b` are non-negative integers that may have thirty digits. Every
rule halves at least one number, so the number of steps grows as the
logarithm of the arguments. A function that only subtracts is far too slow.

## Restrictions

- Your solution must be recursive.
- Do not use loops or comprehensions.
- Do not use the `%` operator.
- Do not import anything.
- Your solution must use `is_even`.
"""


def is_even(n):
    """Return whether the integer n is even."""
    return n % 2 == 0


def binary_gcd(a, b):
    """Return the greatest common divisor of the non-negative integers a and b.

    >>> binary_gcd(48, 18)
    6
    >>> binary_gcd(206, 40)
    2
    >>> binary_gcd(9, 0)
    9
    """
    "*** YOUR CODE HERE ***"

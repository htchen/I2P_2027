# Week 3 Practice - Problem 8 - Standard (about 12 minutes)
# Check the examples:  python3 -m doctest p08_greatest_common_divisor.py

"""
# Greatest Common Divisor

The greatest common divisor of two integers is the largest integer that
divides both of them. Write a function `gcd(a, b)` that computes it with
Euclid's algorithm: as long as `b` is not zero, replace the pair `a`, `b` by
the pair `b`, `a % b`. When `b` is zero, `a` is the answer.

`a` and `b` are non-negative integers of any size. By this rule `gcd(a, 0)`
is `a`, and `gcd(0, 0)` is 0.

## Restrictions

- Do not use recursion; no function may call itself.
- Do not import anything.
"""


def gcd(a, b):
    """Return the greatest common divisor of the non-negative integers a and b.

    >>> gcd(206, 40)
    2
    >>> gcd(12, 18)
    6
    >>> gcd(17, 5)
    1
    >>> gcd(9, 0)
    9
    """
    "*** YOUR CODE HERE ***"

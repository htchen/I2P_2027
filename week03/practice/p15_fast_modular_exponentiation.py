# Week 3 Practice - Problem 15 - Challenging (about 30 minutes)
# Check the examples:  python3 -m doctest p15_fast_modular_exponentiation.py

"""
# Fast Modular Exponentiation

Write a function `mod_power(b, n, m)` that returns the remainder of `b` to the
power `n` when it is divided by `m`.

`b` and `n` are non-negative integers, and `m` is a positive integer. The
exponent `n` may have twenty digits. Multiplying `n` times is then far too
slow, and the power itself is far too large to compute. Use successive
squaring instead:

- if `n` is even, `b` to the power `n` is the square of `b`, raised to the
  power `n // 2`;
- if `n` is odd, `b` to the power `n` is `b` times `b` to the power `n - 1`.

Keep three state variables `a`, `b`, and `n`. Update them so that the value
of `a` times `b` to the power `n`, taken modulo `m`, is the same after every
pass as before it. When `n` is 0, this value is `a` modulo `m`, and it is the
answer. Take the remainder modulo `m` after every multiplication, so that no
number becomes larger than `m * m`.

## Restrictions

- Do not use the `**` operator.
- Do not use `pow`.
- Do not use recursion; no function may call itself.
- Do not import anything.
"""


def mod_power(b, n, m):
    """Return the remainder of b to the power n when divided by m.

    >>> mod_power(2, 10, 1000)
    24
    >>> mod_power(3, 4, 5)
    1
    >>> mod_power(7, 0, 13)
    1
    >>> mod_power(2, 100, 1000000007)
    976371285
    """
    "*** YOUR CODE HERE ***"

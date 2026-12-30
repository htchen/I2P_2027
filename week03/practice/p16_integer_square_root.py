# Week 3 Practice - Problem 16 - Challenging (about 30 minutes)
# Check the examples:  python3 -m doctest p16_integer_square_root.py

"""
# Integer Square Root

The integer square root of a non-negative integer `n` is the largest integer
`r` whose square is not larger than `n`. For example, the integer square root
of 17 is 4, because 4 * 4 = 16 is not larger than 17, and 5 * 5 = 25 is.

Write a function `integer_sqrt(n)` that returns the integer square root of
`n`. The argument may have seventy digits. Trying r = 0, 1, 2, ... in turn is
then far too slow, and floats are not exact enough. Use integers only, and
search by bisection:

- keep two integers `low` and `high` such that `low * low <= n` and
  `n < high * high`;
- in every pass, take the integer in the middle of the two, and move either
  `low` or `high` to it, so that both conditions stay true;
- stop when `high` is `low + 1`. Then `low` is the answer.

## Restrictions

- Do not use the `/` operator.
- Do not use the `**` operator.
- Do not use `pow`.
- Do not use recursion; no function may call itself.
- Do not import anything.
"""


def integer_sqrt(n):
    """Return the largest integer whose square is not larger than n.

    >>> integer_sqrt(17)
    4
    >>> integer_sqrt(16)
    4
    >>> integer_sqrt(0)
    0
    >>> integer_sqrt(1000000)
    1000
    """
    "*** YOUR CODE HERE ***"

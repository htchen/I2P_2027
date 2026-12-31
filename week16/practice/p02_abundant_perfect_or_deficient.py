# Week 16 Practice - Problem 2 - Fundamental (about 8 minutes)
# Check the examples:  python3 -m doctest p02_abundant_perfect_or_deficient.py

"""
# Abundant, Perfect, or Deficient

The *proper divisors* of a positive integer `n` are the positive integers
that are smaller than `n` and divide `n` without a remainder. The proper
divisors of 12 are 1, 2, 3, 4, and 6.

Since antiquity, numbers have been sorted into three kinds by the sum of
their proper divisors.

- A number is **perfect** if the sum is equal to the number:
  6 = 1 + 2 + 3.
- It is **abundant** if the sum is larger than the number:
  for 12 the sum is 16.
- It is **deficient** if the sum is smaller than the number:
  for 8 the sum is 1 + 2 + 4 = 7.

Write `kind_of(n)`, which returns the string `"perfect"`, `"abundant"`,
or `"deficient"` for a positive integer `n`. The number 1 has no proper
divisor, so its sum is 0.

The numbers of the tests are at most 100000.

## Restrictions

- Do not import anything.
"""


def kind_of(n):
    """Return "perfect", "abundant", or "deficient" for the positive integer n.

    >>> kind_of(6)
    'perfect'
    >>> kind_of(12)
    'abundant'
    >>> kind_of(8)
    'deficient'
    >>> kind_of(1)
    'deficient'
    """
    "*** YOUR CODE HERE ***"

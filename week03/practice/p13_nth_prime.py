# Week 3 Practice - Problem 13 - Intermediate (about 20 minutes)
# Check the examples:  python3 -m doctest p13_nth_prime.py

"""
# The N-th Prime

A prime number is an integer greater than 1 that has no divisors other than 1
and itself. In increasing order, the prime numbers are 2, 3, 5, 7, 11, 13,
and so on. Define two functions.

- `is_prime(n)` returns whether the integer `n` is prime. `n` is a
  non-negative integer.
- `nth_prime(n)` returns the prime at position `n` of this list, counting
  from 1: `nth_prime(1)` is 2 and `nth_prime(6)` is 13. It must use
  `is_prime`. `n` is a positive integer, at most 10000.

The 10000th prime must be found within the time limit, so `is_prime` cannot
afford to try every smaller number as a divisor. A divisor whose square is
larger than `n` need not be tried.

## Restrictions

- Your solution must use `is_prime`.
- Do not use recursion; no function may call itself.
- Do not import anything.
"""


def is_prime(n):
    """Return whether the non-negative integer n is a prime number.

    >>> is_prime(13)
    True
    >>> is_prime(15)
    False
    """
    "*** YOUR CODE HERE ***"


def nth_prime(n):
    """Return the n-th prime number, where the first prime is 2.

    >>> nth_prime(1)
    2
    >>> nth_prime(6)
    13
    """
    "*** YOUR CODE HERE ***"

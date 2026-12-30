# Week 3 Practice - Problem 14 - Intermediate (about 25 minutes)
# Check the examples:  python3 -m doctest p14_largest_prime_factor.py

"""
# Largest Prime Factor

Every integer greater than 1 is a product of prime numbers, its prime
factors. For example, 360 = 2 * 2 * 2 * 3 * 3 * 5, so the prime factors of
360 are 2, 3, and 5.

Write a function `largest_prime_factor(n)` that returns the largest prime
factor of `n`. A prime number is its own largest prime factor.

`n` is an integer with 2 <= n <= 999999999999, so it has at most twelve
digits. Trying every number up to `n` as a divisor is far too slow for a
prime with twelve digits. Divide each factor out of `n` as soon as you find
it, and think about when the search can stop.

## Restrictions

- Do not use recursion; no function may call itself.
- Do not import anything.
"""


def largest_prime_factor(n):
    """Return the largest prime factor of the integer n, for n >= 2.

    >>> largest_prime_factor(360)
    5
    >>> largest_prime_factor(91)
    13
    >>> largest_prime_factor(13)
    13
    """
    "*** YOUR CODE HERE ***"

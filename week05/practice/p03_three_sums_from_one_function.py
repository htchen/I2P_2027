# Week 5 Practice - Problem 3 - Fundamental (about 8 minutes)
# Check the examples:  python3 -m doctest p03_three_sums_from_one_function.py

"""
# Three Sums from One Function

The function `summation(n, term)` of the lecture is given. It returns
`term(1) + term(2) + ... + term(n)`.

Write three functions. The body of each one is a single `return` statement
that calls `summation` with a lambda expression. `n` is a non-negative
integer in the first two functions and a positive integer in the third.

- `sum_of_evens(n)` returns the sum of the first `n` even positive integers:
  2 + 4 + ... + 2`n`.
- `alternating_sum(n)` returns 1 - 2 + 3 - 4 + ... up to `n`: the odd numbers
  are added and the even numbers are subtracted.
- `count_divisors(n)` returns how many of the integers 1, 2, ..., `n` divide
  `n`. Counting is adding: add 1 for every divisor.

## Restrictions

- The body of each required function must be a single `return` statement.
- Your solution must use `summation`.
- Do not use loops or comprehensions.
- Do not use recursion; no function may call itself.
"""


def summation(n, term):
    """Return term(1) + term(2) + ... + term(n)."""
    total, k = 0, 1
    while k <= n:
        total, k = total + term(k), k + 1
    return total


def sum_of_evens(n):
    """Return 2 + 4 + ... + 2n.

    >>> sum_of_evens(4)
    20
    >>> sum_of_evens(0)
    0
    """
    "*** YOUR CODE HERE ***"


def alternating_sum(n):
    """Return 1 - 2 + 3 - 4 + ... up to n.

    >>> alternating_sum(4)
    -2
    >>> alternating_sum(5)
    3
    """
    "*** YOUR CODE HERE ***"


def count_divisors(n):
    """Return how many of the integers 1, 2, ..., n divide n.

    >>> count_divisors(12)
    6
    >>> count_divisors(7)
    2
    """
    "*** YOUR CODE HERE ***"

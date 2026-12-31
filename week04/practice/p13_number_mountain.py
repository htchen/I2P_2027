# Week 4 Practice - Problem 13 - Intermediate (about 20 minutes)
# Check the examples:  python3 -m doctest p13_number_mountain.py

"""
# Number Mountain

Define two recursive functions.

- `first_digits(k)` returns the integer whose decimal digits are 1, 2, ...,
  `k`. For example, `first_digits(4)` is 1234.
- `print_mountain(k, n)` prints `first_digits(k)`, then the numbers up to
  `first_digits(n)`, and then the same numbers in the opposite order, one
  number on each line. The number `first_digits(n)` is printed once. The
  function returns nothing. It must use `first_digits`.

For example, `print_mountain(1, 3)` prints these five lines:

```text
1
12
123
12
1
```

`k` and `n` are integers with 1 <= `k` <= `n` <= 9.

## Restrictions

- Your solution must be recursive.
- Do not use loops or comprehensions.
- Do not use `str`.
- Your solution must use `first_digits`.
"""


def first_digits(k):
    """Return the integer whose decimal digits are 1, 2, ..., k.

    >>> first_digits(4)
    1234
    >>> first_digits(1)
    1
    """
    "*** YOUR CODE HERE ***"


def print_mountain(k, n):
    """Print first_digits(k) up to first_digits(n) and back, one per line.

    >>> print_mountain(1, 3)
    1
    12
    123
    12
    1
    >>> print_mountain(3, 4)
    123
    1234
    123
    >>> print_mountain(2, 2)
    12
    """
    "*** YOUR CODE HERE ***"

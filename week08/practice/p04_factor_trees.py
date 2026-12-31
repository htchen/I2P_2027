# Week 8 Practice - Problem 4 - Fundamental (about 8 minutes)
# Check the examples:  python3 -m doctest p04_factor_trees.py

"""
# Factor Trees

A *factor tree* shows how an integer breaks into prime numbers. The factor
tree of a prime number is a leaf with that number as its label. The factor
tree of any other integer `n` has the label `n` and two branches: the
factor tree of `d`, the smallest divisor of `n` that is greater than 1, and
then the factor tree of `n // d`. This is the factor tree of 60, with every
branch below its tree and two spaces further to the right:

```text
60
  2
  30
    2
    15
      3
      5
```

Write two functions. `n` is an integer and at least 2.

- `factor_tree(n)` returns the factor tree of `n`. Build it with `tree`
  from the module `sicp`.
- `prime_factors(n)` returns the list of the labels of the leaves of the
  factor tree of `n`, from left to right. These are the prime factors of
  `n`, in increasing order: `[2, 2, 3, 5]` for 60.

The function `smallest_divisor` is given.

## Restrictions

- Your solution must be recursive.
"""


from sicp import tree, label, branches, is_leaf


def smallest_divisor(n):
    """Return the smallest divisor of n that is greater than 1, for n >= 2.

    >>> smallest_divisor(15)
    3
    >>> smallest_divisor(13)
    13
    """
    d = 2
    while d * d <= n:
        if n % d == 0:
            return d
        d = d + 1
    return n


def factor_tree(n):
    """Return the factor tree of the integer n, which is at least 2.

    >>> factor_tree(7)
    tree(7)
    >>> factor_tree(12)
    tree(12, [tree(2), tree(6, [tree(2), tree(3)])])
    >>> label(factor_tree(60))
    60
    """
    "*** YOUR CODE HERE ***"


def prime_factors(n):
    """Return the list of the prime factors of n, in increasing order.

    >>> prime_factors(60)
    [2, 2, 3, 5]
    >>> prime_factors(7)
    [7]
    """
    "*** YOUR CODE HERE ***"


# Define your helper functions here.

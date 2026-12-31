# Week 5 Practice - Problem 7 - Standard (about 15 minutes)
# Check the examples:  python3 -m doctest p07_filtered_accumulate.py

"""
# Filtered Accumulate

`accumulate` of the lecture combines the terms for all the indices from 1
to `n`. Write `filtered_accumulate(combiner, base, n, term, keep)`, which
uses only the indices that pass a test:

- start with the result `base`;
- for `k` = 1, 2, ..., `n`, in this order: if `keep(k)` is true, replace the
  result by `combiner(term(k), result)`;
- return the result.

`combiner` is a function of two arguments, and `term` and `keep` are
functions of one argument. `n` is a non-negative integer that may be as
large as 100000.

Then use it. Write `product_of_coprimes(n)`, which returns the product of
all the positive integers smaller than `n` whose greatest common divisor
with `n` is 1, for a positive integer `n`. For 10 these integers are 1, 3,
7, and 9. The function `gcd` is given.

## Restrictions

- Do not use recursion; no function may call itself.
- Your solution must use `filtered_accumulate`.
"""


def gcd(a, b):
    """Return the greatest common divisor of a and b."""
    if b == 0:
        return a
    return gcd(b, a % b)


def filtered_accumulate(combiner, base, n, term, keep):
    """Combine term(k) for the k from 1 to n that pass keep, starting from base.

    >>> is_even = lambda k: k % 2 == 0
    >>> filtered_accumulate(lambda x, y: x + y, 0, 10, lambda k: k, is_even)
    30
    >>> filtered_accumulate(max, 0, 5, lambda k: k * k, lambda k: k < 4)
    9
    """
    "*** YOUR CODE HERE ***"


def product_of_coprimes(n):
    """Return the product of the positive integers below n that are coprime to n.

    >>> product_of_coprimes(10)
    189
    >>> product_of_coprimes(7)
    720
    """
    "*** YOUR CODE HERE ***"

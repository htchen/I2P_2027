# Week 5 Practice - Problem 14 - Intermediate (about 25 minutes)
# Check the examples:  python3 -m doctest p14_continued_fractions.py

"""
# Continued Fractions

A *finite continued fraction* with `k` terms is an expression of this form:

```text
              n(1)
---------------------------------
                  n(2)
d(1) + --------------------------
                      n(3)
       d(2) + -------------------
                           n(k)
              d(3) + ... + ------
                            d(k)
```

In one line: `n(1) / (d(1) + n(2) / (d(2) + n(3) / (... + n(k) / d(k))))`.
Here `n` and `d` are functions that take the index `i`, an integer from 1 to
`k`, and return the `i`-th numerator and the `i`-th denominator.

Write two functions.

- `cont_frac(n, d, k)` returns the value of the continued fraction with `k`
  terms, for a positive integer `k`. The fraction is easiest to compute from
  the inside out: start with the term for `k` and work back to the term
  for 1. `k` may be as large as 5000, so use a loop.
- `euler_e(k)` returns an approximation of the number e, the base of the
  natural logarithms. In 1737 Euler showed that e - 2 is the value of the
  continued fraction in which every `n(i)` is 1 and the `d(i)` are
  1, 2, 1, 1, 4, 1, 1, 6, 1, 1, 8, ...: at the indices 2, 5, 8, ... stand
  the even numbers 2, 4, 6, ..., and all the others are 1. Return 2 plus
  the value of this fraction with `k` terms.

## Restrictions

- Your solution must use `cont_frac`.
- Do not import anything.
"""


def cont_frac(n, d, k):
    """Return the value of the continued fraction of n and d with k terms.

    >>> cont_frac(lambda i: 1, lambda i: 1, 1)
    1.0
    >>> cont_frac(lambda i: 1, lambda i: 1, 2)
    0.5
    >>> round(cont_frac(lambda i: 1, lambda i: 1, 12), 6)
    0.618026
    """
    "*** YOUR CODE HERE ***"


def euler_e(k):
    """Return 2 plus Euler's continued fraction for e - 2 with k terms.

    >>> euler_e(1)
    3.0
    >>> round(euler_e(10), 6)
    2.718282
    """
    "*** YOUR CODE HERE ***"

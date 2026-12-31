# Week 5 Practice - Problem 8 - Standard (about 12 minutes)
# Check the examples:  python3 -m doctest p08_smoothing_a_function.py

"""
# Smoothing a Function

Smoothing is an idea from signal processing. If `f` is a function and `dx`
is a small number, the *smoothed* version of `f` is the function whose
value at `x` is the average of the three numbers `f(x - dx)`, `f(x)`, and
`f(x + dx)`.

Write two functions.

- `smooth(f, dx)` returns the smoothed version of `f`.
- `n_fold_smooth(f, dx, n)` returns the function that is obtained by
  smoothing `f` `n` times: the smoothed version of the smoothed version of
  ... `f`. `n` is a non-negative integer. For `n` equal to 0 the result
  behaves like `f` itself.

`f` takes a number and returns a number.

## Restrictions

- Your solution must use `smooth`.
"""


def smooth(f, dx):
    """Return the function that maps x to the average of f(x - dx), f(x), f(x + dx).

    >>> smooth(lambda x: x * x, 3)(0)
    6.0
    >>> smooth(lambda x: 2 * x + 1, 5)(10)
    21.0
    """
    "*** YOUR CODE HERE ***"


def n_fold_smooth(f, dx, n):
    """Return the function that is obtained by smoothing f n times.

    >>> n_fold_smooth(lambda x: x * x, 3, 2)(0)
    12.0
    >>> n_fold_smooth(lambda x: x * x, 3, 0)(4)
    16
    """
    "*** YOUR CODE HERE ***"

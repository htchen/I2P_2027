# Week 5 Practice - Problem 13 - Intermediate (about 20 minutes)
# Check the examples:  python3 -m doctest p13_iterative_improvement.py

"""
# Iterative Improvement

Many numerical methods have the same form: start with a guess, and as long
as the guess is not good enough, improve it. Write this form once, as a
function that makes functions.

`iterative_improve(good_enough, improve)` takes two functions. Each of them
takes a guess. `good_enough` returns `True` or `False`, and `improve`
returns a better guess. `iterative_improve` returns a function that takes a
first guess and returns the first value in the sequence guess,
improve(guess), improve(improve(guess)), ... that is good enough. It may
take 100000 improvements to get there, so use a loop.

Then write two functions in terms of it.

- `sqrt(a)` returns an approximation of the square root of the positive
  number `a`. Start from the guess 1.0. A guess `y` is good enough when
  `y * y` differs from `a` by less than 0.000001. A guess `y` is improved by
  taking the average of `y` and `a / y`.
- `fixed_point(f, guess)` returns an approximate fixed point of `f`. A guess
  `x` is good enough when `f(x)` differs from `x` by less than 0.00001. A
  guess is improved by applying `f` to it.

## Restrictions

- Your solution must use `iterative_improve`.
- Do not import anything.
"""


def iterative_improve(good_enough, improve):
    """Return a function that improves a guess until it is good enough.

    >>> iterative_improve(lambda x: x >= 100, lambda x: 2 * x)(3)
    192
    >>> iterative_improve(lambda x: x >= 100, lambda x: 2 * x)(500)
    500
    """
    "*** YOUR CODE HERE ***"


def sqrt(a):
    """Return an approximation of the square root of the positive number a.

    >>> round(sqrt(9), 3)
    3.0
    >>> round(sqrt(2), 3)
    1.414
    """
    "*** YOUR CODE HERE ***"


def fixed_point(f, guess):
    """Return a number x for which f(x) differs from x by less than 0.00001.

    >>> round(fixed_point(lambda x: x / 2 + 1, 10.0), 3)
    2.0
    """
    "*** YOUR CODE HERE ***"

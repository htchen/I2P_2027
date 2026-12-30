# Week 3 Practice - Problem 12 - Intermediate (about 25 minutes)
# Check the examples:  python3 -m doctest p12_newton_square_root.py

"""
# Square Root by Newton's Method

Newton's method computes the square root of a positive number `x` by
improving a guess again and again. If `guess` is an approximation of the
square root, the average of `guess` and `x / guess` is a better one.

Define three functions.

- `improve(guess, x)` returns the better guess: the average of `guess` and
  `x / guess`.
- `good_enough(guess, x)` returns whether `guess` is accurate enough: the
  difference between `guess * guess` and `x`, taken without its sign, is at
  most one millionth of `x`.
- `sqrt_newton(x)` starts with the guess 1.0 and improves it until it is good
  enough. It returns the first guess that is good enough. It must use the
  other two functions.

`x` and `guess` are positive numbers. The result of `sqrt_newton` is accepted
if it differs from the exact square root by at most one millionth of the
exact square root.

## Restrictions

- Do not use the `**` operator.
- Your solution must use `improve`.
- Your solution must use `good_enough`.
- Do not use recursion; no function may call itself.
- Do not import anything.
"""


def improve(guess, x):
    """Return a better approximation of the square root of x than guess.

    >>> improve(1.0, 2)
    1.5
    >>> improve(2.0, 9)
    3.25
    """
    "*** YOUR CODE HERE ***"


def good_enough(guess, x):
    """Return whether guess * guess differs from x by at most a millionth of x.

    >>> good_enough(1.5, 2)
    False
    >>> good_enough(1.4142136, 2)
    True
    """
    "*** YOUR CODE HERE ***"


def sqrt_newton(x):
    """Return an approximation of the square root of the positive number x.

    >>> round(sqrt_newton(2), 5)
    1.41421
    >>> round(sqrt_newton(144), 5)
    12.0
    """
    "*** YOUR CODE HERE ***"

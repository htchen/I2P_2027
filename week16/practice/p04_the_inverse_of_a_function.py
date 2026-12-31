# Week 16 Practice - Problem 4 - Fundamental (about 10 minutes)
# Check the examples:  python3 -m doctest p04_the_inverse_of_a_function.py

"""
# The Inverse of a Function

The function `square` takes 5 to 25. The question in the other direction
is: which number does `square` take to 25? A function that answers such
questions for a function `f` is an *inverse* of `f`.

Write `inverse(f)`. `f` is a function that takes an integer that is not
negative and returns a number. It never goes down: `f(0)` <= `f(1)` <=
`f(2)` <= ..., and it grows beyond every number.

`inverse(f)` returns a function of one argument `y`. That function
returns the smallest integer `x` >= 0 for which `f(x)` >= `y`.

For `square`, the inverse takes 25 to 5. It takes 26 to 6, because
`square(5)` is still smaller than 26. So it is the square root, rounded
up.

`inverse(f)` itself must not call `f`: the work begins when the function
that it returns is called. In the tests the answer `x` is at most 100000,
so the search may try 0, 1, 2, ... one after the other.

## Restrictions

- Do not import anything.
"""


def inverse(f):
    """Return the function that takes y to the smallest x >= 0 with f(x) >= y.

    >>> root = inverse(lambda x: x * x)
    >>> root(25)
    5
    >>> root(26)
    6
    >>> root(0)
    0
    >>> inverse(lambda x: 2 ** x)(1000)
    10
    >>> inverse(lambda x: 3 * x + 1)(10)
    3
    """
    "*** YOUR CODE HERE ***"

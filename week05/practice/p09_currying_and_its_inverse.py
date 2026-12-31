# Week 5 Practice - Problem 9 - Standard (about 10 minutes)
# Check the examples:  python3 -m doctest p09_currying_and_its_inverse.py

"""
# Currying and Its Inverse

The lecture defined `curry2`, which changes a function of two arguments
into a function that takes them one at a time. Write three more functions
of the same family. Each of them takes a function and returns a function.

- `uncurry2(g)` is the inverse of `curry2`. `g` takes its two arguments one
  at a time, as in `g(x)(y)`. The function that `uncurry2` returns takes
  both at once and returns the same value.
- `flip(f)` returns a function that does what `f` does with its two
  arguments in the other order: `flip(f)(x, y)` is `f(y, x)`.
- `curry3(f)` does for a function of three arguments what `curry2` does for
  a function of two: `curry3(f)(x)(y)(z)` is `f(x, y, z)`.
"""


def uncurry2(g):
    """Return the function f for which f(x, y) is g(x)(y).

    >>> uncurry2(lambda x: lambda y: x - y)(10, 3)
    7
    """
    "*** YOUR CODE HERE ***"


def flip(f):
    """Return the function that calls f with its two arguments exchanged.

    >>> flip(pow)(2, 10)
    100
    >>> flip(lambda a, b: a - b)(1, 10)
    9
    """
    "*** YOUR CODE HERE ***"


def curry3(f):
    """Return the function g for which g(x)(y)(z) is f(x, y, z).

    >>> curry3(lambda a, b, c: a * 100 + b * 10 + c)(1)(2)(3)
    123
    """
    "*** YOUR CODE HERE ***"

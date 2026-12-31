# Week 13 Practice - Problem 2 - Fundamental (about 8 minutes)
# Check the examples:  python3 -m doctest p02_a_promise_as_an_object.py

"""
# A Promise as an Object

The lecture built a promise from a function with local state. Write the
same thing as a class.

- `Promise(compute)` takes a function without parameters. It makes the
  promise and calls nothing.
- `p.force()` returns the value of `compute()`. The function is called at
  the first call of `force`. Every later call of `force` returns the same
  value and calls nothing.
- `p.is_ready()` returns `True` if the value has been computed, and
  `False` otherwise. It never computes the value itself.

The value may be anything, also `None` or a false value such as `0`. Every
promise has a value of its own: forcing one promise says nothing about
another.
"""


class Promise:
    """A value that is computed when it is first asked for, and then kept.

    >>> def work():
    ...     print("working")
    ...     return 6 * 7
    >>> p = Promise(work)
    >>> p.is_ready()
    False
    >>> p.force()
    working
    42
    >>> p.force()
    42
    >>> p.is_ready()
    True
    """

    def __init__(self, compute):
        "*** YOUR CODE HERE ***"

    def force(self):
        """Return the value, and compute it first if that has not been done."""
        "*** YOUR CODE HERE ***"

    def is_ready(self):
        """Return True if the value has been computed."""
        "*** YOUR CODE HERE ***"

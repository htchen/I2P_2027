# Week 10 Practice - Problem 6 - Standard (about 12 minutes)
# Check the examples:  python3 -m doctest p06_a_monitored_function.py

"""
# A Monitored Function

When a program is tested, it is useful to know how often a function is
called. Write `make_monitored(f)`. The argument `f` is a function of one
argument. The result is a function `mf`, also of one argument, that keeps a
count of its own:

- `mf("how-many-calls?")` returns the count;
- `mf("reset-count")` sets the count back to 0 and returns `None`;
- for any other argument `x`, `mf(x)` adds 1 to the count and returns
  `f(x)`.

The count starts at 0. The two special strings are not passed on to `f`,
and they are not counted. `mf` calls `f` once for every other argument,
also for a string. Every function that `make_monitored` returns has a count
of its own.
"""


def make_monitored(f):
    """Return a function that works as the function f of one argument and
    counts how often it is called.

    >>> double = make_monitored(lambda x: 2 * x)
    >>> double(21)
    42
    >>> double("ab")
    'abab'
    >>> double("how-many-calls?")
    2
    >>> double("reset-count")
    >>> double("how-many-calls?")
    0
    >>> double(5)
    10
    >>> double("how-many-calls?")
    1
    """
    "*** YOUR CODE HERE ***"

# Week 14 Practice - Problem 3 - Fundamental (about 8 minutes)
# Check the examples:  python3 -m doctest p03_what_happened.py

"""
# What Happened?

Write `outcome(function, argument)`, which calls `function(argument)`
once and reports what happened, as a tuple.

- If the call returns a value `v`, the report is `("value", v)`.
- If the call raises an exception `e` of the class `Exception` or of one
  of its subclasses, the report is `("error", name, message)`. `name` is
  the name of the class of `e`, a string such as `"ZeroDivisionError"`,
  and `message` is `str(e)`.

So no exception of these classes leaves `outcome`, whatever the function
does.
"""


def outcome(function, argument):
    """Call function(argument) once, and return a report of what happened.

    >>> outcome(int, "42")
    ('value', 42)
    >>> outcome(int, "x")
    ('error', 'ValueError', "invalid literal for int() with base 10: 'x'")
    >>> outcome(lambda x: 10 / x, 0)
    ('error', 'ZeroDivisionError', 'division by zero')
    """
    "*** YOUR CODE HERE ***"

# Week 13 Practice - Problem 1 - Fundamental (about 6 minutes)
# Check the examples:  python3 -m doctest p01_the_first_answer.py

"""
# The First Answer

`thunks` is a list of functions without parameters. Each of them looks for
an answer: it returns the answer, or `None` if it has found none.

Write `first_value(thunks, make_default)`. It calls the functions of the
list in order and returns the first result that is not `None`. If no
function of the list has an answer, it returns the value of
`make_default()`; `make_default` is a function without parameters as well.

The function does no more work than it must. It calls no function of the
list after the one that gave the answer, it calls no function twice, and
it calls `make_default` only when the list has given no answer. An answer
may be any value except `None`, also a false one such as `0` or `""`.
"""


def first_value(thunks, make_default):
    """Return the first result of the thunks that is not None, or the value of
    make_default() if there is none.

    >>> first_value([lambda: None, lambda: 7, lambda: 1 / 0], lambda: 0)
    7
    >>> first_value([lambda: None, lambda: None], lambda: "no answer")
    'no answer'
    >>> first_value([lambda: 0, lambda: 5], lambda: 1 / 0)
    0
    """
    "*** YOUR CODE HERE ***"

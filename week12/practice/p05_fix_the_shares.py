# Week 12 Practice - Problem 5 - Fundamental (about 8 minutes)
# Check the examples:  python3 -m doctest p05_fix_the_shares.py

"""
# Fix the Shares

`shares(amounts)` is meant to return a list with the share of each amount
in the total: the amount divided by the sum of all the amounts. `amounts`
is an iterable of positive numbers. It may be a list, a tuple, or a range,
and it may also be an iterator, such as a generator or the result of `map`.

The function below is right for a list. For some other arguments it
returns a wrong list, and Python reports no error. Find the mistake and
correct it. Change as little as you can.
"""


def shares(amounts):
    """Return the list of the shares of the amounts in their total.

    >>> shares([1, 3])
    [0.25, 0.75]
    >>> shares(iter([1, 3]))
    [0.25, 0.75]
    >>> shares(map(abs, [-5, 1, -2]))
    [0.625, 0.125, 0.25]
    """
    total = sum(amounts)
    return [amount / total for amount in amounts]

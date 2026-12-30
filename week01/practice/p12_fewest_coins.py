# Week 1 Practice - Problem 12 - Intermediate (about 20 minutes)
# Check the examples:  python3 -m doctest p12_fewest_coins.py

"""
# Fewest Coins

Coins come in four values: 50, 10, 5, and 1. Write a function
`fewest_coins(amount)` that returns the smallest number of coins whose values
add up to `amount`.

For these four values the smallest number is reached by taking the largest
coin as many times as possible, then the next largest, and so on. For
example, 68 = 50 + 10 + 5 + 1 + 1 + 1 needs 6 coins.

`amount` is a non-negative integer.
"""


def fewest_coins(amount):
    """Return the smallest number of coins of values 50, 10, 5, 1 that make amount.

    >>> fewest_coins(68)
    6
    >>> fewest_coins(50)
    1
    >>> fewest_coins(9)
    5
    """
    "*** YOUR CODE HERE ***"

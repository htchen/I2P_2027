# Week 4 Practice - Problem 7 - Standard (about 10 minutes)
# Check the examples:  python3 -m doctest p07_hailstone_length.py

"""
# Hailstone Length

Start with a positive integer `n` and repeat this step until the number is 1:

- if the number is even, halve it;
- if the number is odd, multiply it by 3 and add 1.

The numbers that appear form the hailstone sequence of `n`. From 6 the
sequence is 6, 3, 10, 5, 16, 8, 4, 2, 1. It has 9 terms.

Write a recursive function `hailstone_length(n)` that returns the number of
terms of the hailstone sequence of `n`. Both `n` and the final 1 are
counted. The sequence of 1 is the single term 1. (Last week's example
`hailstone_steps` counted the steps with a loop. The number of terms is one
more than the number of steps.)

`n` is a positive integer whose sequence has fewer than 300 terms. Nobody
has proved that the sequence reaches 1 for every `n`, but it does for every
number that has ever been tried.

## Restrictions

- Your solution must be recursive.
- Do not use loops or comprehensions.
"""


def hailstone_length(n):
    """Return the number of terms of the hailstone sequence that starts at n.

    >>> hailstone_length(6)
    9
    >>> hailstone_length(8)
    4
    >>> hailstone_length(1)
    1
    """
    "*** YOUR CODE HERE ***"

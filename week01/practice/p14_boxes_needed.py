# Week 1 Practice - Problem 14 - Intermediate (about 20 minutes)
# Check the examples:  python3 -m doctest p14_boxes_needed.py

"""
# Boxes Needed

A box holds at most `capacity` items. Write a function
`boxes_needed(items, capacity)` that returns the smallest number of boxes
that can hold `items` items.

`items` is a non-negative integer and `capacity` is a positive integer. The
result is an integer, and it must be exact even when the arguments have
thirty digits. Use integer arithmetic only.

## Restrictions

- Do not use the `/` operator.
- Do not use `math`.
"""


def boxes_needed(items, capacity):
    """Return the smallest number of boxes of the given capacity for the items.

    >>> boxes_needed(10, 5)
    2
    >>> boxes_needed(11, 5)
    3
    >>> boxes_needed(0, 5)
    0
    """
    "*** YOUR CODE HERE ***"

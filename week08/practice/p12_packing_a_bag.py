# Week 8 Practice - Problem 12 - Intermediate (about 18 minutes)
# Check the examples:  python3 -m doctest p12_packing_a_bag.py

"""
# Packing a Bag

A bag carries a total weight of at most `limit`. The things that may go
into it are in the tuple `items`: an item is a tuple `(weight, value)` of
two positive integers. Every item is there once, so it is either packed or
left behind.

Write `best_value(limit, items)`, which returns the largest total value
that a bag with the given limit can hold. `limit` is a non-negative
integer. A bag that holds nothing has the value 0.

No simple rule finds the answer: not "the most valuable items first", and
not "the lightest items first". Look at every possibility with a tree
recursion: the first item is packed, or it is left behind. A recursion
that counts adds the results of its cases; this one takes the larger of
them.

The hidden tests have at most 12 items.

## Restrictions

- Your solution must be recursive.
- Do not import anything.
"""


def best_value(limit, items):
    """Return the largest total value of items whose total weight is at most limit.

    >>> best_value(10, ((6, 30), (5, 20), (5, 20)))
    40
    >>> best_value(7, ((1, 1), (3, 4), (4, 5), (5, 7)))
    9
    >>> best_value(4, ((5, 10),))
    0
    """
    "*** YOUR CODE HERE ***"

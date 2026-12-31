# Week 12 Practice - Problem 7 - Standard (about 15 minutes)
# Check the examples:  python3 -m doctest p07_taking_turns.py

"""
# Taking Turns

Write the generator function `alternate(a, b)`. `a` and `b` are iterables.
The generator yields the first item of `a`, then the first item of `b`,
then the second item of `a`, then the second item of `b`, and so on. When
one of the two has no more items, the generator yields the items that are
left in the other one, in order, and then it ends.

Each of the two may be an iterator without end, and an item may be any
value, also `None`. The generator works one item at a time: when it has
yielded `m` items it has asked the two iterables together for no more than
`m + 1` items.

## Restrictions

- Do not import anything.
"""


def alternate(a, b):
    """Yield the items of a and b in turns, and then what is left of the longer one.

    >>> list(alternate([1, 2, 3], "abc"))
    [1, 'a', 2, 'b', 3, 'c']
    >>> list(alternate("ab", [1, 2, 3, 4, 5]))
    ['a', 1, 'b', 2, 3, 4, 5]
    >>> list(alternate([1, 2, 3], []))
    [1, 2, 3]
    """
    "*** YOUR CODE HERE ***"

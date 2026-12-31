# Week 12 Practice - Problem 4 - Fundamental (about 8 minutes)
# Check the examples:  python3 -m doctest p04_round_and_round.py

"""
# Round and Round

Write the generator function `cycle(items)`. `items` is a sequence: a list,
a tuple, a string, or a range. The generator yields the items in order, and
after the last one it starts again with the first, without end.

If the sequence is empty there is nothing to yield, and the generator ends
at once.

The tests do not change `items` while a generator is in use.

## Restrictions

- Do not import anything.
"""


def cycle(items):
    """Yield the items of a sequence again and again, without end.

    >>> lights = cycle(["red", "green", "amber"])
    >>> [next(lights) for _ in range(5)]
    ['red', 'green', 'amber', 'red', 'green']
    >>> [turn for turn, _ in zip(cycle("ab"), range(5))]
    ['a', 'b', 'a', 'b', 'a']
    >>> list(cycle([]))
    []
    """
    "*** YOUR CODE HERE ***"

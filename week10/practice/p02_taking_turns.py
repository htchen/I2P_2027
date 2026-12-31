# Week 10 Practice - Problem 2 - Fundamental (about 8 minutes)
# Check the examples:  python3 -m doctest p02_taking_turns.py

"""
# Taking Turns

Write `make_cycle(items)`. It returns a function of no arguments that hands
out the items of the sequence `items` in turn: the first call returns the
first item, the second call the second item, and so on. After the last item
the function begins again with the first.

`items` is a list or a tuple with at least one item, and it stays as it is.
Every function that `make_cycle` returns keeps a place of its own: a call
of one of them does not move another.
"""


def make_cycle(items):
    """Return a function of no arguments that returns the items of the
    sequence items one after the other, and begins again after the last.

    >>> light = make_cycle(["green", "yellow", "red"])
    >>> light()
    'green'
    >>> light()
    'yellow'
    >>> light()
    'red'
    >>> light()
    'green'
    """
    "*** YOUR CODE HERE ***"

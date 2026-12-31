# Week 10 Practice - Problem 8 - Standard (about 12 minutes)
# Check the examples:  python3 -m doctest p08_turning_a_table_around.py

"""
# Turning a Table Around

A dictionary finds the value of a key at once. The question in the other
direction, "which keys have this value?", needs a second table.

Write `invert(table)`. It returns a new dictionary whose keys are the
values of the dictionary `table`. The value of each of them is the list of
all keys of `table` that have that value, in the order in which `table`
gives them. For the table `{"ann": "tea", "bob": "milk", "cho": "tea"}`
the result is `{"tea": ["ann", "cho"], "milk": ["bob"]}`.

`table` stays as it is. Its values are numbers, strings, or tuples of
these. The hidden tests look at the order of the keys inside each list, but
not at the order of the keys of the result.

## Restrictions

- Do not import anything.
"""


def invert(table):
    """Return a dictionary from each value of the dictionary table to the
    list of the keys that have that value.

    >>> drinks = {"ann": "tea", "bob": "milk", "cho": "tea"}
    >>> invert(drinks)
    {'tea': ['ann', 'cho'], 'milk': ['bob']}
    >>> invert({1: 1, 2: 4, -2: 4, -1: 1, 0: 0})[4]
    [2, -2]
    >>> invert({})
    {}
    """
    "*** YOUR CODE HERE ***"

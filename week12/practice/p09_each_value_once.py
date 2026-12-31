# Week 12 Practice - Problem 9 - Standard (about 12 minutes)
# Check the examples:  python3 -m doctest p09_each_value_once.py

"""
# Each Value Once

Write the generator function `distinct(iterable)`. The generator yields
the items of the iterable in the order in which they come, but it yields a
value only the first time that the value appears. Two items are the same
value if they are equal with `==`.

The items are numbers, strings, or tuples of them, so they can be put into
a set. A series may hold many thousands of different values: keep the
values that were seen in a set, where a search is fast, and not in a list.

The iterable may be an iterator without end. The generator works one item
at a time: it yields a new value as soon as it has seen it, and it asks
for the next item only when that is wanted.

## Restrictions

- Do not import anything.
"""


def distinct(iterable):
    """Yield each value of the iterable the first time that it appears.

    >>> list(distinct([3, 1, 3, 2, 1, 3]))
    [3, 1, 2]
    >>> "".join(distinct("mississippi"))
    'misp'
    >>> remainders = distinct(k * k % 7 for k in range(10 ** 9))
    >>> next(remainders), next(remainders), next(remainders), next(remainders)
    (0, 1, 4, 2)
    """
    "*** YOUR CODE HERE ***"

# Week 12 Practice - Problem 6 - Standard (about 12 minutes)
# Check the examples:  python3 -m doctest p06_the_leading_items.py

"""
# The Leading Items

Write the generator function `take_while(test, iterable)`. `test` is a
function of one argument. The generator yields the items of the iterable in
order, as long as `test(item)` is true. At the first item for which the
test is false the generator ends: it yields neither that item nor any item
after it, even one for which the test is true again.

The iterable may be an iterator without end, so the generator works one
item at a time. It calls `test` once for each item that it has asked for,
and it asks for no item after the first one that fails the test.

## Restrictions

- Do not import anything.
"""


def take_while(test, iterable):
    """Yield the items of the iterable up to the first one that fails the test.

    >>> list(take_while(lambda x: x < 10, [1, 4, 9, 16, 25, 4, 1]))
    [1, 4, 9]
    >>> "".join(take_while(lambda c: c != " ", "two words"))
    'two'
    >>> list(take_while(lambda x: x % 2 == 0, [1, 2, 4]))
    []
    """
    "*** YOUR CODE HERE ***"

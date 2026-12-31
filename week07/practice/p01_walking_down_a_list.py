# Week 7 Practice - Problem 1 - Fundamental (about 8 minutes)
# Check the examples:  python3 -m doctest p01_walking_down_a_list.py

"""
# Walking Down a List

Write three functions on linked lists. A linked list is `nil` or a pair of
an item and a linked list. Take the lists apart with `first`, `rest`, and
`is_nil` from the module `sicp`.

- `second(s)` returns the second item of the linked list `s`, which has at
  least two items.
- `largest(s)` returns the largest number of the linked list of numbers `s`,
  which is not empty.
- `contains(s, x)` returns `True` if some item of the linked list `s` is
  equal to `x`, and `False` otherwise.

The examples build their lists with `llist`, which your own code may not
use. The lists of the hidden tests have at most 150 items.

## Restrictions

- Work on linked lists with `pair`, `first`, `rest`, `nil`, and `is_nil`: no
  Python lists, no indexing or slicing, no `for` and no comprehensions, and no
  `llist` or `to_list`.
"""


from sicp import pair, first, rest, nil, is_nil


def second(s):
    """Return the second item of the linked list s.

    >>> from sicp import llist
    >>> second(llist(3, 1, 4))
    1
    >>> second(pair("a", pair("b", nil)))
    'b'
    """
    "*** YOUR CODE HERE ***"


def largest(s):
    """Return the largest number of the linked list s, which is not empty.

    >>> from sicp import llist
    >>> largest(llist(3, 1, 4, 1, 5))
    5
    >>> largest(llist(-2, -7))
    -2
    """
    "*** YOUR CODE HERE ***"


def contains(s, x):
    """Return True if some item of the linked list s is equal to x.

    >>> from sicp import llist
    >>> contains(llist(3, 1, 4), 4)
    True
    >>> contains(llist(3, 1, 4), 9)
    False
    >>> contains(nil, 9)
    False
    """
    "*** YOUR CODE HERE ***"

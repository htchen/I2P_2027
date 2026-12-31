# Week 7 Practice - Problem 6 - Standard (about 12 minutes)
# Check the examples:  python3 -m doctest p06_no_repeats_in_a_row.py

"""
# No Repeats in a Row

`compress(s)` takes a linked list and returns a linked list in which every
run of equal neighbours is replaced by one item. The order of the items is
kept. An item may still occur more than once in the result, if its
occurrences were not next to each other.

For example, the list (1 1 2 3 3 3 1) becomes (1 2 3 1).

Work with `pair`, `first`, `rest`, `nil`, and `is_nil`. The examples build
their lists with `llist`, which your own code may not use. The lists of the
hidden tests have at most 200 items.

## Restrictions

- Work on linked lists with `pair`, `first`, `rest`, `nil`, and `is_nil`: no
  Python lists, no indexing or slicing, no `for` and no comprehensions, and no
  `llist` or `to_list`.
"""


from sicp import pair, first, rest, nil, is_nil


# Define your helper functions here.


def compress(s):
    """Return the linked list s with every run of equal neighbours as one item.

    >>> from sicp import llist
    >>> compress(llist(1, 1, 2, 3, 3, 3, 1))
    pair(1, pair(2, pair(3, pair(1, nil))))
    >>> compress(llist("a", "b", "b", "a"))
    pair('a', pair('b', pair('a', nil)))
    >>> compress(nil)
    nil
    """
    "*** YOUR CODE HERE ***"

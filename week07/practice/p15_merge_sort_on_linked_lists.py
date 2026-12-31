# Week 7 Practice - Problem 15 - Challenging (about 35 minutes)
# Check the examples:  python3 -m doctest p15_merge_sort_on_linked_lists.py

"""
# Merge Sort on Linked Lists

Sort a linked list of numbers with the merge sort algorithm.

- `merge(s, t)` takes two linked lists whose numbers are in increasing
  order, and returns one linked list with all the items of both, in
  increasing order. A number may occur more than once, and then it occurs
  as often in the result.
- `merge_sort(s)` returns a linked list with the items of the linked list
  `s` in increasing order. A list with fewer than two items is sorted
  already. A longer list is split into two halves, each half is sorted, and
  the two sorted halves are merged.

The lists that the functions receive may be long, up to 2000 items, and two
things follow from that.

- A function that calls itself once for every item of a list runs out of
  frames. Walk down the lists with loops. A loop builds a linked list from
  its last item to its first, so you may have to reverse a list at the end.
  `merge_sort` may call itself, because each call works on a list of half
  the length.
- A method that compares every item with every other item does far too much
  work. Some hidden tests count how often two items are compared. For a
  list of 2000 items merge sort needs about 20000 comparisons, and the tests
  allow 100000. A method that puts one item after the other into its place
  needs about a million.

Work with `pair`, `first`, `rest`, `nil`, and `is_nil`. The examples build
their lists with `llist`, which your own code may not use.

## Restrictions

- Work on linked lists with `pair`, `first`, `rest`, `nil`, and `is_nil`: no
  Python lists, no indexing or slicing, no `for` and no comprehensions, and no
  `llist` or `to_list`.
"""


from sicp import pair, first, rest, nil, is_nil


# Define your helper functions here.


def merge(s, t):
    """Return the sorted linked list of all the items of the sorted lists s and t.

    >>> from sicp import llist
    >>> merge(llist(1, 4, 6), llist(2, 3, 9))
    pair(1, pair(2, pair(3, pair(4, pair(6, pair(9, nil))))))
    >>> merge(llist(1, 2), nil)
    pair(1, pair(2, nil))
    >>> merge(llist(5, 5), llist(5))
    pair(5, pair(5, pair(5, nil)))
    """
    "*** YOUR CODE HERE ***"


def merge_sort(s):
    """Return the linked list of the items of s in increasing order.

    >>> from sicp import llist
    >>> merge_sort(llist(3, 1, 4, 1, 5, 9, 2, 6))
    pair(1, pair(1, pair(2, pair(3, pair(4, pair(5, pair(6, pair(9, nil))))))))
    >>> merge_sort(llist(2, 1))
    pair(1, pair(2, nil))
    >>> merge_sort(nil)
    nil
    """
    "*** YOUR CODE HERE ***"

# Week 10 Practice - Problem 7 - Standard (about 15 minutes)
# Check the examples:  python3 -m doctest p07_sorting_in_place.py

"""
# Sorting in Place

`sorted(s)` returns a new list. This problem sorts a list *in place*, the
way many people sort the cards in their hand: the cards on the left are in
order, and the next card is moved to the left until it stands in its place.

Write two functions. Both change the list `s`, and both return `None`.

- `insert_into_sorted(s, k)`. The items at positions 0 to `k - 1` of `s`
  are in increasing order. The function moves the item at position `k` to
  the left, so that afterwards the items at positions 0 to `k` are in
  increasing order. The items after position `k` stay where they are.
- `insertion_sort(s)` puts all items of `s` in increasing order. It calls
  `insert_into_sorted` for one position after the other.

Items may occur more than once. The lists of the hidden tests have at most
300 items.

## Restrictions

- Do not use `sort`.
- Do not use `sorted`.
- Do not import anything.
- Your solution must use `insert_into_sorted`.
"""


def insert_into_sorted(s, k):
    """Move the item at position k of the list s to the left, so that the
    items at positions 0 to k are in increasing order. The items at
    positions 0 to k - 1 are in increasing order already.

    >>> hand = [2, 5, 8, 3, 9, 1]
    >>> insert_into_sorted(hand, 3)
    >>> hand
    [2, 3, 5, 8, 9, 1]
    >>> insert_into_sorted(hand, 4)
    >>> hand
    [2, 3, 5, 8, 9, 1]
    >>> insert_into_sorted(hand, 5)
    >>> hand
    [1, 2, 3, 5, 8, 9]
    """
    "*** YOUR CODE HERE ***"


def insertion_sort(s):
    """Put the items of the list s in increasing order.

    >>> numbers = [4, 1, 3, 1, 2]
    >>> insertion_sort(numbers)
    >>> numbers
    [1, 1, 2, 3, 4]
    >>> words = ["pear", "fig", "apple"]
    >>> print(insertion_sort(words))
    None
    >>> words
    ['apple', 'fig', 'pear']
    """
    "*** YOUR CODE HERE ***"

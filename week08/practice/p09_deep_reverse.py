# Week 8 Practice - Problem 9 - Standard (about 12 minutes)
# Check the examples:  python3 -m doctest p09_deep_reverse.py

"""
# Deep Reverse

The items of a *nested list* are atoms and nested lists. An atom is a
value that is not a list: here, a number or a string. In Lisp notation,
`((1 2) 3 (4 (5 6)))` is a nested list of three items.

Write `deep_reverse(x)`, which returns a nested list like the nested list
`x` with the items in reverse order, at every level: the items of `x` are
reversed, the items of every list among them are reversed, and so on.

```text
(1 2 3)               ->  (3 2 1)
((1 2) (3 4))         ->  ((4 3) (2 1))
((1 2) 3 (4 (5 6)))   ->  (((6 5) 4) 3 (2 1))
```

The lists are linked lists of the module `sicp`: take them apart with
`first`, `rest`, `is_nil`, and `is_pair`, and build the result with `pair`
and `nil`. Do not change `x`: the result is a new list. The examples build
their lists with `llist` and display them with `show`; your own code may
not use `llist`.

The lists of the hidden tests have at most 300 items each, and no list is
nested more than 100 deep.

## Restrictions

- Work on linked lists with `pair`, `first`, `rest`, `nil`, and `is_nil`: no
  Python lists, no indexing or slicing, no `for` and no comprehensions, and no
  `llist` or `to_list`.
- Your solution must be recursive.
"""


from sicp import pair, first, rest, nil, is_nil, is_pair


def deep_reverse(x):
    """Return the nested list x with the items reversed at every level.

    >>> from sicp import llist, show
    >>> show(deep_reverse(llist(1, 2, 3)))
    '(3 2 1)'
    >>> show(deep_reverse(llist(llist(1, 2), llist(3, 4))))
    '((4 3) (2 1))'
    >>> show(deep_reverse(llist(llist(1, 2), 3, llist(4, llist(5, 6)))))
    '(((6 5) 4) 3 (2 1))'
    """
    "*** YOUR CODE HERE ***"


# Define your helper functions here.

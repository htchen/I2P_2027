# Week 9 Practice - Problem 12 - Intermediate (about 18 minutes)
# Check the examples:  python3 -m doctest p12_ordered_sets.py

"""
# Ordered Sets

A set of numbers is stored as an ordered list, as in the lecture: the
elements are in increasing order, and no number is in the list twice.
`intersection_ordered` of the lecture walks along both lists at the same
time and never goes back. So its number of steps grows like the sum of the
two lengths, and not like their product.

Write two more operations in the same way.

- `union_ordered(s, t)` returns the ordered set of the numbers that are
  elements of `s` or of `t`.
- `difference_ordered(s, t)` returns the ordered set of the elements of `s`
  that are not elements of `t`.

Both results are ordered lists again, and the lists `s` and `t` stay as
they are.

Some of the hidden tests count how often two elements are compared with
each other. For two sets of 2000 elements, one walk along both lists
compares about 8000 times. The tests allow 16000, and they stop a call
that needs more. A search by halving for every element of `s` compares
about 40000 times, and a search from the front millions of times. Sorting
is not allowed either: the lists are in order already.

The sets of the hidden tests have up to 2000 elements. A recursion that
takes one element at a time would go too deep for them, so walk with a
loop, as `intersection_ordered` does.

## Restrictions

- Do not use `sorted`.
- Do not use `sort`.
- Do not use `set`.
- Do not use `frozenset`.
- Do not use `dict`.
"""


def union_ordered(s, t):
    """Return the ordered set of the numbers that are in s or in t.

    >>> union_ordered([1, 3, 5, 7], [2, 3, 4, 7, 8])
    [1, 2, 3, 4, 5, 7, 8]
    >>> union_ordered([1, 2], [])
    [1, 2]
    """
    "*** YOUR CODE HERE ***"


def difference_ordered(s, t):
    """Return the ordered set of the elements of s that are not in t.

    >>> difference_ordered([1, 3, 5, 7], [2, 3, 4, 7, 8])
    [1, 5]
    >>> difference_ordered([1, 2], [])
    [1, 2]
    """
    "*** YOUR CODE HERE ***"

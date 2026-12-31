# Week 9 Practice - Problem 3 - Fundamental (about 8 minutes)
# Check the examples:  python3 -m doctest p03_union_and_difference.py

"""
# Union and Difference

A set is stored as an unordered list, as in the lecture: a list in which no
value occurs twice. The elements are numbers or symbols. The functions
`is_element` and `adjoin` of the lecture are given.

Write three more operations on such sets.

- `union(s, t)` returns the set of the values that are elements of `s` or
  of `t`. The result holds the elements of `s` in their order, and after
  them the elements of `t` that are not in `s`, in their order.
- `difference(s, t)` returns the set of the elements of `s` that are not
  elements of `t`, in their order.
- `is_subset(s, t)` returns `True` if every element of `s` is an element of
  `t`, and `False` otherwise.

The lists `s` and `t` must stay as they are. Python has a type of its own
for sets, which Week 10 introduces. This problem is about the lists, so do
not use it.

## Restrictions

- Do not use `set`.
- Do not use `frozenset`.
- Do not use `dict`.
"""


def is_element(x, s):
    """Return True if x is an element of the set s."""
    for y in s:
        if y == x:
            return True
    return False


def adjoin(x, s):
    """Return the set that holds x and the elements of the set s."""
    if is_element(x, s):
        return s
    return s + [x]


def union(s, t):
    """Return the set of the values that are in the set s or in the set t.

    >>> union([3, 1, 4], [4, 5, 3, 9])
    [3, 1, 4, 5, 9]
    >>> union(["a", "b"], ["c"])
    ['a', 'b', 'c']
    """
    "*** YOUR CODE HERE ***"


def difference(s, t):
    """Return the set of the elements of the set s that are not in the set t.

    >>> difference([3, 1, 4, 5], [4, 9, 3])
    [1, 5]
    >>> difference(["a", "b"], ["c"])
    ['a', 'b']
    """
    "*** YOUR CODE HERE ***"


def is_subset(s, t):
    """Return True if every element of the set s is an element of the set t.

    >>> is_subset([4, 3], [3, 1, 4])
    True
    >>> is_subset([4, 2], [3, 1, 4])
    False
    """
    "*** YOUR CODE HERE ***"

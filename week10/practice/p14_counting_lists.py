# Week 10 Practice - Problem 14 - Intermediate (about 20 minutes)
# Check the examples:  python3 -m doctest p14_counting_lists.py

"""
# Counting Lists

How many lists are there in `[[1, 2], [3, [4]]]`? Four: the outer list,
`[1, 2]`, `[3, [4]]`, and `[4]`. The question is harder when a list is
shared.

```python
row = [0, 0]
grid = [row, row, row]
```

`grid` is displayed with three rows, but there are only two lists: `grid`,
and the one list that is its item three times. A list can even hold itself:

```python
loop = [1, 2]
loop.append(loop)
```

Write `count_lists(s)`. It returns the number of different list *objects*
that can be reached from the list `s`: `s` itself, the items of `s` that
are lists, the items of those that are lists, and so on. A list that is
reached in several ways is counted once. Two lists that are equal, but are
not the same object, are two lists. An item that is not a list is not
looked into. For `grid` the result is 2, and for `loop` it is 1.

Two hints. A list cannot be put into a set or be the key of a dictionary.
And `x in seen` compares with `==`, which takes two equal lists for one
list: keep the lists that were counted in a list, and compare with `is`.

The hidden tests reach at most 300 lists, and a recursion that follows the
items of the lists never has to go more than 100 calls deep.

## Restrictions

- Do not import anything.
"""


def count_lists(s):
    """Return the number of different list objects that can be reached
    from the list s, with s itself.

    >>> count_lists([[1, 2], [3, [4]]])
    4
    >>> row = [0, 0]
    >>> count_lists([row, row, row])
    2
    >>> count_lists([[0, 0], [0, 0], [0, 0]])
    4
    >>> loop = [1, 2]
    >>> loop.append(loop)
    >>> count_lists(loop)
    1
    """
    "*** YOUR CODE HERE ***"

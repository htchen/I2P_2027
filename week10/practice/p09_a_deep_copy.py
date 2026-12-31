# Week 10 Practice - Problem 9 - Standard (about 12 minutes)
# Check the examples:  python3 -m doctest p09_a_deep_copy.py

"""
# A Deep Copy

The slice `s[:]` copies a list, but only its outer row of boxes: a list
that is an item of `s` is shared by `s` and the copy. A change inside that
list shows in both.

```python
grid = [[1, 2], [3, 4]]
copy = grid[:]
copy[0][0] = 99
print(grid)             # [[99, 2], [3, 4]]
```

Write `deep_copy(s)`. It returns a new list that is equal to the list `s`
and shares no list with it: every list inside `s`, at every depth, is
copied as well. An item that is not a list is kept as it is. `s` itself
stays as it is.

In the hidden tests no list occurs twice inside `s`, and the lists are
nested at most 60 deep.

## Restrictions

- Your solution must be recursive.
- Do not import anything.
"""


def deep_copy(s):
    """Return a copy of the list s in which every list inside s, at every
    depth, is a new list.

    >>> grid = [[1, 2], [3, 4]]
    >>> copy = deep_copy(grid)
    >>> copy
    [[1, 2], [3, 4]]
    >>> copy[0][0] = 99
    >>> grid
    [[1, 2], [3, 4]]
    >>> deep_copy([1, [2, [3, [4]]], "five"])
    [1, [2, [3, [4]]], 'five']
    """
    "*** YOUR CODE HERE ***"

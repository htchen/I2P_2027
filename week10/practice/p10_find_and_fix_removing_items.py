# Week 10 Practice - Problem 10 - Standard (about 15 minutes)
# Check the examples:  python3 -m doctest p10_find_and_fix_removing_items.py

"""
# Find and Fix: Removing Items

`remove_all(s, x)` is supposed to remove every item that is equal to `x`
from the list `s`. It changes the list `s` itself, the items that remain
keep their order, and it returns `None`.

```python
def remove_all(s, x):
    for item in s:
        if item == x:
            s.remove(item)
```

For many lists the function does what it should. For others, an item that
is equal to `x` is still in the list afterwards. Do two things.

1. Bind the name `counterexample` to a tuple `(s, x)`: a list `s` of at
   most 6 integers and an integer `x`, such that the list still has an
   item equal to `x` after the call `remove_all(s, x)`.
2. Write `fixed_remove_all(s, x)`, which does for every list what
   `remove_all` is supposed to do.

The lists of the hidden tests have at most 1000 items.
"""


counterexample = ([1, 2, 1, 3], 1)


def fixed_remove_all(s, x):
    """Remove every item that is equal to x from the list s.

    >>> numbers = [1, 2, 1, 3]
    >>> fixed_remove_all(numbers, 1)
    >>> numbers
    [2, 3]
    >>> numbers = [5, 5, 1, 5, 5, 5]
    >>> print(fixed_remove_all(numbers, 5))
    None
    >>> numbers
    [1]
    """
    "*** YOUR CODE HERE ***"

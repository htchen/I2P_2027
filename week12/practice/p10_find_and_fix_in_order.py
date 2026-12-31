# Week 12 Practice - Problem 10 - Standard (about 15 minutes)
# Check the examples:  python3 -m doctest p10_find_and_fix_in_order.py

"""
# Find and Fix: In Order?

`in_order(iterable)` is supposed to return `True` if the items of the
iterable come in increasing order: no item is smaller than the item before
it. Two equal neighbours are in order. With no item or with one item the
answer is `True`. The argument may be an iterator, so the function reads
the items with `next` and does not use an index.

```python
def in_order(iterable):
    it = iter(iterable)
    for a in it:
        b = next(it, a)
        if b < a:
            return False
    return True
```

The function has a bug. Do two things.

1. Bind the name `counterexample` to a list of at most six numbers for
   which `in_order` returns the wrong answer. For many lists the function
   is right, so choose with care.
2. Write `fixed_in_order(iterable)`, which returns the correct answer for
   every iterable, also for an iterator, which can be read only once. It
   stops at the first item that is smaller than the item before it: after
   that item it asks for no more items. So it also answers for an iterator
   without end, if the items of that iterator are not in order.

## Restrictions

- Do not import anything.
"""


counterexample = [1, 2, 3, 4]


def fixed_in_order(iterable):
    """Return True if no item of the iterable is smaller than the item before it.

    >>> fixed_in_order([1, 2, 2, 5])
    True
    >>> fixed_in_order([1, 3, 2])
    False
    >>> fixed_in_order(iter("abcz"))
    True
    >>> fixed_in_order(k * (10 - k) for k in range(10 ** 9))
    False
    """
    "*** YOUR CODE HERE ***"

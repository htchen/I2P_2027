# Week 2 Practice - Problem 10 - Standard (about 12 minutes)
# Check the examples:  python3 -m doctest p10_find_and_fix_middle_of_three.py

"""
# Find and Fix: Middle of Three

The middle of three numbers is the one that comes second when the three are
arranged from smallest to largest. The middle of 7, 2, 5 is 5, and the
middle of 4, 9, 4 is 4. This function is supposed to return the middle of
its arguments, but it has a bug:

```python
def middle(a, b, c):
    if a < b < c or c < b < a:
        return b
    elif b < a < c or c < a < b:
        return a
    else:
        return c
```

Do two things.

1. Bind the names `a`, `b`, and `c` to three numbers for which
   `middle(a, b, c)` returns a wrong result. The function is right for most
   arguments, so choose with care.
2. Write `fixed_middle(a, b, c)`, which returns the middle of any three
   numbers.
"""


a = 1
b = 2
c = 3


def fixed_middle(a, b, c):
    """Return the middle of the three numbers a, b, and c.

    >>> fixed_middle(7, 2, 5)
    5
    >>> fixed_middle(4, 9, 4)
    4
    >>> fixed_middle(1, 2, 3)
    2
    """
    "*** YOUR CODE HERE ***"

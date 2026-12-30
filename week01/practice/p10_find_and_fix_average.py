# Week 1 Practice - Problem 10 - Standard (about 12 minutes)
# Check the examples:  python3 -m doctest p10_find_and_fix_average.py

"""
# Find and Fix: Average

This function is supposed to return the average of two numbers, but it has a
bug:

```python
def average(a, b):
    return a + b / 2
```

Do two things.

1. Bind the names `a` and `b` to two numbers for which `average(a, b)`
   returns a wrong result. For some arguments the buggy function happens to
   be right, so choose with care.
2. Write `fixed_average(a, b)`, which returns the correct average of any two
   numbers.
"""


a = 0
b = 0


def fixed_average(a, b):
    """Return the average of a and b.

    >>> fixed_average(1, 2)
    1.5
    >>> fixed_average(4, 6)
    5.0
    """
    "*** YOUR CODE HERE ***"

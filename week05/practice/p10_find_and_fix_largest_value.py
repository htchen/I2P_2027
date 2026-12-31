# Week 5 Practice - Problem 10 - Standard (about 12 minutes)
# Check the examples:  python3 -m doctest p10_find_and_fix_largest_value.py

"""
# Find and Fix: The Largest Value

This function is supposed to return the largest of the values `f(a)`,
`f(a + 1)`, ..., `f(b)`, for a function `f` and integers `a` and `b` with
`a` not greater than `b`. It has a bug:

```python
def largest_value(f, a, b):
    best = 0
    k = a
    while k <= b:
        if f(k) > best:
            best = f(k)
        k = k + 1
    return best
```

Do two things.

1. Bind the name `counter_f` to a function of one argument for which
   `largest_value(counter_f, 1, 5)` returns the wrong answer. Your function
   must return an integer for each of the arguments 1, 2, 3, 4, and 5. For
   many functions the buggy code is right, so choose with care.
2. Write `fixed_largest_value(f, a, b)`, which returns the correct answer
   for every function `f` and all integers `a` and `b` with `a` not greater
   than `b`. The range may contain 100000 integers.
"""


counter_f = lambda x: x


def fixed_largest_value(f, a, b):
    """Return the largest of f(a), f(a + 1), ..., f(b), for integers a <= b.

    >>> fixed_largest_value(lambda x: x * (10 - x), 0, 10)
    25
    >>> fixed_largest_value(lambda x: x - 20, 3, 7)
    -13
    """
    "*** YOUR CODE HERE ***"

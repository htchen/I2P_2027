# Week 4 Practice - Problem 10 - Standard (about 12 minutes)
# Check the examples:  python3 -m doctest p10_find_and_fix_increasing_digits.py

"""
# Find and Fix: Increasing Digits

The digits of a number are *increasing* if every digit is larger than the
digit to its left: 1359 and 28 are increasing, 1339 and 2027 are not. A
number with one digit is increasing.

This function is supposed to return whether the digits of the non-negative
integer `n` are increasing, but it has a bug:

```python
def is_increasing(n):
    if n < 10:
        return True
    if n // 10 % 10 >= n % 10:
        return False
    return is_increasing(n // 100)
```

Do two things.

1. Bind the name `counterexample` to an integer from 0 to 9999 for which
   `is_increasing` returns the wrong answer. For most arguments the buggy
   function is right, so choose with care.
2. Write `fixed_is_increasing(n)`, which returns the correct answer for
   every non-negative integer `n`. Keep the idea of the recursion.

## Restrictions

- Your solution must be recursive.
- Do not use loops or comprehensions.
- Do not use `str`.
"""


counterexample = 0


def fixed_is_increasing(n):
    """Return whether every decimal digit of n is larger than the digit to its left.

    >>> fixed_is_increasing(1359)
    True
    >>> fixed_is_increasing(1339)
    False
    >>> fixed_is_increasing(7)
    True
    """
    "*** YOUR CODE HERE ***"

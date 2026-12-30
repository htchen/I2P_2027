# Week 2 Practice - Problem 12 - Intermediate (about 20 minutes)
# Check the examples:  python3 -m doctest p12_logic_without_if.py

"""
# Logic Without `if`

Define two predicates on boolean values.

- `xor(a, b)`, "exclusive or", returns `True` if exactly one of `a` and `b`
  is `True`, and `False` otherwise.
- `majority(a, b, c)` returns `True` if at least two of `a`, `b`, and `c`
  are `True`, and `False` otherwise.

Every argument is `True` or `False`.

## Restrictions

- Combine values only with `and`, `or`, and `not`: no `if`, no comparison
  operators, and no arithmetic.
"""


def xor(a, b):
    """Return whether exactly one of the booleans a and b is True.

    >>> xor(True, False)
    True
    >>> xor(True, True)
    False
    >>> xor(False, False)
    False
    """
    "*** YOUR CODE HERE ***"


def majority(a, b, c):
    """Return whether at least two of the booleans a, b, and c are True.

    >>> majority(True, True, False)
    True
    >>> majority(False, True, False)
    False
    """
    "*** YOUR CODE HERE ***"

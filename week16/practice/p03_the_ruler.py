# Week 16 Practice - Problem 3 - Fundamental (about 8 minutes)
# Check the examples:  python3 -m doctest p03_the_ruler.py

"""
# The Ruler

Look at the marks of a ruler. The shortest marks stand at every second
place. Between them stand marks of the next length, at every second place
that is left, and so on:

```text
1 2 1 3 1 2 1 4 1 2 1 3 1 2 1
```

The pattern contains itself. The row for the length 4 is the row for the
length 3, then a 4, and then the row for the length 3 once more.

Write the recursive function `ruler(n)`, which returns the row for the
length `n` as a string of digits, without spaces. `n` is an integer from
0 to 9. The row for the length 0 is the empty string.

The function needs the row for `n` - 1 twice. Do not compute it twice:
call once and name the value, as the lecture does with `small`.

## Restrictions

- Your solution must be recursive.
- Do not import anything.
"""


def ruler(n):
    """Return the marks of a ruler up to the length n, as a string of digits.

    >>> ruler(1)
    '1'
    >>> ruler(2)
    '121'
    >>> ruler(3)
    '1213121'
    >>> ruler(4)
    '121312141213121'
    >>> ruler(0)
    ''
    """
    "*** YOUR CODE HERE ***"

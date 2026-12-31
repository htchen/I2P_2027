# Week 8 Practice - Problem 14 - Intermediate (about 20 minutes)
# Check the examples:  python3 -m doctest p14_balanced_parentheses.py

"""
# Balanced Parentheses

A string of parentheses is *balanced* if every `(` is closed by a `)`
after it, and every `)` closes a `(` before it. So `(()())` and `()(())`
are balanced, and `())(` and `(()` are not. A way to check: read the string
from left to right and count the parentheses that are open; the count
never falls below 0, and it is 0 at the end.

Write `balanced(n)`, which returns the list of all balanced strings with
`n` opening and `n` closing parentheses. `n` is a non-negative integer.
The strings are in increasing order, the order in which `sorted` puts
strings: `(` comes before `)`.

Plan before you write. A recursion needs to know more than `n`: build the
strings from left to right, and let a helper function know how many
parentheses of each kind are still to be written. Which parenthesis may
come next?

The hidden tests use `n` up to 6, for which there are 132 strings.

## Restrictions

- Your solution must be recursive.
- Do not import anything.
"""


def balanced(n):
    """Return the list of all balanced strings of n pairs of parentheses.

    >>> balanced(1)
    ['()']
    >>> balanced(2)
    ['(())', '()()']
    >>> balanced(3)
    ['((()))', '(()())', '(())()', '()(())', '()()()']
    """
    "*** YOUR CODE HERE ***"


# Define your helper functions here.

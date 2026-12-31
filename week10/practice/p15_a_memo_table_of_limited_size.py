# Week 10 Practice - Problem 15 - Challenging (about 30 minutes)
# Check the examples:  python3 -m doctest p15_a_memo_table_of_limited_size.py

"""
# A Memo Table of Limited Size

`memo` of the lecture keeps every result that it has computed, so its table
grows without limit. A program that runs for a long time cannot afford
that. This problem keeps the results that were used most recently and
forgets the others.

Write `memo_limited(f, size)`. `f` is a function of one argument, and
`size` is a whole number, at least 1. The result is a function `g` of one
argument that has a table of its own with room for `size` results. A call
`g(x)` works as follows.

- If the table has a result for `x`, the call returns it and does not call
  `f`.
- Otherwise the call computes `f(x)`. When `f` has returned, the call
  stores the result for `x` in the table and returns it. If the table
  holds `size` results at that moment, one of them is removed first: the
  one that was used longest ago.

A result is *used* when it is stored, and every time it is returned from
the table. With `size` 2, the calls `g(3)`, `g(4)`, `g(3)`, `g(5)` leave
the results for 3 and 5 in the table: when the result for 5 is stored, the
result for 4 is the one that was used longest ago.

The arguments are numbers, strings, or tuples of these. `f` may return any
value, also `None` or 0. And `f` may call `g`, as a recursive function does
whose name was bound to its version with a table.

## Restrictions

- Do not import anything.
"""


def memo_limited(f, size):
    """Return a function that works as the function f of one argument and
    keeps the size results that were used most recently in a table.

    >>> seen = []
    >>> def square(x):
    ...     seen.append(x)
    ...     return x * x
    >>> fast = memo_limited(square, 2)
    >>> [fast(3), fast(4), fast(3), fast(5), fast(4), fast(5)]
    [9, 16, 9, 25, 16, 25]
    >>> seen
    [3, 4, 5, 4]
    """
    "*** YOUR CODE HERE ***"

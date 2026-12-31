# Week 7 Practice - Problem 16 - Challenging (about 40 minutes)
# Check the examples:  python3 -m doctest p16_eight_queens.py

"""
# Eight Queens

A queen on a chessboard attacks every square in her row, in her column, and
on her two diagonals. The eight queens puzzle asks for all the ways to put
eight queens on a board of 8 rows and 8 columns so that no queen attacks
another one. The same can be asked for `n` queens on a board of `n` rows and
`n` columns.

No two queens may stand in the same column, so a placement of queens in the
first `k` columns is written as a list of `k` row numbers: item `c` of the
list is the row of the queen in column `c`. Rows and columns are numbered
from 0. For `n` = 4 the list `[1, 3, 0, 2]` is a solution:

```text
. . Q .
Q . . .
. . . Q
. Q . .
```

Write two functions.

- `is_safe(rows, row)` takes a placement `rows` of queens in the first `k`
  columns and a row number. It returns `True` if a queen in the next column,
  column `k`, at the row `row` is attacked by none of the queens of `rows`,
  and `False` otherwise.
- `queens(n)` returns the list of all solutions for `n` queens, in any
  order. Each solution is a list of `n` row numbers. `n` is 1 or more.

Build the solutions column by column, as the nested mappings of the lecture
do. Start with the only placement for no columns, the empty list. Then, for
each column, extend every placement by every row that is safe. The hidden
tests use boards with up to 6 rows, and the board with 8 rows. Trying all
the 16777216 lists of 8 row numbers is too slow.
"""


# Define your helper functions here.


def is_safe(rows, row):
    """Return True if a queen at row in the next column is attacked by no queen of rows.

    >>> is_safe([], 2)
    True
    >>> is_safe([1, 3], 0)
    True
    >>> is_safe([1, 3], 3)
    False
    >>> is_safe([1, 3], 2)
    False
    """
    "*** YOUR CODE HERE ***"


def queens(n):
    """Return the list of all placements of n queens on a board of n rows and n
    columns in which no queen attacks another one.

    >>> sorted(queens(4))
    [[1, 3, 0, 2], [2, 0, 3, 1]]
    >>> queens(1)
    [[0]]
    >>> queens(3)
    []
    >>> len(queens(6))
    4
    """
    "*** YOUR CODE HERE ***"

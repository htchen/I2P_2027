# Week 8 Practice - Problem 1 - Fundamental (about 7 minutes)
# Check the examples:  python3 -m doctest p01_pascals_triangle.py

"""
# Pascal's Triangle

Pascal's triangle begins like this:

```text
row 0:          1
row 1:        1   1
row 2:      1   2   1
row 3:    1   3   3   1
row 4:  1   4   6   4   1
```

The numbers at the two ends of a row are 1. Every other number is the sum
of the two numbers above it: the 6 in row 4 is 3 + 3.

Write two functions. Rows and columns are counted from 0, and a column is
a position in its row, counted from the left.

- `pascal(row, column)` returns the number in the given row and column.
  `row` and `column` are integers with 0 <= `column` <= `row`. Compute the
  number with a tree-recursive process, from the rule above.
- `pascal_row(row)` returns the list of the numbers of the given row.

The hidden tests use rows up to 16.

## Restrictions

- Your solution must be recursive.
- Do not import anything.
"""


def pascal(row, column):
    """Return the number in the given row and column of Pascal's triangle.

    >>> pascal(4, 2)
    6
    >>> pascal(3, 1)
    3
    >>> pascal(5, 0)
    1
    """
    "*** YOUR CODE HERE ***"


def pascal_row(row):
    """Return the list of the numbers of the given row of Pascal's triangle.

    >>> pascal_row(4)
    [1, 4, 6, 4, 1]
    >>> pascal_row(0)
    [1]
    """
    "*** YOUR CODE HERE ***"

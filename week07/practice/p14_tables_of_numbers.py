# Week 7 Practice - Problem 14 - Intermediate (about 25 minutes)
# Check the examples:  python3 -m doctest p14_tables_of_numbers.py

"""
# Tables of Numbers

A table of numbers with `m` rows and `n` columns is stored as a list of `m`
rows. Each row is a list of `n` numbers. The table

```text
1 2 3
4 5 6
```

is the list `[[1, 2, 3], [4, 5, 6]]`. Mathematics calls such a table a
matrix, and a single list of numbers a vector. Write four functions.

- `dot_product(v, w)` takes two lists of numbers of the same length and
  returns the sum of the products `v[k] * w[k]`.
- `transpose(m)` returns the table whose rows are the columns of the table
  `m`: the item in row `i` and column `j` of the result is the item in row
  `j` and column `i` of `m`.
- `matrix_times_vector(m, v)` returns the list whose item `i` is the dot
  product of row `i` of `m` and the list `v`. `v` has as many items as `m`
  has columns.
- `matrix_times_matrix(a, b)` returns the table whose item in row `i` and
  column `j` is the dot product of row `i` of `a` and column `j` of `b`. `a`
  has as many columns as `b` has rows.

Every table has at least one row and at least one column. The functions
return new lists, in which every row is a list, and they change none of
their arguments.
"""


# Define your helper functions here.


def dot_product(v, w):
    """Return the sum of the products v[k] * w[k] of two lists of the same length.

    >>> dot_product([1, 2, 3], [4, 5, 6])
    32
    >>> dot_product([2], [5])
    10
    """
    "*** YOUR CODE HERE ***"


def transpose(m):
    """Return the table whose rows are the columns of the table m.

    >>> transpose([[1, 2, 3], [4, 5, 6]])
    [[1, 4], [2, 5], [3, 6]]
    >>> transpose([[7, 8]])
    [[7], [8]]
    """
    "*** YOUR CODE HERE ***"


def matrix_times_vector(m, v):
    """Return the list of the dot products of the rows of the table m with v.

    >>> matrix_times_vector([[1, 2, 3], [4, 5, 6]], [1, 0, 2])
    [7, 16]
    """
    "*** YOUR CODE HERE ***"


def matrix_times_matrix(a, b):
    """Return the table of the dot products of the rows of a with the columns of b.

    >>> matrix_times_matrix([[1, 2], [3, 4]], [[5, 6], [7, 8]])
    [[19, 22], [43, 50]]
    >>> matrix_times_matrix([[1, 2, 3]], [[1], [0], [2]])
    [[7]]
    """
    "*** YOUR CODE HERE ***"

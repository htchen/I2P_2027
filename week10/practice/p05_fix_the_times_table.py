# Week 10 Practice - Problem 5 - Fundamental (about 8 minutes)
# Check the examples:  python3 -m doctest p05_fix_the_times_table.py

"""
# Fix the Times Table

`times_table(n)` should return the multiplication table of the numbers 1 to
`n` as a list of `n` rows. Each row is a list of `n` numbers: the item at
position `j` of the row at position `i` is `(i + 1) * (j + 1)`.

For every `n` above 1 the function below returns a table whose rows all
show the same numbers. Find the mistake and repair it.
"""


def times_table(n):
    """Return the multiplication table of the numbers 1 to n as a list of rows.

    >>> times_table(3)
    [[1, 2, 3], [2, 4, 6], [3, 6, 9]]
    >>> times_table(1)
    [[1]]
    """
    table = [[0] * n] * n
    for i in range(n):
        for j in range(n):
            table[i][j] = (i + 1) * (j + 1)
    return table

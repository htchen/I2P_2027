# Week 10 Practice - Problem 18 - Standard (about 15 minutes)
# Check the examples:  python3 -m doctest p18_read_and_review_the_rows_in_order.py

"""
# Read and Review: The Rows in Order

A *table* is a list of rows, and a row is a list of integers. The function
`sorted_rows` below returns a table with the rows of a table, each row in
increasing order. It is right, and it is careful: the list that it
returns and every row in it are new lists, and it does not change its
argument.

Six people have each changed `sorted_rows`, and the results are
`sorted_rows_a` to `sorted_rows_f`. Each of them says: "my version returns
the same results." In this problem a version *returns the same results*
if all of this is true for every table:

- the value that it returns is equal to the value that `sorted_rows`
  returns;
- after the call, the table is as it was before the call;
- the list that it returns is a new list, and so is every row in it:
  none of them is the table itself or a row of the table.

Read the six versions and review them. Below the functions, replace each
`"?"`:

- by the string `"same"`, if the version returns the same results for
  every table;
- by a table for which it does not: for this table, one of the three
  sentences above is false.

`change_a` belongs to `sorted_rows_a`, `change_b` to `sorted_rows_b`, and
so on. Do not change the functions.

Decide by reading first. Ask of each version which lists it makes, which
lists it changes, and to which lists it only gives another name. Then you
may call the functions at the prompt, to test what you think: `==` tells
whether two lists are equal, and `is` whether they are the same list.

A table of yours has at most 3 rows, and a row has at most 3 integers. A
table that shows the difference but is larger than it needs to be earns a
part of the points. The size of a table is the number of its rows plus
the number of its integers: the size of `[[2, 1], []]` is 4.
"""


def sorted_rows(table):
    """Return a new table with new rows: the rows of table, each in increasing order.

    >>> sorted_rows([[3, 1, 2], [5, 4]])
    [[1, 2, 3], [4, 5]]
    >>> sorted_rows([[2, 2, 1], [], [7]])
    [[1, 2, 2], [], [7]]
    """
    result = []
    for row in table:
        result.append(sorted(row))
    return result


def sorted_rows_a(table):
    """A changed version of sorted_rows: the method sort, and then a copy of the row."""
    result = []
    for row in table:
        row.sort()
        result.append(row[:])
    return result


def sorted_rows_b(table):
    """A changed version of sorted_rows: a copy of the table, and then row by row."""
    result = table[:]
    for k in range(len(result)):
        result[k] = sorted(result[k])
    return result


def sorted_rows_c(table):
    """A changed version of sorted_rows: the integers of a row pass through a set."""
    result = []
    for row in table:
        result.append(sorted(set(row)))
    return result


def sorted_rows_d(table):
    """A changed version of sorted_rows: an empty table needs no work."""
    if table == []:
        return table
    return [sorted(row) for row in table]


def sorted_rows_e(table):
    """A changed version of sorted_rows: a copy of the row, and then the method sort."""
    result = []
    for row in table:
        new = row[:]
        new.sort()
        result.append(new)
    return result


def sorted_rows_f(table):
    """A changed version of sorted_rows: a short row is in order already."""
    result = []
    for row in table:
        if len(row) < 2:
            result.append(row)
        else:
            result.append(sorted(row))
    return result


change_a = "?"
change_b = "?"
change_c = "?"
change_d = "?"
change_e = "?"
change_f = "?"

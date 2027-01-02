# Week 7 Practice - Problem 19 - Intermediate (about 25 minutes)
# Check the examples:  python3 -m doctest p19_read_and_extend_the_groups_of_a_table.py

"""
# Read and Extend: The Groups of a Table

The program below works on tables. A table has a tuple of column names and
a list of rows, and every row is a tuple with one value for each column.
The program asks questions about one column, makes tables from tables, and
displays a table.

Read the program. Then add one function to it,
`group_sums(table, key, value)`, which belongs to the functions that make
tables from tables. The rows of `table` that have the same value in the
column `key` are one *group*. The function returns a table with two
columns, which have the names `key` and `value`. The new table has one row
for each group, in the order in which the groups first stand in `table`.
The row holds the value that the group has in the column `key`, and then
the sum of its values in the column `value`.

For a table of players with the columns `"name"`, `"team"`, and `"points"`,
`group_sums(table, "team", "points")` is the table of the teams and the
points of each team.

- `key` and `value` are the names of two different columns of `table`, and
  the values of the column `value` are numbers. A table may have no rows,
  and the tables of the hidden tests have at most 300 rows.
- Write `group_sums` with the given functions, and do not change them. The
  hidden tests use them on the tables that `group_sums` returns. Some of
  these tests replace `make_table`, `names`, and `rows` by another
  representation of a table.

## Restrictions

- Respect the abstraction barrier: only `make_table`, `names`, and `rows` may
  use `pair`, `first`, or `rest`.
"""


from sicp import pair, first, rest


# A table: a tuple of column names and a list of rows.

def make_table(column_names, row_list):
    """Return the table with these column names and these rows. (Given.)"""
    return pair(column_names, row_list)


def names(table):
    """Return the tuple of the column names of the table. (Given.)"""
    return first(table)


def rows(table):
    """Return the list of the rows of the table. (Given.)"""
    return rest(table)


# Questions about one column.

def position(table, name):
    """Return the position of the column with this name. (Given.)"""
    for k in range(len(names(table))):
        if names(table)[k] == name:
            return k


def column(table, name):
    """Return a list of the values of one column, one for each row. (Given.)"""
    k = position(table, name)
    return [row[k] for row in rows(table)]


def different(values):
    """Return a list of the different values, each where it first stands. (Given.)"""
    result = []
    for value in values:
        if value not in result:
            result = result + [value]
    return result


def is_key(table, name):
    """Return whether no two rows have the same value in this column. (Given.)"""
    return len(different(column(table, name))) == len(rows(table))


def top(table, name):
    """Return the row with the largest value in this column. (Given.)"""
    return rows(sorted_by(table, name))[-1]


# Tables from tables.

def where(table, name, test):
    """Return the table of the rows whose value in the column passes test. (Given.)"""
    k = position(table, name)
    return make_table(names(table), [row for row in rows(table) if test(row[k])])


def sorted_by(table, name):
    """Return the table with its rows in increasing order of one column. (Given.)"""
    k = position(table, name)
    result = []
    for row in rows(table):
        before = [r for r in result if r[k] <= row[k]]
        after = [r for r in result if r[k] > row[k]]
        result = before + [row] + after
    return make_table(names(table), result)


def stacked(upper, lower):
    """Return the table with the rows of upper, and then the rows of lower. (Given.)"""
    return make_table(names(upper), rows(upper) + rows(lower))


def chosen(row, places):
    """Return a tuple of the values of the row at these places. (Given.)"""
    result = ()
    for k in places:
        result = result + row[k:k + 1]
    return result


def select(table, wanted):
    """Return the table with the wanted columns only, in the wanted order. (Given.)"""
    places = [position(table, name) for name in wanted]
    return make_table(wanted, [chosen(row, places) for row in rows(table)])


def join(left, right, name):
    """Return the table of each row of left with each row of right that has the
    same value in the column name. The new table has that column once. (Given.)"""
    i, j = position(left, name), position(right, name)
    others = [k for k in range(len(names(right))) if k != j]
    new_rows = [a + chosen(b, others) for a in rows(left) for b in rows(right)
                if a[i] == b[j]]
    return make_table(names(left) + chosen(names(right), others), new_rows)


def group_sums(table, key, value):
    """Return the table of the groups that the column key makes, each with the sum
    of its values in the column value.

    >>> t = make_table(("name", "team", "points"),
    ...                [("Ada", "red", 5), ("Ben", "blue", 3), ("Cal", "red", 4)])
    >>> names(group_sums(t, "team", "points"))
    ('team', 'points')
    >>> rows(group_sums(t, "team", "points"))
    [('red', 9), ('blue', 3)]
    >>> print_table(sorted_by(group_sums(t, "team", "points"), "points"))
    team  points
    ----  ------
    blue       3
     red       9
    """
    "*** YOUR CODE HERE ***"


# The display of a table.

def width(table, name):
    """Return the number of characters that the column needs. (Given.)"""
    return max([len(name)] + [len(str(value)) for value in column(table, name)])


def line(values, widths):
    """Return a line of text: each value at the right end of its width. (Given.)"""
    cells = [" " * (w - len(str(v))) + str(v) for v, w in zip(values, widths)]
    return "  ".join(cells)


def print_table(table):
    """Display the names of the columns, a rule, and one line for each row. (Given.)"""
    widths = [width(table, name) for name in names(table)]
    print(line(names(table), widths))
    print(line(["-" * w for w in widths], widths))
    for row in rows(table):
        print(line(row, widths))

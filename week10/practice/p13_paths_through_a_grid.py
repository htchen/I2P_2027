# Week 10 Practice - Problem 13 - Intermediate (about 20 minutes)
# Check the examples:  python3 -m doctest p13_paths_through_a_grid.py

"""
# Paths through a Grid

A robot stands in the top left cell of a grid and wants to reach the bottom
right cell. With every step it moves one cell to the right or one cell
down. Some cells are walls, and the robot cannot enter them.

The grid is a list of strings of the same length, one string for each row
from top to bottom: `"."` is a free cell and `"#"` is a wall. Write
`count_grid_paths(grid)`, which returns the number of different paths of
the robot. If the first cell or the last cell is a wall, there is no path.

```python
grid = ["..#",
        "...",
        "#.."]
```

For this grid the result is 4.

`count_paths` of Week 8 counted the paths over a board without walls by
tree recursion, and it needed a call for every path. The grids of the
hidden tests have up to 18 rows and 18 columns, and a grid of that size
without walls has 2,333,606,220 paths: a function that walks along every
path does not finish in time. The number of paths from a cell to the last
cell is needed again and again. Keep these numbers in a table, as
`fib_memo` of the lecture does.

## Restrictions

- Do not import anything.
"""


def count_grid_paths(grid):
    """Return the number of paths from the top left cell to the bottom
    right cell of the grid that go only right and down and avoid the walls.

    >>> count_grid_paths(["..#", "...", "#.."])
    4
    >>> count_grid_paths(["...", "...", "..."])
    6
    >>> count_grid_paths([".#", "#."])
    0
    >>> count_grid_paths(["." * 18] * 18)
    2333606220
    """
    "*** YOUR CODE HERE ***"

# Week 16 Practice - Problem 8 - Standard (about 15 minutes)
# Check the examples:  python3 -m doctest p08_a_spiral_without_end.py

"""
# A Spiral Without End

The turtle of the lecture walks a spiral that never ends. It starts on
the square (0, 0) and looks to the right. It walks 1 square and turns
right, walks 1 square and turns right, then 2 squares and a turn, 2
squares and a turn, then 3 and 3, 4 and 4, and so on:

```text
  (-1,-1)  ( 0,-1)  ( 1,-1)  ( 2,-1)          7 --- 8 --- 9 --- 10
  (-1, 0)  ( 0, 0)  ( 1, 0)  ( 2, 0)          |                  |
  (-1, 1)  ( 0, 1)  ( 1, 1)  ( 2, 1)          6     1 --- 2     11
                                              |           |      |
                                              5 --- 4 --- 3     12
```

As in the lecture, `x` grows to the right and `y` grows downwards, and a
turn to the right takes the direction `(dx, dy)` to `(-dy, dx)`.

Write the generator function `spiral()`. It yields every square that the
turtle stands on, as a tuple `(x, y)`, in the order of the walk. The
first one is `(0, 0)`. The walk has no end, so the generator has none.

The turtle of the lecture keeps a set of all its marks. Do not do that
here: a generator that has no end must not keep what it has yielded. A
few numbers are all the state that the walk needs.

The file gives you `take`, to look at the beginning of the walk.

## Restrictions

- Do not import anything.
- Do not use the class statement.
"""


def take(n, iterable):
    """Return a list of the first n items of the iterable. (Given.)"""
    return [item for _, item in zip(range(n), iterable)]


def spiral():
    """Yield the squares of an endless spiral around (0, 0), as tuples (x, y).

    >>> take(4, spiral())
    [(0, 0), (1, 0), (1, 1), (0, 1)]
    >>> take(12, spiral())[4:]
    [(-1, 1), (-1, 0), (-1, -1), (0, -1), (1, -1), (2, -1), (2, 0), (2, 1)]
    >>> walk = spiral()
    >>> next(walk), next(walk)
    ((0, 0), (1, 0))
    """
    "*** YOUR CODE HERE ***"

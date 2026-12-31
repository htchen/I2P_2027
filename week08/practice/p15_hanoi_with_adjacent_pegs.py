# Week 8 Practice - Problem 15 - Challenging (about 25 minutes)
# Check the examples:  python3 -m doctest p15_hanoi_with_adjacent_pegs.py

"""
# Hanoi with Adjacent Pegs

The three pegs of the Towers of Hanoi stand in a row: peg 1 on the left,
peg 2 in the middle, and peg 3 on the right. This puzzle has one more
rule: a disk moves only to a peg next to its own. So the only moves are
`(1, 2)`, `(2, 1)`, `(2, 3)`, and `(3, 2)`, and no disk goes from peg 1 to
peg 3 in one move. The old rules stay: only the top disk of a peg moves,
and a disk never lies on a smaller disk.

Write `adjacent_hanoi(n, start, end)`, which returns the shortest list of
moves that takes a tower of `n` disks from the peg `start` to the peg
`end`. `n` is a non-negative integer, `start` and `end` are two different
pegs, and a move is a tuple `(from, to)`, as in the lecture.

There is exactly one shortest list of moves. Between the two outer pegs it
has 3 ** `n` - 1 moves, and between the middle peg and an outer peg it has
half as many.

Plan before you write. Think about the largest disk: which moves does it
make, and where must all the other disks be at each of these moves? A
tower that goes from one end of the row to the other end needs three
recursive calls, and a tower that goes to the next peg needs two.

The hidden tests use towers of at most 7 disks.

## Restrictions

- Your solution must be recursive.
"""


def adjacent_hanoi(n, start, end):
    """Return the shortest list of moves between adjacent pegs that takes n disks
    from the peg start to the peg end.

    >>> adjacent_hanoi(1, 1, 3)
    [(1, 2), (2, 3)]
    >>> adjacent_hanoi(1, 2, 1)
    [(2, 1)]
    >>> adjacent_hanoi(2, 1, 2)
    [(1, 2), (2, 3), (1, 2), (3, 2)]
    >>> len(adjacent_hanoi(3, 1, 3))
    26
    """
    "*** YOUR CODE HERE ***"

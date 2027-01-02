# Week 6 Practice - Problem 18 - Intermediate (about 20 minutes)
# Check the examples:  python3 -m doctest p18_read_and_rewrite_the_segment_puzzle.py

"""
# Read and Rewrite: The Segment Puzzle

The file below defines points, line segments, and a function `puzzle` that
takes a segment and returns a segment. The points are the points of the
lecture. A segment is stored in another way than in the lecture: read
`make_segment`, `start_segment`, and `end_segment` to see how.

`puzzle` is correct, but it reaches below the abstraction barrier: it takes
a segment apart with `first` and `rest`, and it builds its result with
`pair`. Neither its name nor its docstring says what it computes.

Read it first. Work out by hand what `puzzle` returns for the segment from
(2, 1) to (5, 3), and say in one sentence what the function does with a
segment.

Then write `puzzle_above(s)`. For every segment `s` whose points have
integer coordinates, it returns a segment with the same start and the same
end as `puzzle(s)`. But it stays above the barrier: it uses `make_point`,
`x_point`, `y_point`, `make_segment`, `start_segment`, and `end_segment`,
and it uses neither `pair`, `first`, `rest`, nor `puzzle`. A helper
function of your own must stay above the barrier too.

`puzzle` works on the parts of a pair. Above the barrier you have only the
start and the end of a segment, so a copy with other names is not enough:
decide what the start and the end of the result are before you write.

Some of the hidden tests replace the six functions by functions that store
points and segments in another way, and then call `puzzle_above`.

## Restrictions

- Respect the abstraction barrier: only `make_point`, `x_point`, `y_point`,
  `make_segment`, `start_segment`, `end_segment`, and `puzzle` may use `pair`,
  `first`, or `rest`.
- Do not use `puzzle`.
"""


from sicp import pair, first, rest


def make_point(x, y):
    """Return the point with the coordinates x and y. (Given.)"""
    return pair(x, y)


def x_point(p):
    """Return the x coordinate of the point p. (Given.)"""
    return first(p)


def y_point(p):
    """Return the y coordinate of the point p. (Given.)"""
    return rest(p)


def make_segment(start, end):
    """Return the line segment from the point start to the point end. (Given.)"""
    return pair(start, pair(x_point(end) - x_point(start),
                            y_point(end) - y_point(start)))


def start_segment(s):
    """Return the point at which the segment s starts. (Given.)"""
    return first(s)


def end_segment(s):
    """Return the point at which the segment s ends. (Given.)"""
    return make_point(x_point(first(s)) + first(rest(s)),
                      y_point(first(s)) + rest(rest(s)))


def print_segment(s):
    """Print the start and the end of the segment s. (Given.)

    >>> print_segment(make_segment(make_point(1, 2), make_point(4, 6)))
    (1, 2) to (4, 6)
    """
    a, b = start_segment(s), end_segment(s)
    print("(", x_point(a), ", ", y_point(a), ") to (",
          x_point(b), ", ", y_point(b), ")", sep="")


def puzzle(s):
    """Return a segment that is computed from the segment s. (Given.)

    >>> print_segment(puzzle(make_segment(make_point(1, 2), make_point(4, 6))))
    (1, 2) to (-3, 5)
    >>> print_segment(puzzle(make_segment(make_point(0, 0), make_point(2, 0))))
    (0, 0) to (0, 2)
    """
    return pair(first(s), pair(-rest(rest(s)), first(rest(s))))


def puzzle_above(s):
    """Return the segment puzzle(s), computed above the abstraction barrier.

    >>> print_segment(puzzle_above(make_segment(make_point(1, 2), make_point(4, 6))))
    (1, 2) to (-3, 5)
    >>> print_segment(puzzle_above(make_segment(make_point(0, 0), make_point(2, 0))))
    (0, 0) to (0, 2)
    >>> print_segment(puzzle_above(make_segment(make_point(2, 1), make_point(5, 3))))
    (2, 1) to (0, 4)
    """
    "*** YOUR CODE HERE ***"

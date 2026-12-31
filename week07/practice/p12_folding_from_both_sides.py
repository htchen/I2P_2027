# Week 7 Practice - Problem 12 - Intermediate (about 20 minutes)
# Check the examples:  python3 -m doctest p12_folding_from_both_sides.py

"""
# Folding from Both Sides

The function `reduce_list` of the lecture combines the items of a list from
left to right. The items can also be combined from right to left, as the
procedure `accumulate` of SICP does. Write both, for a function `combine` of
two arguments, a list `s` with the items x0, x1, ..., xn, and a value
`start`:

- `fold_left(combine, s, start)` returns
  `combine(...combine(combine(start, x0), x1)..., xn)`.
- `fold_right(combine, s, start)` returns
  `combine(x0, combine(x1, ...combine(xn, start)...))`.

For the empty list both return `start`. With the function `sub` of the
module `operator`, which subtracts, `fold_left(sub, [1, 2, 3], 0)` is
((0 - 1) - 2) - 3 = -6, and `fold_right(sub, [1, 2, 3], 0)` is
1 - (2 - (3 - 0)) = 2.

Then write three functions whose bodies are a single `return` statement with
a call of a fold. Do not use a loop, a comprehension, or a slice in them:
let the fold do the work.

- `reverse_left(s)` returns the list `s` in the opposite order, with
  `fold_left`.
- `reverse_right(s)` returns the same list, with `fold_right`.
- `map_fold(f, s)` returns the list of `f(x)` for every item `x` of `s`, in
  order, with either fold.

The lists of the hidden tests have at most 300 items.
"""


from operator import sub


def fold_left(combine, s, start):
    """Combine start with the items of the list s, from left to right.

    >>> fold_left(sub, [1, 2, 3], 0)
    -6
    >>> fold_left(sub, [], 10)
    10
    """
    "*** YOUR CODE HERE ***"


def fold_right(combine, s, start):
    """Combine the items of the list s with start, from right to left.

    >>> fold_right(sub, [1, 2, 3], 0)
    2
    >>> fold_right(sub, [], 10)
    10
    """
    "*** YOUR CODE HERE ***"


def reverse_left(s):
    """Return the list s in the opposite order, with fold_left.

    >>> reverse_left([1, 2, 3])
    [3, 2, 1]
    """
    "*** YOUR CODE HERE ***"


def reverse_right(s):
    """Return the list s in the opposite order, with fold_right.

    >>> reverse_right([1, 2, 3])
    [3, 2, 1]
    """
    "*** YOUR CODE HERE ***"


def map_fold(f, s):
    """Return the list of f(x) for every item x of the list s, with a fold.

    >>> map_fold(abs, [-1, 2, -3])
    [1, 2, 3]
    >>> map_fold(abs, [])
    []
    """
    "*** YOUR CODE HERE ***"

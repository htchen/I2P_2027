# Week 4 Practice - Problem 19 - Intermediate (about 20 minutes)
# Check the examples:  python3 -m doctest p19_read_and_rewrite_the_puzzle.py

"""
# Read and Rewrite: The Puzzle

The file below defines a function `puzzle`. It is correct, but neither its
name nor its docstring says what it computes.

Read it first. Trace `puzzle(1234)` by hand, and say in one sentence what
the function does with the digits of `n`.

Then write `puzzle_iter(n)`. It returns the same value as `puzzle(n)` for
every non-negative integer `n`, but it describes an iterative process: use
one helper function that has the state as its parameters and calls itself,
as `fact_iter` does in the lecture. Every recursive call must be a tail
call.

In `puzzle` the subtractions are done on the way back. An iterative process
has no way back, so a running total is not enough: decide what else the
state must hold before you write.

`n` has at most 60 digits.

## Restrictions

- Your solution must be tail-recursive: a function calls itself, and it
  returns the value of every such call at once, with nothing left to do.
- Do not use loops or comprehensions.
- Do not use `str`.
- Do not use `puzzle`.
"""


def puzzle(n):
    """Return a number that is computed from the digits of n.

    >>> puzzle(7)
    7
    >>> puzzle(52)
    -3
    """
    if n < 10:
        return n
    return n % 10 - puzzle(n // 10)


# Define your helper function here.


def puzzle_iter(n):
    """Return the value of puzzle(n), computed by an iterative process.

    >>> puzzle_iter(7)
    7
    >>> puzzle_iter(52)
    -3
    >>> puzzle_iter(1234)
    2
    """
    "*** YOUR CODE HERE ***"

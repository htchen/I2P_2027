# Week 4 Practice - Problem 15 - Challenging (about 30 minutes)
# Check the examples:  python3 -m doctest p15_fast_fibonacci.py

"""
# Fast Fibonacci

The loop for the Fibonacci numbers keeps two state variables `a` and `b` and
repeats one transformation of the state:

- the new `a` is `a` + `b`;
- the new `b` is the old `a`.

Call this transformation T. Starting from `a` = 1 and `b` = 0, applying T
`n` times leaves the Fibonacci number F(`n`) in `b`.

T is one member of a family of transformations. For two numbers `p` and
`q`, the transformation T(`p`, `q`) changes the state in this way:

- the new `a` is `b` * `q` + `a` * `q` + `a` * `p`;
- the new `b` is `b` * `p` + `a` * `q`.

T is T(0, 1). Applying T(`p`, `q`) twice has the same effect as applying
once another member of the family, T(`p2`, `q2`). Work out on paper how `p2`
and `q2` are computed from `p` and `q`. With this, a transformation can be
squared, as a number is squared in `fast_expt`.

Write a function `fib(n)` that returns F(`n`) with a number of steps that
grows as the logarithm of `n`. A helper function with the parameters `a`,
`b`, `p`, `q`, and `count` can follow these rules:

- if `count` is 0, the answer is `b`;
- if `count` is even, replace `p` and `q` by `p2` and `q2` and halve
  `count`, without changing `a` and `b`;
- if `count` is odd, apply T(`p`, `q`) to `a` and `b` once and subtract 1
  from `count`.

`n` is a non-negative integer of at most 20000. A function that needs `n`
steps is stopped by the recursion limit.

## Restrictions

- Your solution must be recursive.
- Do not use loops or comprehensions.
- Do not import anything.
"""


# Define your helper function here.


def fib(n):
    """Return the Fibonacci number F(n).

    >>> fib(10)
    55
    >>> fib(6)
    8
    >>> fib(0)
    0
    """
    "*** YOUR CODE HERE ***"

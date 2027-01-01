# Week 4 Practice - Problem 17 - Fundamental (about 8 minutes)
# Check the examples:  python3 -m doctest p17_read_and_predict_halving.py

"""
# Read and Predict: Halving

This problem asks you to read a program, not to write one. The file below
defines two functions, `halvings` and `halvings_iter`. Both are correct. Do
not change them, and do not run them before you have your answers.

Trace the call `halvings(20)` by hand: write down every call that is made
and the value that it returns, as sections 2 and 8 of the lecture do for
`factorial` and `fact_iter`. Then trace the call `halvings_iter(20, 0)` in
the same way.

Below the two functions, replace each `"?"` by an integer.

For `halvings(20)`:

- `value` is the value of the call.
- `calls` is the number of calls of `halvings` that are made, with the first
  call, `halvings(20)`, included.
- `waiting` is the number of those calls that are waiting for a value at the
  moment when the base case is reached.
- `first_back` is the value that is returned first of all, by the call that
  finishes before every other call.
- `inner` is the value that the call `halvings(5)` returns. It is one of the
  calls on the way.

For `halvings_iter(20, 0)`:

- `iter_value` is the value of the call.
- `iter_calls` is the number of calls of `halvings_iter` that are made, with
  the first one included.
- `iter_last_count` is the value of `count` in the last call that is made.
- `iter_first_back` is the value that is returned first of all.
- `iter_inner` is the value that the call `halvings_iter(5, 2)` returns. It
  is one of the calls on the way.

The hidden tests say which of your answers are right. They do not say what
the right answers are: trace once more. When all ten are right, compare
`inner` with `iter_inner`. Their difference is the difference between a
recursive process and an iterative process.
"""


def halvings(n):
    """Return how many times the positive integer n is halved until 1 is left.

    Halving drops the remainder: 5 halved is 2.

    >>> halvings(8)
    3
    >>> halvings(1)
    0
    """
    if n == 1:
        return 0
    return 1 + halvings(n // 2)


def halvings_iter(n, count):
    """Return count plus the number of times that n is halved until 1 is left.

    >>> halvings_iter(8, 0)
    3
    >>> halvings_iter(1, 7)
    7
    """
    if n == 1:
        return count
    return halvings_iter(n // 2, count + 1)


value = "?"
calls = "?"
waiting = "?"
first_back = "?"
inner = "?"

iter_value = "?"
iter_calls = "?"
iter_last_count = "?"
iter_first_back = "?"
iter_inner = "?"

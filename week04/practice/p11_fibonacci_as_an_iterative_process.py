# Week 4 Practice - Problem 11 - Intermediate (about 20 minutes)
# Check the examples:  python3 -m doctest p11_fibonacci_as_an_iterative_process.py

"""
# Fibonacci as an Iterative Process

The Fibonacci numbers start with F(0) = 0 and F(1) = 1. Every later number
is the sum of the two before it: 0, 1, 1, 2, 3, 5, 8, 13, ...

Last week a loop computed F(`n`) with two state variables that hold two
neighbouring Fibonacci numbers. Write the same iterative process without a
loop: a function `fib(n)` that returns F(`n`).

Use a helper function that has the state variables as parameters, as
`fact_iter` has in the lecture. Every recursive call must be a tail call.

`n` is an integer from 0 to 300.

## Restrictions

- Your solution must be tail-recursive: a function calls itself, and it
  returns the value of every such call at once, with nothing left to do.
- Do not use loops or comprehensions.
"""


# Define your helper function here.


def fib(n):
    """Return the Fibonacci number F(n).

    >>> fib(6)
    8
    >>> fib(10)
    55
    >>> fib(0)
    0
    """
    "*** YOUR CODE HERE ***"

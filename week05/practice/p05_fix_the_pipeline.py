# Week 5 Practice - Problem 5 - Fundamental (about 6 minutes)
# Check the examples:  python3 -m doctest p05_fix_the_pipeline.py

"""
# Fix the Pipeline

`pipeline(f, g, h)` should return the function that applies `f` first, then
`g` to the result of `f`, and then `h` to the result of `g`. The three
functions are applied from left to right, in the order of the parameters.
Each of them takes one number and returns a number.

The function below was written for this, but its docstring examples fail.
Find the mistake and repair it.
"""


def pipeline(f, g, h):
    """Return the function that applies f, then g, then h.

    >>> pipeline(lambda x: x + 1, lambda x: x * 2, lambda x: x - 3)(5)
    9
    >>> pipeline(abs, lambda x: x + 1, lambda x: x * x)(-4)
    25
    """
    return lambda x: f(g(h(x)))

# Week 7 Practice - Problem 4 - Fundamental (about 9 minutes)
# Check the examples:  python3 -m doctest p04_one_line_lists.py

"""
# One-Line Lists

Write each of the three functions with one list comprehension. The body of
each function is a single `return` statement.

- `multiples(n, k)` returns the list of the first `k` multiples of the
  integer `n`, starting with `n` itself: `n`, `2n`, `3n`, and so on, up to
  `kn`. `k` is 0 or more, and `n` may be zero or negative.
- `long_words(words, n)` returns the list of the strings of the list `words`
  that have more than `n` characters, in their order.
- `pairs_with_sum(n, total)` returns the list of all tuples `(i, j)` of
  integers with 1 <= `i` < `j` <= `n` and `i` + `j` equal to `total`. The
  tuples are ordered by `i`.

## Restrictions

- The body of each required function must be a single `return` statement.
"""


def multiples(n, k):
    """Return the list n, 2n, 3n, ..., kn.

    >>> multiples(3, 4)
    [3, 6, 9, 12]
    >>> multiples(7, 1)
    [7]
    >>> multiples(7, 0)
    []
    """
    "*** YOUR CODE HERE ***"


def long_words(words, n):
    """Return the list of the strings of words that have more than n characters.

    >>> long_words(["to", "be", "or", "not", "to", "be"], 2)
    ['not']
    >>> long_words(["list", "of", "words"], 1)
    ['list', 'of', 'words']
    """
    "*** YOUR CODE HERE ***"


def pairs_with_sum(n, total):
    """Return the list of the tuples (i, j) with 1 <= i < j <= n and i + j == total.

    >>> pairs_with_sum(5, 6)
    [(1, 5), (2, 4)]
    >>> pairs_with_sum(4, 5)
    [(1, 4), (2, 3)]
    >>> pairs_with_sum(3, 10)
    []
    """
    "*** YOUR CODE HERE ***"

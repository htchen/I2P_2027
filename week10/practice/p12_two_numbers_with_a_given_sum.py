# Week 10 Practice - Problem 12 - Intermediate (about 18 minutes)
# Check the examples:  python3 -m doctest p12_two_numbers_with_a_given_sum.py

"""
# Two Numbers with a Given Sum

Write `pair_with_sum(numbers, total)`. It looks in the list of integers
`numbers` for two items at different positions whose sum is `total`, and
returns the two positions as a tuple `(i, j)` with `i < j`. If there is no
such pair, it returns `None`. The list stays as it is.

If there are several pairs, the result is the pair with the smallest `j`,
and if several pairs have that `j`, the one with the smallest `i`. For
`[4, 7, 3, 6]` and the total 10 the pairs are `(0, 3)` and `(1, 2)`, and
the result is `(1, 2)`.

The obvious way tries every pair of positions: about n²/2 pairs for a list
of n numbers. A dictionary does much better. Walk along the list once, and
keep the numbers that you have passed in a dictionary, each with its
position. For each new number, one lookup says whether its partner was
passed already.

Some hidden tests use lists of 2000 numbers and count how often your
function compares numbers with `==`, `<`, and the other comparison
operators. They allow 40 comparisons for each number of the list. A lookup
in a dictionary or a set costs about one comparison, but `x in s` for a
list `s` may cost one for every item of `s`. A function that tries every
pair is stopped.

## Restrictions

- Do not import anything.
"""


def pair_with_sum(numbers, total):
    """Return the positions (i, j), i < j, of two items of the list numbers
    whose sum is total, or None if there are none. Of several pairs, the
    one with the smallest j is returned, and then the smallest i.

    >>> pair_with_sum([4, 7, 3, 6], 10)
    (1, 2)
    >>> pair_with_sum([5, 1, 5], 10)
    (0, 2)
    >>> print(pair_with_sum([5, 1, 6], 10))
    None
    """
    "*** YOUR CODE HERE ***"

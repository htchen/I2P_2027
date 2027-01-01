# Week 13 Practice - Problem 17 - Challenging (about 35 minutes)
# Check the examples:  python3 -m doctest p17_two_cubes_two_ways.py

"""
# Two Cubes, Two Ways

1729 is the smallest number that is the sum of two positive cubes in two
different ways: it is 1 + 1728, and it is 729 + 1000. This problem finds
all such numbers with a stream of pairs that is sorted by a weight, and
the same function finds the sums of two squares in two ways. Write two
functions.

`pairs_by(weight)` returns the stream of all the tuples `(i, j)` of
integers with `1 <= i <= j`, in the order of their weights
`weight(i, j)`, the smallest weight first. `weight` is a function of two
arguments that returns a number, and it is larger for a larger `i` and
larger for a larger `j`. Of two pairs of the same weight, the pair with
the smaller `i` comes first. Every pair stands somewhere in the stream,
and the function calls `weight` only for pairs that it must compare: it
looks at no row of pairs before a pair of that row can be the next.

`two_ways(weight)` returns the stream, in increasing order, of the weights
that two or more different pairs have. Each of these weights stands once,
also when three pairs have it. In the stream of `pairs_by(weight)`, pairs
of the same weight stand next to each other, and that is where these
weights show. `two_ways` reads that stream only as far as it must for the
weights that are asked for: the hidden tests count the calls of `weight`,
and a table of all the pairs up to some bound makes too many. The numbers
of the title are `two_ways(lambda i, j: i ** 3 + j ** 3)`.

A start for `pairs_by`: the pairs with `i = 1` are one stream, in the
order of `j`. So are the pairs with `i = 2`, and so on. The smallest pair
of all is the first one of the first of these streams. The hidden tests
ask for the first 25 numbers of the title at most.

The file gives you `take`, to look at the beginning of a stream.
"""


from sicp import stream, stream_first, stream_rest, empty_stream


def take(s, n):
    """Return the list of the first n items of the stream s, or of all its
    items if it has fewer than n. (Given.)"""
    items = []
    while n > 0 and s is not empty_stream:
        items.append(stream_first(s))
        n = n - 1
        if n > 0:
            s = stream_rest(s)
    return items


def pairs_by(weight):
    """Return the stream of the tuples (i, j) with 1 <= i <= j, in the order
    of their weights.

    >>> take(pairs_by(lambda i, j: i + j), 9)
    [(1, 1), (1, 2), (1, 3), (2, 2), (1, 4), (2, 3), (1, 5), (2, 4), (3, 3)]
    >>> take(pairs_by(lambda i, j: i ** 3 + j ** 3), 6)
    [(1, 1), (1, 2), (2, 2), (1, 3), (2, 3), (3, 3)]
    """
    "*** YOUR CODE HERE ***"


def two_ways(weight):
    """Return the stream of the weights that two or more pairs have, in
    increasing order.

    >>> take(two_ways(lambda i, j: i ** 3 + j ** 3), 3)
    [1729, 4104, 13832]
    >>> take(two_ways(lambda i, j: i * i + j * j), 6)
    [50, 65, 85, 125, 130, 145]
    """
    "*** YOUR CODE HERE ***"

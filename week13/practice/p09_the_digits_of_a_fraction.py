# Week 13 Practice - Problem 9 - Standard (about 12 minutes)
# Check the examples:  python3 -m doctest p09_the_digits_of_a_fraction.py

"""
# The Digits of a Fraction

Long division gives the digits of a fraction one at a time, for as long as
somebody wants more. Write `digits(num, den, base)`. `num` and `den` are
integers with `0 <= num < den`, and `base` is an integer from 2 on. The
result is the stream of the digits that stand behind the point when the
fraction `num / den` is written in that base. `digits(1, 7, 10)` is the
stream 1, 4, 2, 8, 5, 7, 1, 4, 2, ..., because 1/7 is 0.142857142...

A digit is an integer from 0 to `base - 1`. If the division comes out
even, the stream ends with the last digit that is not zero:
`digits(3, 8, 10)` has the three items 3, 7, 5, because 3/8 is 0.375, and
`digits(0, 5, 10)` is `empty_stream`. Otherwise the stream has no end.

One step of long division goes like this. Multiply what is left of the
numerator by the base. The quotient of that product and `den` is the next
digit, and the remainder is what is left for the next step. Do not compute
with numbers that have a point: they hold about sixteen digits, and the
stream must be right at every position.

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


def digits(num, den, base):
    """Return the stream of the digits behind the point of num / den, written
    in the given base.

    >>> take(digits(1, 7, 10), 9)
    [1, 4, 2, 8, 5, 7, 1, 4, 2]
    >>> take(digits(3, 8, 10), 9)
    [3, 7, 5]
    >>> take(digits(1, 3, 2), 6)
    [0, 1, 0, 1, 0, 1]
    >>> digits(0, 5, 10)
    empty_stream
    """
    "*** YOUR CODE HERE ***"

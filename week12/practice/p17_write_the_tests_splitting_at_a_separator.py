# Week 12 Practice - Problem 17 - Standard (about 12 minutes)
# Check the examples:  python3 -m doctest p17_write_the_tests_splitting_at_a_separator.py

"""
# Write the Tests: Splitting at a Separator

Somebody has written a generator function `split_at(iterable, separator)`.
It should cut the series of items into pieces. Every item that is equal to
`separator` ends a piece and begins the next one, and it belongs to no
piece. The generator yields each piece as a list of its items, in order.
So `split_at([1, 0, 2, 3], 0)` yields `[1]` and then `[2, 3]`.

A series with `k` separators has `k + 1` pieces. A piece is empty if
nothing stands before the first separator, between two separators, or
after the last one, and the generator yields an empty list for it. A
series without a separator is one piece.

You do not see this function, and you do not write it. You write the tests
that decide whether it is right.

One test is one call of the given function `expect`. The call
`expect([1, 0, 2, 3], 0, [[1], [2, 3]])` says: "for the series 1, 0, 2, 3
and the separator 0, the right pieces are `[1]` and `[2, 3]`". You write
the series as a list. The hidden tests hand an iterator over a copy of
your list to the function, and they make a list of what it yields. Write
your tests in the body of `my_tests`, at most 5 of them.

The hidden tests try your tests on several versions of `split_at`. All of
them are wrong: each yields wrong pieces, or stops with an error, for at
least one series. Your tests *catch* a wrong version if one of them asks
for a series for which the version is wrong. You earn points for every
wrong version that your tests catch.

So do not ask which series are typical. Ask where somebody who writes this
generator could make a mistake. Think of the places where a separator can
stand, of how many separators there are, and of the values of the items
and of the separator. Then put your tests there.

- The first argument of `expect` is a list of at most 8 items, and each
  item is an integer or `None`. The second argument is an integer. The
  third argument is a list of the right pieces. A test that expects a
  wrong result catches nothing and costs points: it would reject a
  function that is right.
- Only your first 5 tests count. Of two tests with the same series and
  the same separator, only the first counts.
"""


def expect(items, separator, pieces):
    """Say that split_at(items, separator) should yield pieces. (Given.)

    Here the function only displays the test. The hidden tests replace it
    by a function that collects your tests.

    >>> expect([1, 0, 2, 3], 0, [[1], [2, 3]])
    [1, 0, 2, 3] cut at 0 should give [[1], [2, 3]]
    >>> expect([4, 5, 0, 6], 0, [[4, 5], [6]])
    [4, 5, 0, 6] cut at 0 should give [[4, 5], [6]]
    """
    print(items, "cut at", separator, "should give", pieces)


def my_tests():
    """Test split_at: call expect once for each test, at most 5 times."""
    "*** YOUR CODE HERE ***"

# Week 13 Practice - Problem 18 - Standard (about 15 minutes)
# Check the examples:  python3 -m doctest p18_write_the_tests_the_common_start.py

"""
# Write the Tests: The Common Start

Somebody has written a function `common_start(s, t)`. It takes two streams
of integers and should return the stream of the items with which both of
them begin: the first item of `s` if `t` begins with an equal item, then
the second item of `s` if the second item of `t` is equal to it, and so
on. The result ends before the first position at which the two streams
have different items, or at which one of them has no item. Each of the
streams may be `empty_stream`, and one of them may have no end.

You do not see this function, and you do not write it. You write the tests
that decide whether it is right.

One test is one call of the given function `expect`, and in a test a list
stands for a stream. The call `expect([1, 2, 3], [1, 2, 5], [1, 2])` says:
"for the stream of the items 1, 2, 3 and the stream of the items 1, 2, 5,
the right result is the stream of the items 1 and 2". A stream without end
has the string `"..."` as the last item of its list: `[4, 5, "..."]` is
the stream 4, 5, 6, 7, and so on, which counts on from the last integer of
the list. Write your tests in the body of `my_tests`, at most 7 of them.

The hidden tests make the streams from your lists and try your tests on
several versions of `common_start`. All of them are wrong: for at least
one pair of streams, each of them returns a stream with other items than
the right ones, stops with an error, or never finishes. Your tests *catch*
a wrong version if one of them asks for a pair of streams for which the
version is wrong. You earn points for every wrong version that your tests
catch.

So do not ask which streams are typical. Ask where somebody who writes
this function could make a mistake. Think of the place where the two
streams differ, of the stream that ends first, and of a stream without
items or without end. Then put your tests there.

- The first two arguments of `expect` are lists of at most 6 items. The
  items are integers. The last item of one of the two lists, but not of
  both, may be the string `"..."`, with at least one integer before it.
- The third argument is the list of all the items of the right result,
  which always has an end. A test that expects a wrong result catches
  nothing and costs points: it would reject a function that is right.
- Only your first 7 tests count. Of two tests for the same two streams,
  only the first counts.
"""


def expect(s, t, result):
    """Say that common_start should return the stream of the items of the
    list result, for the two streams that the lists s and t stand for.
    (Given.)

    Here the function only displays the test. The hidden tests replace it
    by a function that collects your tests.

    >>> expect([1, 2, 3], [1, 2, 5], [1, 2])
    [1, 2, 3] and [1, 2, 5] should give [1, 2]
    >>> expect([4, 4, 6, 8], [4, 4, 7, 9], [4, 4])
    [4, 4, 6, 8] and [4, 4, 7, 9] should give [4, 4]
    """
    print(s, "and", t, "should give", result)


def my_tests():
    """Test common_start: call expect once for each test, at most 7 times."""
    "*** YOUR CODE HERE ***"

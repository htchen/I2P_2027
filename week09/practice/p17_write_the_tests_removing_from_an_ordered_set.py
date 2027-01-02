# Week 9 Practice - Problem 17 - Standard (about 15 minutes)
# Check the examples:  python3 -m doctest p17_write_the_tests_removing_from_an_ordered_set.py

"""
# Write the Tests: Removing from an Ordered Set

A set of integers is stored as an *ordered set*, as in the lecture: a list
of its elements in increasing order, in which no element stands twice.

Somebody has written a function `remove_ordered(x, s)`. It takes an
integer `x` and an ordered set `s`, and it should return the ordered set
of the elements of `s` without `x`. If `x` is not an element of `s`, the
result has the elements of `s`. You do not see this function, and you do
not write it. You write the tests that decide whether it is right.

One test is one call of the given function `expect`. The call
`expect(3, [1, 3, 5], [1, 5])` says: "for the integer 3 and the set
`[1, 3, 5]`, the right result is `[1, 5]`". Write your tests in the body
of `my_tests`, at most 7 of them.

The hidden tests try your tests on several versions of `remove_ordered`.
All of them are wrong: each returns a wrong result, or stops with an
error, for at least one integer and one set. Your tests *catch* a wrong
version if one of them asks for arguments at which the version is wrong.
You earn points for every wrong version that your tests catch.

So do not ask which arguments are typical. Ask where somebody who writes
this function could make a mistake, and put your tests there. The set is
in order: think of the places at which `x` can stand in this order, and
of the sets that the function must be able to take.

- The first argument of `expect` is an integer. The second is an ordered
  set of at most 6 integers, which may be empty, and the third is the
  right result for these two arguments. A test that expects a wrong
  result catches nothing and costs points: it would reject a function
  that is right.
- Only your first 7 tests count. Of two tests with the same integer and
  the same set, only the first counts.
"""


def expect(x, s, result):
    """Say that remove_ordered(x, s) should return result. (Given.)

    Here the function only displays the test. The hidden tests replace it
    by a function that collects your tests.

    >>> expect(3, [1, 3, 5], [1, 5])
    without 3 the set [1, 3, 5] should give [1, 5]
    >>> expect(6, [2, 4, 6, 8], [2, 4, 8])
    without 6 the set [2, 4, 6, 8] should give [2, 4, 8]
    """
    print("without", x, "the set", s, "should give", result)


def my_tests():
    """Test remove_ordered: call expect once for each test, at most 7 times."""
    "*** YOUR CODE HERE ***"

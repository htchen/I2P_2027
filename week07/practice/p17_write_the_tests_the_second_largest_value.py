# Week 7 Practice - Problem 17 - Standard (about 15 minutes)
# Check the examples:  python3 -m doctest p17_write_the_tests_the_second_largest_value.py

"""
# Write the Tests: The Second Largest Value

Somebody has written a function `second_largest(items)`. It takes a list
of integers that holds at least two different values. It should return the
second largest of these values: the largest value of the list that is
smaller than its largest item. A value counts once, however often it is in
the list.

You do not see this function, and you do not write it. You write the tests
that decide whether it is right.

One test is one call of the given function `expect`. The call
`expect([2, 3, 1], 2)` says: "for the list `[2, 3, 1]`, the right result
is 2". Write your tests in the body of `my_tests`, at most 5 of them.

The hidden tests try your tests on several versions of `second_largest`.
All of them are wrong: each returns a wrong result, or stops with an
error, for at least one list. Your tests *catch* a wrong version if one of
them asks for a list for which the version is wrong. You earn points for
every wrong version that your tests catch.

So do not ask which lists are typical. Ask where somebody who writes this
function could make a mistake. Think of the values of the items, of how
often a value is in the list, and of the places where the items stand.
Then put your tests there.

- The first argument of `expect` is a list of at most 6 integers that
  holds at least two different values, and the second is the right result
  for that list. A test that expects a wrong result catches nothing and
  costs points: it would reject a function that is right.
- Only your first 5 tests count. Of two tests for the same list, only the
  first counts.
"""


def expect(items, result):
    """Say that second_largest(items) should return result. (Given.)

    Here the function only displays the test. The hidden tests replace it
    by a function that collects your tests.

    >>> expect([2, 3, 1], 2)
    [2, 3, 1] should give 2
    >>> expect([4, 9, 2], 4)
    [4, 9, 2] should give 4
    """
    print(items, "should give", result)


def my_tests():
    """Test second_largest: call expect once for each test, at most 5 times."""
    "*** YOUR CODE HERE ***"

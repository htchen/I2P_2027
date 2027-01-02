# Week 2 Practice - Problem 21 - Standard (about 12 minutes)
# Check the examples:  python3 -m doctest p21_write_the_tests_the_12_hour_clock.py

"""
# Write the Tests: The 12-Hour Clock

A 24-hour clock numbers the hours of a day from 0 to 23. A 12-hour clock
shows 12 for the hour 0 (midnight) and for the hour 12 (noon). It shows 1
to 11 for the hours 1 to 11, and 1 to 11 again for the hours 13 to 23.

Somebody has written a function `to_12_hour(hour)`. It takes an integer
from 0 to 23 and should return the number that the 12-hour clock shows.
You do not see this function, and you do not write it. You write the tests
that decide whether it is right.

One test is one call of the given function `expect`. The call
`expect(9, 9)` says: "for the hour 9, the right result is 9". Write your
tests in the body of `my_tests`, at most 8 of them.

The hidden tests try your tests on several versions of `to_12_hour`. All
of them are wrong: each returns a wrong result for at least one hour. Your
tests *catch* a wrong version if one of them asks for an hour at which the
version is wrong. You earn points for every wrong version that your tests
catch.

So do not ask which hours are typical. Ask where somebody who writes this
function could make a mistake, and put your tests there.

- The first argument of `expect` is an integer from 0 to 23, and the
  second is the right result for that hour. A test that expects a wrong
  result catches nothing and costs points: it would reject a function
  that is right.
- Only your first 8 tests count. Of two tests for the same hour, only the
  first counts.
"""


def expect(hour, result):
    """Say that to_12_hour(hour) should return result. (Given.)

    Here the function only displays the test. The hidden tests replace it
    by a function that collects your tests.

    >>> expect(9, 9)
    hour 9 should give 9
    >>> expect(5, 5)
    hour 5 should give 5
    """
    print("hour", hour, "should give", result)


def my_tests():
    """Test to_12_hour: call expect once for each test, at most 8 times."""
    "*** YOUR CODE HERE ***"

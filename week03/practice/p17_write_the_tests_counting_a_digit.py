# Week 3 Practice - Problem 17 - Standard (about 12 minutes)
# Check the examples:  python3 -m doctest p17_write_the_tests_counting_a_digit.py

"""
# Write the Tests: Counting a Digit

Somebody has written a function `count_digit(n, d)`. It takes a
non-negative integer `n` and a digit `d`, which is an integer from 0 to 9.
It should return how often the digit `d` occurs among the decimal digits
of `n`. A digit may occur several times, also side by side, and it may not
occur at all. The number 0 has one digit, the digit 0.

You do not see this function, and you do not write it. You write the tests
that decide whether it is right.

One test is one call of the given function `expect`. The call
`expect(1234, 3, 1)` says: "for the number 1234 and the digit 3, the right
result is 1". Write your tests in the body of `my_tests`, at most 6 of
them.

The hidden tests try your tests on several versions of `count_digit`. All
of them are wrong: each returns a wrong result for at least one number and
one digit. Your tests *catch* a wrong version if one of them asks for a
number and a digit for which the version is wrong. You earn points for
every wrong version that your tests catch.

So do not ask which numbers are typical. Ask where somebody who writes
this function with a loop could make a mistake. Think of the place where
the digit stands in the number, of how often it occurs, and of the
smallest numbers. Then put your tests there.

- The first argument of `expect` is an integer from 0 to 999999, the
  second is an integer from 0 to 9, and the third is the right result for
  the two. A test that expects a wrong result catches nothing and costs
  points: it would reject a function that is right.
- Only your first 6 tests count. Of two tests for the same number and the
  same digit, only the first counts.
"""


def expect(n, d, result):
    """Say that count_digit(n, d) should return result. (Given.)

    Here the function only displays the test. The hidden tests replace it
    by a function that collects your tests.

    >>> expect(1234, 3, 1)
    the digit 3 in 1234 should give 1
    >>> expect(5068, 6, 1)
    the digit 6 in 5068 should give 1
    """
    print("the digit", d, "in", n, "should give", result)


def my_tests():
    """Test count_digit: call expect once for each test, at most 6 times."""
    "*** YOUR CODE HERE ***"

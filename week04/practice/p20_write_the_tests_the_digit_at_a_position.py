# Week 4 Practice - Problem 20 - Standard (about 12 minutes)
# Check the examples:  python3 -m doctest p20_write_the_tests_the_digit_at_a_position.py

"""
# Write the Tests: The Digit at a Position

Somebody has written a recursive function `digit_at(n, k)`. It takes a
non-negative integer `n` and a position `k`, which is a non-negative
integer too. It should return the digit of `n` that stands at the position
`k`. The positions are counted from the right and start at 0: the last
digit of `n` stands at position 0, the digit to its left at position 1,
and so on. If `n` has no digit at the position `k`, the result is `None`.
The number 0 has one digit, the digit 0.

You do not see this function, and you do not write it. You write the tests
that decide whether it is right.

One test is one call of the given function `expect`. The call
`expect(7207, 0, 7)` says: "for the number 7207 and the position 0, the
right result is 7". Write your tests in the body of `my_tests`, at most 6
of them.

The hidden tests try your tests on several versions of `digit_at`. All of
them are wrong: each returns a wrong result for at least one number and
one position. Your tests *catch* a wrong version if one of them asks for a
number and a position for which the version is wrong. You earn points for
every wrong version that your tests catch.

So do not ask which numbers are typical. Ask where somebody who writes
this function as a recursion could make a mistake: in a base case, in the
order of two base cases, or in the step to the smaller problem. Think of
the two ends of the number, of the positions that hold no digit, and of
the smallest numbers. Then put your tests there.

- The first argument of `expect` is an integer from 0 to 999999, the
  second is an integer from 0 to 9, and the third is the right result for
  the two: a digit, or `None`. A test that expects a wrong result catches
  nothing and costs points: it would reject a function that is right.
- Only your first 6 tests count. Of two tests for the same number and the
  same position, only the first counts.
"""


def expect(n, k, result):
    """Say that digit_at(n, k) should return result. (Given.)

    Here the function only displays the test. The hidden tests replace it
    by a function that collects your tests.

    >>> expect(7207, 0, 7)
    position 0 of 7207 should give 7
    >>> expect(5385, 0, 5)
    position 0 of 5385 should give 5
    """
    print("position", k, "of", n, "should give", result)


def my_tests():
    """Test digit_at: call expect once for each test, at most 6 times."""
    "*** YOUR CODE HERE ***"

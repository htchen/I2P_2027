# Week 14 Practice - Problem 17 - Standard (about 15 minutes)
# Check the examples:  python3 -m doctest p17_write_the_tests_the_time_of_day.py

"""
# Write the Tests: The Time of Day

A time of day is written as `hh:mm`: two digits for the hour, a colon, and
two digits for the minute, and nothing else. A digit is one of the
characters `0` to `9`. The hour is from 00 to 23, and the minute is from 00
to 59.

Somebody has written a function `parse_time(text)`. It takes a string. If
the string is a time of day, the function should return the number of
minutes since midnight, an integer: 450 for `"07:30"`. For every other
string it should raise a `ValueError`. You do not see this function, and
you do not write it. You write the tests that decide whether it is right.

One test is one call of the given function `expect`. The call
`expect("07:30", 450)` says: "for the text `07:30`, the right result is
450". A test can also expect the exception. The call
`expect("noon", "ValueError")` says: "for the text `noon`, the function
must raise a `ValueError`". Write your tests in the body of `my_tests`, at
most 10 of them.

The hidden tests try your tests on several versions of `parse_time`. All
of them are wrong. For at least one text, each of them does something that
a right function does not do: it returns another number, it returns a
value where it should raise a `ValueError`, it raises a `ValueError` for a
time of day, or it raises an exception of another class. Your tests
*catch* a wrong version if one of them asks for a text at which the
version is wrong. You earn points for every wrong version that your tests
catch.

So do not ask which texts are typical. Ask where somebody who writes this
function could make a mistake, and put your tests there.

- The first argument of `expect` is a string of at most 8 characters. The
  second is the right result for it: an integer, or the string
  `"ValueError"`; the class `ValueError` is taken for that string. A test
  that expects a wrong result catches nothing and costs points: it would
  reject a function that is right.
- Only your first 10 tests count. Of two tests for the same text, only the
  first counts.
"""


def expect(text, result):
    """Say that parse_time(text) should return result, or that it should
    raise a ValueError if result is the string "ValueError". (Given.)

    Here the function only displays the test. The hidden tests replace it
    by a function that collects your tests.

    >>> expect("07:30", 450)
    parse_time('07:30') should return 450
    >>> expect("noon", "ValueError")
    parse_time('noon') should raise a ValueError
    """
    if result == "ValueError" or result is ValueError:
        print(f"parse_time({text!r}) should raise a ValueError")
    else:
        print(f"parse_time({text!r}) should return {result}")


def my_tests():
    """Test parse_time: call expect once for each test, at most 10 times."""
    "*** YOUR CODE HERE ***"

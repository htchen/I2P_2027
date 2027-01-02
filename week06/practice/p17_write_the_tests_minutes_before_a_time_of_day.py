# Week 6 Practice - Problem 17 - Standard (about 15 minutes)
# Check the examples:  python3 -m doctest p17_write_the_tests_minutes_before_a_time_of_day.py

"""
# Write the Tests: Minutes before a Time of Day

A time of day, such as 09:50, is a value of the data type of the lecture:
`make_time(h, m)` makes it, and `hours` and `minutes` return its parts. The
three functions are given below.

Somebody has written a function `time_before(t, k)`. It takes a time of
day `t` and an integer `k` from 0 to 1440, which is the number of minutes
of one day. It should return the time of day that comes `k` minutes before
`t`. That time may lie on the day before. The result is a time of day
again, with hours from 0 to 23 and minutes from 0 to 59.

You do not see this function, and you do not write it. You write the tests
that decide whether it is right.

One test is one call of the given function `expect`. The call
`expect(make_time(9, 50), 20, make_time(9, 30))` says: "20 minutes before
09:50, the right result is 09:30". Write your tests in the body of
`my_tests`, at most 5 of them.

The hidden tests try your tests on several versions of `time_before`. All
of them are wrong: each returns a wrong result for at least one time of
day and one number of minutes. Your tests *catch* a wrong version if one
of them asks for a time of day and a number of minutes for which the
version is wrong. You earn points for every wrong version that your tests
catch.

So do not ask which times are typical. Ask where somebody who writes this
function could make a mistake. Think of the hour that changes, of the day
that changes, and of the results that stand just at such a change. Then
put your tests there.

- The first argument of `expect` is a time of day, the second is an
  integer from 0 to 1440, and the third is the right result for the two,
  which is a time of day too. A test that expects a wrong result catches
  nothing and costs points: it would reject a function that is right.
- Make every time of day with `make_time(h, m)`, for an integer `h` from 0
  to 23 and an integer `m` from 0 to 59. Your tests stay above the
  abstraction barrier: do not use `pair`, `first`, or `rest` in them. The
  hidden tests read your times with `hours` and `minutes`.
- Only your first 5 tests count. Of two tests for the same time of day and
  the same number of minutes, only the first counts.

## Restrictions

- Respect the abstraction barrier: only `make_time`, `hours`, and `minutes`
  may use `pair`, `first`, or `rest`.
"""


from sicp import pair, first, rest


def make_time(h, m):
    """Return the time of day h:m, for 0 <= h < 24 and 0 <= m < 60. (Given.)"""
    return pair(h, m)


def hours(t):
    """Return the hours of the time of day t. (Given.)"""
    return first(t)


def minutes(t):
    """Return the minutes of the time of day t. (Given.)"""
    return rest(t)


def expect(t, k, result):
    """Say that time_before(t, k) should return the time of day result. (Given.)

    Here the function only displays the test. The hidden tests replace it
    by a function that collects your tests.

    >>> expect(make_time(9, 50), 20, make_time(9, 30))
    20 minutes before 09:50 should give 09:30
    >>> expect(make_time(7, 45), 15, make_time(7, 30))
    15 minutes before 07:45 should give 07:30
    """
    print(k, " minutes before ",
          hours(t) // 10, hours(t) % 10, ":", minutes(t) // 10, minutes(t) % 10,
          " should give ",
          hours(result) // 10, hours(result) % 10, ":",
          minutes(result) // 10, minutes(result) % 10, sep="")


def my_tests():
    """Test time_before: call expect once for each test, at most 5 times."""
    "*** YOUR CODE HERE ***"

# Week 2 Practice - Problem 18 - Standard (about 15 minutes)
# Check the examples:  python3 -m doctest p18_mock_exam_problem_2_which_time_is_earlier.py

"""
# Mock Exam, Problem 2: Which Time Is Earlier?

A time of day is given by two integers: the hour, from 0 to 23, and the
minute, from 0 to 59.

Write a predicate `is_earlier(hour1, minute1, hour2, minute2)`. It returns
`True` if the first time is earlier in the day than the second time, and
`False` otherwise. A time is not earlier than itself.

## Restrictions

- Do not use `if` statements or conditional expressions.
"""


def is_earlier(hour1, minute1, hour2, minute2):
    """Return whether the time hour1:minute1 is earlier than hour2:minute2.

    >>> is_earlier(9, 30, 14, 5)
    True
    >>> is_earlier(14, 5, 9, 30)
    False
    >>> is_earlier(9, 30, 9, 45)
    True
    >>> is_earlier(9, 30, 9, 30)
    False
    """
    "*** YOUR CODE HERE ***"

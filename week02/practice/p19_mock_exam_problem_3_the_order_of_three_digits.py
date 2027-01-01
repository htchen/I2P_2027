# Week 2 Practice - Problem 19 - Intermediate (about 25 minutes)
# Check the examples:  python3 -m doctest p19_mock_exam_problem_3_the_order_of_three_digits.py

"""
# Mock Exam, Problem 3: The Order of Three Digits

`n` is an integer from 100 to 999, so it has three digits. Write a function
`digit_order(n)` that returns one of three strings:

- `"increasing"` if every digit is larger than the digit to its left, as in
  159;
- `"decreasing"` if every digit is smaller than the digit to its left, as
  in 720;
- `"neither"` in every other case, as in 585 and in 447.

Plan before you write. Small helper functions, each with one job, keep
`digit_order` readable.

## Restrictions

- Do not use `str`.
"""


# Define your helper functions here.


def digit_order(n):
    """Return "increasing", "decreasing", or "neither" for the three digits of n.

    >>> digit_order(159)
    'increasing'
    >>> digit_order(720)
    'decreasing'
    >>> digit_order(585)
    'neither'
    """
    "*** YOUR CODE HERE ***"

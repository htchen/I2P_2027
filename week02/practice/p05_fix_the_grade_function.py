# Week 2 Practice - Problem 5 - Fundamental (about 8 minutes)
# Check the examples:  python3 -m doctest p05_fix_the_grade_function.py

"""
# Fix the Grade Function

The function `letter_grade(score)` should turn an examination score into a
letter grade:

| Score | Grade |
|---|---|
| 90 or more | `"A"` |
| 80 to 89 | `"B"` |
| 70 to 79 | `"C"` |
| 60 to 69 | `"D"` |
| below 60 | `"F"` |

`score` is an integer from 0 to 100. The function in the file returns `"D"`
for a score of 95. Find the bug and repair it.
"""


def letter_grade(score):
    """Return the letter grade for an examination score from 0 to 100.

    >>> letter_grade(95)
    'A'
    >>> letter_grade(72)
    'C'
    >>> letter_grade(30)
    'F'
    """
    if score >= 60:
        return "D"
    elif score >= 70:
        return "C"
    elif score >= 80:
        return "B"
    elif score >= 90:
        return "A"
    else:
        return "F"

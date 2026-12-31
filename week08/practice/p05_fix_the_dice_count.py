# Week 8 Practice - Problem 5 - Fundamental (about 8 minutes)
# Check the examples:  python3 -m doctest p05_fix_the_dice_count.py

"""
# Fix the Dice Count

`count_rolls(total, dice)` should return the number of ways in which
`dice` dice, rolled one after another, can show numbers that add up to
`total`. Every die shows a number from 1 to 6, and two ways are different
if some die shows different numbers in them. Two dice add up to 3 in two
ways: 1 then 2, and 2 then 1.

`total` and `dice` are non-negative integers. With no dice at all, the
total 0 is reached in one way, and no other total can be reached.

For some arguments the function below returns a number that is too large.
Find the mistake and repair it.

## Restrictions

- Your solution must be recursive.
"""


def count_rolls(total, dice):
    """Return the number of ways in which the given number of dice add up to total.

    >>> count_rolls(3, 2)
    2
    >>> count_rolls(7, 2)
    6
    >>> count_rolls(4, 1)
    1
    """
    if total == 0:
        return 1
    if total < 0 or dice == 0:
        return 0
    return sum([count_rolls(total - face, dice - 1) for face in range(1, 7)])

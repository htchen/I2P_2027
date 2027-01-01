# Week 4 Practice - Problem 18 - Standard (about 12 minutes)
# Check the examples:  python3 -m doctest p18_read_and_judge_powers_of_two.py

"""
# Read and Judge: Powers of Two

A *power of two* is one of the numbers 1, 2, 4, 8, 16, and so on: the number
1, doubled any number of times. The file below defines five functions,
`check_a` to `check_e`. Each of them is supposed to return whether the
positive integer `n` is a power of two, and each of them passes its two
examples. But only some of them are right for every positive integer.

Read the five functions and judge them. Below the functions, replace each
`"?"`:

- if the function is right for every positive integer, by `None`;
- if it is not, by the smallest positive integer for which the function
  returns the wrong answer.

`first_wrong_a` belongs to `check_a`, `first_wrong_b` to `check_b`, and so
on. Do not change the five functions.

Decide by reading first. Try 1, 2, 3, and 4 in your head, and ask what each
line does with an odd number and with an even number. Then you may call the
functions at the prompt, to test what you think.

An integer for which the function is wrong, but which is not the smallest
one, earns a part of the points.
"""


def check_a(n):
    """Return whether the positive integer n is a power of two.

    >>> check_a(16)
    True
    >>> check_a(64)
    True
    """
    if n == 1:
        return True
    if n % 2 == 1:
        return False
    return check_a(n // 2)


def check_b(n):
    """Return whether the positive integer n is a power of two.

    >>> check_b(16)
    True
    >>> check_b(64)
    True
    """
    if n == 2:
        return True
    if n % 2 == 1:
        return False
    return check_b(n // 2)


def check_c(n):
    """Return whether the positive integer n is a power of two.

    >>> check_c(16)
    True
    >>> check_c(64)
    True
    """
    if n == 1:
        return True
    if n % 2 == 1:
        return check_c(n - 1)
    return check_c(n // 2)


def check_d(n):
    """Return whether the positive integer n is a power of two.

    >>> check_d(16)
    True
    >>> check_d(64)
    True
    """
    if n == 1:
        return True
    return n % 2 == 0 and check_d(n // 2)


def check_e(n):
    """Return whether the positive integer n is a power of two.

    >>> check_e(16)
    True
    >>> check_e(64)
    True
    """
    if n == 1:
        return True
    if n % 4 != 0:
        return False
    return check_e(n // 4)


first_wrong_a = "?"
first_wrong_b = "?"
first_wrong_c = "?"
first_wrong_d = "?"
first_wrong_e = "?"

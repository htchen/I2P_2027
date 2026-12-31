"""Week 4 example: the first recursive functions of the lecture.

Every function here has the same three parts: a base case, a recursive call
on a smaller problem, and a combination. The comments name the parts.

Run this file:    python3 recursive_functions.py

Change a base case or a combination and run the file again. Then run
python3 -m doctest recursive_functions.py to see which examples notice.
"""


def factorial(n):
    """Return n!, the product of the integers from 1 to n.

    >>> factorial(4)
    24
    >>> factorial(0)
    1
    """
    if n == 0:                          # base case
        return 1
    return n * factorial(n - 1)         # smaller problem: n - 1; combination: * n


def sum_to(n):
    """Return the sum 1 + 2 + ... + n.

    >>> sum_to(4)
    10
    >>> sum_to(0)
    0
    """
    if n == 0:
        return 0
    return n + sum_to(n - 1)


def power(b, n):
    """Return b to the power n, for a non-negative integer n.

    >>> power(2, 10)
    1024
    >>> power(7, 0)
    1
    """
    if n == 0:
        return 1
    return b * power(b, n - 1)


def sum_digits(n):
    """Return the sum of the decimal digits of the non-negative integer n.

    >>> sum_digits(2027)
    11
    >>> sum_digits(7)
    7
    """
    if n < 10:                          # base case: one digit
        return n
    return sum_digits(n // 10) + n % 10     # smaller problem: n without its last digit


def count_digits(n):
    """Return the number of decimal digits of the non-negative integer n.

    >>> count_digits(2027)
    4
    >>> count_digits(0)
    1
    """
    if n < 10:
        return 1
    return 1 + count_digits(n // 10)


def has_digit(n, d):
    """Return whether the digit d occurs in the non-negative integer n.

    >>> has_digit(2027, 0)
    True
    >>> has_digit(2027, 5)
    False
    >>> has_digit(0, 0)
    True
    """
    if n % 10 == d:                     # first base case: found
        return True
    if n < 10:                          # second base case: nothing left
        return False
    return has_digit(n // 10, d)        # no combination: the answer is passed on


def count_digit(n, d):
    """Return how many times the digit d occurs in the non-negative integer n.

    A variation of has_digit. Counting needs a combination, so the answer
    of the recursive call is no longer passed on unchanged.

    >>> count_digit(2027, 2)
    2
    >>> count_digit(2027, 5)
    0
    >>> count_digit(0, 0)
    1
    """
    if n < 10:
        if n == d:
            return 1
        return 0
    if n % 10 == d:
        return 1 + count_digit(n // 10, d)
    return count_digit(n // 10, d)


print("Counting down by one")
print("  factorial(5) =", factorial(5))
print("  sum_to(100)  =", sum_to(100))
print("  power(2, 16) =", power(2, 16))

print()
print("Taking off the last digit")
print("  sum_digits(2027)    =", sum_digits(2027))
print("  count_digits(2027)  =", count_digits(2027))
print("  has_digit(2027, 0)  =", has_digit(2027, 0))
print("  has_digit(2027, 5)  =", has_digit(2027, 5))
print("  count_digit(2027, 2) =", count_digit(2027, 2))

print()
print("Base cases")
print("  factorial(0) =", factorial(0), "  sum_to(0) =", sum_to(0),
      "  power(9, 0) =", power(9, 0))
print("  sum_digits(0) =", sum_digits(0), "  count_digits(0) =", count_digits(0))

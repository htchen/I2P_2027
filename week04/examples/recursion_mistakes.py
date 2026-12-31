"""Week 4 example: the classic recursion mistakes, each beside its repair.

Run this file:    python3 recursion_mistakes.py

For every pair of functions, find the one difference between the wrong
version and the right one before you read the output.

Two mistakes are not run here, because they do not return: a function with
no base case, and a recursive call that makes no progress. Python stops
both with a RecursionError. The last part of this file shows such a
function with a guard added, so that it can be run.
"""


def sum_to_wrong_base(n):
    """Return a wrong sum: the base case returns 1 for the sum of no numbers."""
    if n == 0:
        return 1
    return n + sum_to_wrong_base(n - 1)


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


def count_digits_zero(n):
    """Return a wrong count: the base case forgets that 0 has one digit."""
    if n == 0:
        return 0
    return 1 + count_digits_zero(n // 10)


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


def factorial_no_return(n):
    """Return None for every n above 0: the recursive case has no return."""
    if n == 0:
        return 1
    n * factorial_no_return(n - 1)


def factorial(n):
    """Return n!, the product of the integers from 1 to n.

    >>> factorial(5)
    120
    >>> factorial(0)
    1
    """
    if n == 0:
        return 1
    return n * factorial(n - 1)


def has_digit_gives_up(n, d):
    """Return a wrong answer: a number with one digit is never compared with d."""
    if n < 10:
        return False
    if n % 10 == d:
        return True
    return has_digit_gives_up(n // 10, d)


def has_digit(n, d):
    """Return whether the digit d occurs in the non-negative integer n.

    >>> has_digit(2027, 2)
    True
    >>> has_digit(2027, 5)
    False
    """
    if n % 10 == d:
        return True
    if n < 10:
        return False
    return has_digit(n // 10, d)


def sum_digits_skips(n):
    """Return a wrong sum: two digits are removed, but only one is added."""
    if n < 10:
        return n
    return sum_digits_skips(n // 100) + n % 10


def sum_digits(n):
    """Return the sum of the decimal digits of the non-negative integer n.

    >>> sum_digits(2027)
    11
    """
    if n < 10:
        return n
    return sum_digits(n // 10) + n % 10


def show_no_progress(n, limit):
    """Print the arguments of a recursion that asks the same question again.

    The recursive call should pass n // 10. It passes n, so the argument
    never changes. A real function of this kind stops with a
    RecursionError. This one gives up after limit calls, so that it can be
    run.

    >>> show_no_progress(2027, 3)
      called with 2027
      called with 2027
      called with 2027
      gave up
    """
    if limit == 0:
        print("  gave up")
    else:
        print("  called with", n)
        show_no_progress(n, limit - 1)


print("1. Wrong value in the base case: the sum of no numbers is 0")
print("   sum_to_wrong_base(4) =", sum_to_wrong_base(4), "  sum_to(4) =", sum_to(4))
print("   sum_to_wrong_base(0) =", sum_to_wrong_base(0), "   sum_to(0) =", sum_to(0))

print()
print("2. Wrong base case: 0 is a number with one digit")
print("   count_digits_zero(2027) =", count_digits_zero(2027),
      "  count_digits(2027) =", count_digits(2027))
print("   count_digits_zero(0)    =", count_digits_zero(0),
      "  count_digits(0)    =", count_digits(0))

print()
print("3. No return in the recursive case")
print("   factorial_no_return(0) =", factorial_no_return(0))
print("   factorial_no_return(1) =", factorial_no_return(1))
print("   factorial(1)           =", factorial(1))
print("   factorial_no_return(2) would stop with a TypeError: 2 * None.")

print()
print("4. Base cases in the wrong order: the first digit is never examined")
print("   has_digit_gives_up(5027, 7) =", has_digit_gives_up(5027, 7),
      "   has_digit(5027, 7) =", has_digit(5027, 7))
print("   has_digit_gives_up(5027, 5) =", has_digit_gives_up(5027, 5),
      "  has_digit(5027, 5) =", has_digit(5027, 5))
print("   has_digit_gives_up(7, 7)    =", has_digit_gives_up(7, 7),
      "  has_digit(7, 7)    =", has_digit(7, 7))

print()
print("5. The smaller problem is too small: a digit is skipped")
print("   sum_digits_skips(2027) =", sum_digits_skips(2027),
      "  sum_digits(2027) =", sum_digits(2027))
print("   sum_digits_skips(11)   =", sum_digits_skips(11),
      "   sum_digits(11)   =", sum_digits(11))

print()
print("6. No progress: the same question again and again")
show_no_progress(2027, 5)

"""Week 3 example: the classic loop mistakes, each beside its repair.

Run this file:    python3 loop_mistakes.py

For every pair of functions, find the one difference between the wrong
version and the right one before you read the output.
"""


def sum_to_off_by_one(n):
    """Return a wrong sum: the loop makes one pass too few."""
    total = 0
    k = 1
    while k < n:
        total += k
        k += 1
    return total


def sum_to(n):
    """Return the sum 1 + 2 + ... + n.

    >>> sum_to(4)
    10
    >>> sum_to(1)
    1
    """
    total = 0
    k = 1
    while k <= n:
        total += k
        k += 1
    return total


def factorial_wrong_start(n):
    """Return a wrong factorial: the product starts at 0 and stays 0."""
    product = 0
    k = 1
    while k <= n:
        product *= k
        k += 1
    return product


def factorial(n):
    """Return n!, the product 1 * 2 * ... * n.

    >>> factorial(5)
    120
    >>> factorial(0)
    1
    """
    product = 1
    k = 1
    while k <= n:
        product *= k
        k += 1
    return product


def has_digit_too_early(n, d):
    """Return a wrong answer: only the last digit of n is examined."""
    while n > 0:
        if n % 10 == d:
            return True
        else:
            return False
        n //= 10
    return False


def has_digit(n, d):
    """Return whether the digit d occurs in the positive integer n.

    >>> has_digit(2027, 0)
    True
    >>> has_digit(2027, 5)
    False
    """
    while n > 0:
        if n % 10 == d:
            return True
        n //= 10
    return False


def show_stuck_loop(n, limit):
    """Print the states of a divisor-counting loop whose update is misplaced.

    The update d += 1 is indented under the if, so d stops changing at the
    first number that does not divide n. A real loop of this kind never
    ends. This one gives up after limit passes, so that it can be run.

    >>> show_stuck_loop(4, 5)
      d = 1 count = 0
      d = 2 count = 1
      d = 3 count = 2
      d = 3 count = 2
      d = 3 count = 2
      gave up after 5 passes
    """
    count = 0
    d = 1
    passes = 0
    while d <= n and passes < limit:
        print("  d =", d, "count =", count)
        if n % d == 0:
            count += 1
            d += 1
        passes += 1
    print("  gave up after", passes, "passes")


def count_divisors(n):
    """Return the number of positive divisors of the positive integer n.

    >>> count_divisors(4)
    3
    """
    count = 0
    d = 1
    while d <= n:
        if n % d == 0:
            count += 1
        d += 1
    return count


print("1. Off by one: < where <= is needed")
print("   sum_to_off_by_one(4) =", sum_to_off_by_one(4), "  sum_to(4) =", sum_to(4))
print("   sum_to_off_by_one(1) =", sum_to_off_by_one(1), "   sum_to(1) =", sum_to(1))

print()
print("2. Wrong initial value: a product must start at 1")
print("   factorial_wrong_start(5) =", factorial_wrong_start(5))
print("   factorial(5)             =", factorial(5))

print()
print("3. Answering too early in a search")
print("   has_digit_too_early(2027, 0) =", has_digit_too_early(2027, 0))
print("   has_digit(2027, 0)           =", has_digit(2027, 0))

print()
print("4. Missing update: the state stops changing")
show_stuck_loop(4, 6)
print("   with the update in the right place, count_divisors(4) =", count_divisors(4))

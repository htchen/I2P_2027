"""Week 3 example: digit loops, searching, and loops inside loops.

Every digit loop uses the same two operations: n % 10 is the last digit of
n, and n // 10 is n without its last digit.

Run the demonstration:      python3 digits_and_search.py
Run the docstring examples: python3 -m doctest -v digits_and_search.py
"""


def sum_digits(n):
    """Return the sum of the decimal digits of the non-negative integer n.

    >>> sum_digits(2027)
    11
    >>> sum_digits(0)
    0
    """
    total = 0
    while n > 0:
        total += n % 10
        n //= 10
    return total


def largest_digit(n):
    """Return the largest decimal digit of the non-negative integer n.

    >>> largest_digit(2027)
    7
    >>> largest_digit(100)
    1
    """
    largest = 0
    while n > 0:
        largest = max(largest, n % 10)
        n //= 10
    return largest


def from_binary(n):
    """Return the value of n read as a binary numeral.

    >>> from_binary(1101)
    13
    >>> from_binary(10000)
    16
    """
    value = 0
    weight = 1
    while n > 0:
        value += n % 10 * weight
        weight *= 2
        n //= 10
    return value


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


def smallest_divisor(n):
    """Return the smallest divisor of n that is greater than 1, for n >= 2.

    The condition of the loop does the searching: the loop continues while d
    is not a divisor. It always ends, because n divides itself.

    >>> smallest_divisor(91)
    7
    >>> smallest_divisor(13)
    13
    """
    d = 2
    while n % d != 0:
        d += 1
    return d


def count_with_digit_sum(n, s):
    """Return how many of the integers 1, 2, ..., n have the digit sum s.

    The inner loop is hidden behind the name sum_digits.

    >>> count_with_digit_sum(100, 10)
    9
    >>> count_with_digit_sum(1000, 1)
    4
    """
    count = 0
    k = 1
    while k <= n:
        if sum_digits(k) == s:
            count += 1
        k += 1
    return count


def print_products(n):
    """Print every product i x j with i and j from 1 to n.

    >>> print_products(2)
    1 x 1 = 1
    1 x 2 = 2
    2 x 1 = 2
    2 x 2 = 4
    """
    i = 1
    while i <= n:
        j = 1
        while j <= n:
            print(i, "x", j, "=", i * j)
            j += 1
        i += 1


print("Digit loops")
print("  sum_digits(2027)      =", sum_digits(2027))
print("  largest_digit(2027)   =", largest_digit(2027))
print("  from_binary(1101)     =", from_binary(1101))
print("  from_binary(11111111) =", from_binary(11111111))

print()
print("Searching: stop as soon as the answer is known")
print("  has_digit(2027, 0)   =", has_digit(2027, 0))
print("  has_digit(2027, 5)   =", has_digit(2027, 5))
print("  smallest_divisor(91) =", smallest_divisor(91))
print("  smallest_divisor(13) =", smallest_divisor(13))

print()
print("A loop whose body calls a function that contains a loop")
print("  count_with_digit_sum(100, 10)  =", count_with_digit_sum(100, 10))
print("  count_with_digit_sum(1000, 10) =", count_with_digit_sum(1000, 10))

print()
print("A loop inside a loop: print_products(3)")
print_products(3)

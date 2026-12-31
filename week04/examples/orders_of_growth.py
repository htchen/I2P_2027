"""Week 4 example: counting the steps of recursive processes.

To count the steps of a recursive function, write the function once more
and compute a count in place of the value. This file counts the
multiplications of two ways to compute a power, the remainders of Euclid's
algorithm, and the calls of a function that repeats a recursive call.

Run this file:    python3 orders_of_growth.py

The tables in the output show linear, logarithmic, and exponential growth.
"""


def square(x):
    return x * x


def expt(b, n):
    """Return b to the power n with n multiplications.

    >>> expt(2, 10)
    1024
    """
    if n == 0:
        return 1
    return b * expt(b, n - 1)


def fast_expt(b, n):
    """Return b to the power n by successive squaring.

    >>> fast_expt(2, 10)
    1024
    >>> fast_expt(3, 13)
    1594323
    """
    if n == 0:
        return 1
    if n % 2 == 0:
        return square(fast_expt(b, n // 2))
    return b * fast_expt(b, n - 1)


def expt_steps(n):
    """Return the number of multiplications that expt(b, n) performs.

    >>> expt_steps(10)
    10
    """
    if n == 0:
        return 0
    return 1 + expt_steps(n - 1)


def fast_expt_steps(n):
    """Return the number of multiplications that fast_expt(b, n) performs.

    >>> fast_expt_steps(10)
    5
    >>> fast_expt_steps(1000)
    15
    """
    if n == 0:
        return 0
    if n % 2 == 0:
        return 1 + fast_expt_steps(n // 2)
    return 1 + fast_expt_steps(n - 1)


def count_halvings(n):
    """Return how many times the positive integer n can be halved to reach 1.

    >>> count_halvings(8)
    3
    >>> count_halvings(1000)
    9
    """
    if n == 1:
        return 0
    return 1 + count_halvings(n // 2)


def gcd(a, b):
    """Return the greatest common divisor of a and b.

    >>> gcd(206, 40)
    2
    """
    if b == 0:
        return a
    return gcd(b, a % b)


def gcd_steps(a, b):
    """Return the number of remainders that gcd(a, b) computes.

    >>> gcd_steps(206, 40)
    4
    >>> gcd_steps(1000000, 999999)
    2
    """
    if b == 0:
        return 0
    return 1 + gcd_steps(b, a % b)


def slow_max_digit(n):
    """Return the largest digit of n. Correct, but it repeats a recursive call.

    >>> slow_max_digit(2027)
    7
    """
    if n < 10:
        return n
    if n % 10 > slow_max_digit(n // 10):
        return n % 10
    return slow_max_digit(n // 10)


def max_digit(n):
    """Return the largest digit of n with one recursive call for every digit.

    >>> max_digit(2027)
    7
    >>> max_digit(9081)
    9
    """
    if n < 10:
        return n
    rest = max_digit(n // 10)
    if n % 10 > rest:
        return n % 10
    return rest


def slow_calls(d):
    """Return the number of calls that slow_max_digit makes for d nines.

    >>> slow_calls(3)
    7
    >>> slow_calls(10)
    1023
    """
    if d == 1:
        return 1
    return 1 + 2 * slow_calls(d - 1)


def show_power_row(n):
    """Print the multiplications of expt and of fast_expt for the exponent n.

    >>> show_power_row(10)
      n = 10    expt: 10    fast_expt: 5
    """
    print("  n =", n, "   expt:", n, "   fast_expt:", fast_expt_steps(n))


print("Multiplications needed for b to the power n")
show_power_row(10)
show_power_row(100)
show_power_row(1000)
show_power_row(1000000)
show_power_row(1000000000)
print("  expt_steps(500) =", expt_steps(500), " (counted by a recursion of its own)")

print()
print("Halving reaches 1 quickly: the logarithm to the base 2, rounded down")
print("  count_halvings(1000)       =", count_halvings(1000))
print("  count_halvings(1000000)    =", count_halvings(1000000))
print("  count_halvings(1000000000) =", count_halvings(1000000000))

print()
print("A power with more than thirty thousand digits; its last six digits")
print("  fast_expt(2, 100000) % 1000000 =", fast_expt(2, 100000) % 1000000)

print()
print("Remainders computed by Euclid's algorithm")
print("  gcd_steps(206, 40)         =", gcd_steps(206, 40))
print("  gcd_steps(1000000, 999999) =", gcd_steps(1000000, 999999))
print("  gcd_steps(832040, 514229)  =", gcd_steps(832040, 514229),
      " (neighbouring Fibonacci numbers)")

print()
print("One recursive call or two: calls needed for a number of d nines")
print("  d = 3     max_digit: 3     slow_max_digit:", slow_calls(3))
print("  d = 10    max_digit: 10    slow_max_digit:", slow_calls(10))
print("  d = 20    max_digit: 20    slow_max_digit:", slow_calls(20))
print("  d = 40    max_digit: 40    slow_max_digit:", slow_calls(40))
print("  max_digit(10 ** 40 - 1) =", max_digit(10 ** 40 - 1))

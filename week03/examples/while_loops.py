"""Week 3 example: the while statement, counting, and accumulating.

Run the demonstration:      python3 while_loops.py
Run the docstring examples: python3 -m doctest -v while_loops.py

Change a condition from <= to <, predict the new output, and run the file
again.
"""


def sum_to(n):
    """Return the sum 1 + 2 + ... + n.

    >>> sum_to(4)
    10
    >>> sum_to(0)
    0
    """
    total = 0
    k = 1
    while k <= n:
        total += k
        k += 1
    return total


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


def count_divisors(n):
    """Return the number of positive divisors of the positive integer n.

    >>> count_divisors(12)
    6
    >>> count_divisors(7)
    2
    """
    count = 0
    d = 1
    while d <= n:
        if n % d == 0:
            count += 1
        d += 1
    return count


def sum_odd(n):
    """Return the sum of the odd numbers from 1 to n.

    >>> sum_odd(7)
    16
    >>> sum_odd(8)
    16
    """
    total = 0
    k = 1
    while k <= n:
        total += k
        k += 2
    return total


def largest_power_of_two(n):
    """Return the largest power of 2 that is not larger than n, for n >= 1.

    >>> largest_power_of_two(100)
    64
    >>> largest_power_of_two(64)
    64
    """
    power = 1
    while power * 2 <= n:
        power *= 2
    return power


def fib(n):
    """Return the Fibonacci number at position n, where fib(0) is 0.

    >>> fib(7)
    13
    >>> fib(0)
    0
    """
    a, b = 0, 1
    k = 0
    while k < n:
        a, b = b, a + b
        k += 1
    return a


def hailstone_steps(n):
    """Return the number of passes until n reaches 1.

    In each pass an even n is halved, and an odd n is replaced by 3 * n + 1.
    Nobody has proved that this loop ends for every positive integer n.

    >>> hailstone_steps(1)
    0
    >>> hailstone_steps(6)
    8
    >>> hailstone_steps(27)
    111
    """
    steps = 0
    while n != 1:
        if n % 2 == 0:
            n //= 2
        else:
            n = 3 * n + 1
        steps += 1
    return steps


print("A while statement at the top level")
k = 1
while k <= 3:
    print("  pass with k =", k)
    k += 1
print("  after the loop, k =", k)

print()
print("Counting and accumulating")
print("  sum_to(4)          =", sum_to(4))
print("  sum_to(100)        =", sum_to(100))
print("  factorial(5)       =", factorial(5))
print("  factorial(0)       =", factorial(0), "  (no pass: the initial value)")
print("  count_divisors(12) =", count_divisors(12))
print("  sum_odd(7)         =", sum_odd(7))

print()
print("A loop whose number of passes is not known in advance")
print("  largest_power_of_two(100) =", largest_power_of_two(100))
print("  largest_power_of_two(64)  =", largest_power_of_two(64))

print()
print("Multiple assignment: every right side is evaluated first")
a, b = 1, 2
a, b = b, a
print("  after a, b = 1, 2 and a, b = b, a:  a =", a, " b =", b)
print("  fib(0), fib(1), ..., fib(10):")
k = 0
while k <= 10:
    print("    position", k, "holds", fib(k))
    k += 1

print()
print("A loop that nobody has proved to end for every argument")
print("  hailstone_steps(6)  =", hailstone_steps(6))
print("  hailstone_steps(27) =", hailstone_steps(27))

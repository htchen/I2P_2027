"""Week 3 example: Euclid's algorithm, primality, and counting steps.

Two loops can be equally correct and very different in cost. This file
counts the passes of a slow loop and a fast loop for the same problem.

Run the demonstration:      python3 gcd_and_primes.py
Run the docstring examples: python3 -m doctest -v gcd_and_primes.py
"""


def gcd_slow(a, b):
    """Return the greatest common divisor of the positive integers a and b.

    Every candidate is tried, from the smaller argument downward.

    >>> gcd_slow(206, 40)
    2
    >>> gcd_slow(16, 28)
    4
    """
    d = min(a, b)
    while a % d != 0 or b % d != 0:
        d -= 1
    return d


def gcd(a, b):
    """Return the greatest common divisor of the non-negative integers a and b.

    This is Euclid's algorithm.

    >>> gcd(206, 40)
    2
    >>> gcd(16, 28)
    4
    >>> gcd(9, 0)
    9
    """
    while b != 0:
        a, b = b, a % b
    return a


def gcd_slow_steps(a, b):
    """Return the number of passes that gcd_slow makes for a and b.

    >>> gcd_slow_steps(206, 40)
    38
    """
    steps = 0
    d = min(a, b)
    while a % d != 0 or b % d != 0:
        d -= 1
        steps += 1
    return steps


def gcd_steps(a, b):
    """Return the number of passes that gcd makes for a and b.

    >>> gcd_steps(206, 40)
    4
    >>> gcd_steps(21, 13)
    6
    """
    steps = 0
    while b != 0:
        a, b = b, a % b
        steps += 1
    return steps


def is_prime(n):
    """Return whether the integer n is a prime number.

    >>> is_prime(97)
    True
    >>> is_prime(91)
    False
    >>> is_prime(1)
    False
    """
    if n < 2:
        return False
    d = 2
    while d * d <= n:
        if n % d == 0:
            return False
        d += 1
    return True


def steps_to_n(n):
    """Return the number of passes when every d from 2 to n - 1 is tried.

    >>> steps_to_n(101)
    99
    """
    steps = 0
    d = 2
    while d < n and n % d != 0:
        d += 1
        steps += 1
    return steps


def steps_to_root(n):
    """Return the number of passes when the search stops at the square root.

    >>> steps_to_root(101)
    9
    """
    steps = 0
    d = 2
    while d * d <= n and n % d != 0:
        d += 1
        steps += 1
    return steps


def count_primes(n):
    """Return the number of primes that are not larger than n.

    >>> count_primes(100)
    25
    """
    count = 0
    k = 2
    while k <= n:
        if is_prime(k):
            count += 1
        k += 1
    return count


print("Greatest common divisors")
print("  gcd(206, 40)   =", gcd(206, 40), "   gcd_slow(206, 40) =", gcd_slow(206, 40))
print("  gcd(1071, 462) =", gcd(1071, 462))
print("  gcd(40, 206)   =", gcd(40, 206), "   (the first pass exchanges the arguments)")

print()
print("Passes of the two GCD loops")
print("  a = 206, b = 40:             slow", gcd_slow_steps(206, 40),
      "  Euclid", gcd_steps(206, 40))
print("  a = 1000000, b = 999999:     slow", gcd_slow_steps(1000000, 999999),
      "  Euclid", gcd_steps(1000000, 999999))
print("  a = 832040, b = 514229:      slow", gcd_slow_steps(832040, 514229),
      "  Euclid", gcd_steps(832040, 514229), "  (neighbouring Fibonacci numbers)")

print()
print("Primes")
print("  is_prime(97) =", is_prime(97), "  is_prime(91) =", is_prime(91))
print("  count_primes(100)   =", count_primes(100))
print("  count_primes(10000) =", count_primes(10000))

print()
print("Passes of two primality tests for a prime n")
print("  n = 101:       up to n", steps_to_n(101), "  up to the square root",
      steps_to_root(101))
print("  n = 10007:     up to n", steps_to_n(10007), "  up to the square root",
      steps_to_root(10007))
print("  n = 1000003:   up to n", steps_to_n(1000003), "  up to the square root",
      steps_to_root(1000003))
print("  n = 1000000007: up to n: not tried, a billion passes",
      "  up to the square root", steps_to_root(1000000007))

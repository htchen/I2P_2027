"""Week 10 example: the sieve of Eratosthenes, a table that is filled in place.

To find all primes up to n, write down the numbers from 2 to n. Take the
first number that is not crossed out: it is a prime. Cross out its
multiples. Repeat. The list of marks changes all the time, and no list is
ever copied.

Run this file:    python3 sieve.py

Before you run it: to find the primes up to 100, which is the largest
number whose multiples have to be crossed out?
"""


def is_prime(n):
    """Return True if n is a prime. This is the test of Week 3: it tries
    the divisors up to the square root of n.

    >>> [n for n in range(20) if is_prime(n)]
    [2, 3, 5, 7, 11, 13, 17, 19]
    """
    if n < 2:
        return False
    d = 2
    while d * d <= n:
        if n % d == 0:
            return False
        d = d + 1
    return True


def primes_up_to(n):
    """Return the list of the primes that are at most n.

    >>> primes_up_to(30)
    [2, 3, 5, 7, 11, 13, 17, 19, 23, 29]
    >>> primes_up_to(1)
    []
    """
    crossed = [False] * (n + 1)      # crossed[k] is True when k is crossed out
    primes = []
    for k in range(2, n + 1):
        if not crossed[k]:
            primes.append(k)
            for multiple in range(k * k, n + 1, k):
                crossed[multiple] = True
    return primes


def sieve_steps(n):
    """Return how many times the sieve for the numbers up to n crosses a
    number out.

    >>> sieve_steps(30)
    24
    """
    crossed = [False] * (n + 1)
    steps = 0
    for k in range(2, n + 1):
        if not crossed[k]:
            for multiple in range(k * k, n + 1, k):
                crossed[multiple] = True
                steps = steps + 1
    return steps


def division_steps(n):
    """Return how many divisions is_prime makes for all numbers up to n.

    >>> division_steps(30)
    45
    """
    steps = 0
    for k in range(2, n + 1):
        d = 2
        while d * d <= k:
            steps = steps + 1
            if k % d == 0:
                break
            d = d + 1
    return steps


def smallest_factors(n):
    """Return a list in which the item at position k is the smallest prime
    factor of k, for every k from 2 to n. The items 0 and 1 are 0.

    A variation: the table keeps a number in place of a mark.

    >>> smallest_factors(12)
    [0, 0, 2, 3, 2, 5, 2, 7, 2, 3, 2, 11, 2]
    """
    factor = [0] * (n + 1)
    for k in range(2, n + 1):
        if factor[k] == 0:
            for multiple in range(k, n + 1, k):
                if factor[multiple] == 0:
                    factor[multiple] = k
    return factor


def factorize(n, factor):
    """Return the prime factors of n as a list, with the table of smallest
    factors.

    >>> factorize(360, smallest_factors(360))
    [2, 2, 2, 3, 3, 5]
    """
    result = []
    while n > 1:
        result.append(factor[n])
        n = n // factor[n]
    return result


print("The primes up to 100")
print(" ", primes_up_to(100))
print("  the same as the test of Week 3 finds:",
      primes_up_to(100) == [n for n in range(101) if is_prime(n)])
print("  the primes whose multiples had to be crossed out:",
      [p for p in primes_up_to(100) if p * p <= 100])

print()
print("The work")
for n in (100, 1000, 10000, 100000):
    print(f"  up to {n:6d}: {len(primes_up_to(n)):5d} primes,"
          f" {sieve_steps(n):7d} marks, {division_steps(n):8d} divisions")

print()
print("A table of smallest prime factors")
table = smallest_factors(1000)
for n in (84, 360, 997, 1000):
    print(" ", n, "=", " * ".join([str(p) for p in factorize(n, table)]))

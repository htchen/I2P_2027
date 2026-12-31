"""Week 12 example: built-in functions that wait.

map, filter, zip, and enumerate return iterators. They do no work when
they are called. The work for an item is done when somebody asks for that
item, and the work that nobody asks for is never done.

Run this file:    python3 lazy_builtins.py

Before you run it: how many numbers does the program have to test to find
the second prime number between 10,000 and 1,000,000? The file prints the
count for a lazy filter and for a list comprehension.
"""

calls = []    # every argument of is_prime and loud_square, in order


def loud_square(x):
    """Return the square of x, and note the call in calls.

    >>> calls.clear()
    >>> loud_square(4)
    16
    >>> calls
    [4]
    """
    calls.append(x)
    return x * x


def is_prime(n):
    """Return True if the integer n is a prime number. Note the call in calls.

    >>> is_prime(97), is_prime(91), is_prime(1)
    (True, False, False)
    """
    calls.append(n)
    if n < 2:
        return False
    d = 2
    while d * d <= n:
        if n % d == 0:
            return False
        d = d + 1
    return True


def second_prime_lazy(low, high):
    """Return the second prime n with low <= n < high, with a lazy filter.

    >>> second_prime_lazy(10000, 1000000)
    10009
    """
    primes = filter(is_prime, range(low, high))
    next(primes)
    return next(primes)


def second_prime_list(low, high):
    """Return the second prime n with low <= n < high, with a list of all.

    >>> second_prime_list(10, 50)
    13
    """
    return [n for n in range(low, high) if is_prime(n)][1]


def all_positive(numbers):
    """Return True if every number is positive. Stop at the first that is not.

    >>> all_positive([3, 1, 2]), all_positive([3, -1, 2])
    (True, False)
    >>> it = iter([5, 0, 7, 8])
    >>> all_positive(it), list(it)
    (False, [7, 8])
    """
    return all(x > 0 for x in numbers)


print("map does its work when it is asked")
calls.clear()
m = map(loud_square, [1, 2, 3])
print("  calls after map(...):", calls)
print("  next(m):", next(m), "  calls:", calls)
print("  list(m):", list(m), "  calls:", calls)
print("  list(m) again:", list(m))

print()
print("filter, zip, and enumerate wait in the same way")
odd = filter(lambda x: x % 2 == 1, range(10))
print("  the first three odd numbers:", next(odd), next(odd), next(odd))
pairs = zip("abc", [1, 2, 3])
print("  next(pairs):", next(pairs), "  what is left:", list(pairs))
numbered = enumerate(["tea", "milk", "juice"])
print("  next(numbered):", next(numbered), "  what is left:", list(numbered))

print()
print("The second prime between 10,000 and 1,000,000 (SICP 3.5.1)")
calls.clear()
print("  with a lazy filter:", second_prime_lazy(10000, 1000000),
      "  numbers tested:", len(calls))
calls.clear()
print("  with a list of all primes up to 20,000:", second_prime_list(10000, 20000),
      "  numbers tested:", len(calls))
print("  (up to 1,000,000 the list would need 990,000 tests)")

print()
print("any and all stop at the first answer")
calls.clear()
found = any(is_prime(n) for n in range(90, 200))
print("  is there a prime from 90 on?", found, "  numbers tested:", calls)
it = iter([5, 0, 7, 8])
print("  all_positive of 5, 0, 7, 8:", all_positive(it), "  left:", list(it))

print()
print("A range is no iterator")
r = range(3)
print("  list(r) twice:", list(r), list(r), "  len(r):", len(r), "  r[1]:", r[1])
print("  iter(r) is r:", iter(r) is r)

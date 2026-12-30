"""Week 3 example: loops that print their own state tables.

Each function is a loop from the lecture with two print calls added: one as
the first statement of the body, and one after the loop. The output is the
state table that you would draw by hand.

Run this file:    python3 state_table.py

To study a loop of your own, add a print call in the same way. Remove it
when you have understood the loop.
"""


def sum_to_traced(n):
    """Return 1 + 2 + ... + n, printing the state before every pass.

    >>> sum_to_traced(3)
      total = 0   k = 1
      total = 1   k = 2
      total = 3   k = 3
      total = 6   k = 4   the loop ends
    6
    """
    total = 0
    k = 1
    while k <= n:
        print("  total =", total, "  k =", k)
        total += k
        k += 1
    print("  total =", total, "  k =", k, "  the loop ends")
    return total


def sum_digits_traced(n):
    """Return the sum of the digits of n, printing the state before every pass.

    >>> sum_digits_traced(2027)
      n = 2027   total = 0
      n = 202   total = 7
      n = 20   total = 9
      n = 2   total = 9
      n = 0   total = 11   the loop ends
    11
    """
    total = 0
    while n > 0:
        print("  n =", n, "  total =", total)
        total += n % 10
        n //= 10
    print("  n =", n, "  total =", total, "  the loop ends")
    return total


def fib_traced(n):
    """Return the Fibonacci number at position n, printing every state.

    >>> fib_traced(3)
      a = 0   b = 1   k = 0
      a = 1   b = 1   k = 1
      a = 1   b = 2   k = 2
      a = 2   b = 3   k = 3   the loop ends
    2
    """
    a, b = 0, 1
    k = 0
    while k < n:
        print("  a =", a, "  b =", b, "  k =", k)
        a, b = b, a + b
        k += 1
    print("  a =", a, "  b =", b, "  k =", k, "  the loop ends")
    return a


def gcd_traced(a, b):
    """Return the greatest common divisor of a and b, printing every state.

    >>> gcd_traced(206, 40)
      a = 206   b = 40
      a = 40   b = 6
      a = 6   b = 4
      a = 4   b = 2
      a = 2   b = 0   the loop ends
    2
    """
    while b != 0:
        print("  a =", a, "  b =", b)
        a, b = b, a % b
    print("  a =", a, "  b =", b, "  the loop ends")
    return a


print("State table of sum_to(4)")
result = sum_to_traced(4)
print("  returned:", result)

print()
print("State table of sum_digits(2027)")
result = sum_digits_traced(2027)
print("  returned:", result)

print()
print("State table of fib(6)")
result = fib_traced(6)
print("  returned:", result)

print()
print("State table of gcd(1071, 462)")
result = gcd_traced(1071, 462)
print("  returned:", result)

print()
print("State table of gcd(21, 13): neighbouring Fibonacci numbers")
result = gcd_traced(21, 13)
print("  returned:", result)

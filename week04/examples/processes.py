"""Week 4 example: one value, three processes.

The factorial is computed by a recursive process, by an iterative process
that is written as a recursive function, and by a while loop. The traced
versions print one line for every call or pass, so that the shape of each
process can be seen.

Run this file:    python3 processes.py

Compare the three tables in the output. In the first, the work is done
when the calls return. In the other two, every line is the complete state.
"""


def factorial(n):
    """Return n! by a linear recursive process.

    >>> factorial(5)
    120
    """
    if n == 0:
        return 1
    return n * factorial(n - 1)


def fact_iter(product, counter, max_count):
    """Return product * counter * (counter + 1) * ... * max_count.

    An iterative process: the recursive call is a tail call.

    >>> fact_iter(1, 1, 5)
    120
    >>> fact_iter(6, 4, 5)
    120
    """
    if counter > max_count:
        return product
    return fact_iter(counter * product, counter + 1, max_count)


def fact_loop(n):
    """Return n! with a while loop: the same iterative process.

    >>> fact_loop(5)
    120
    >>> fact_loop(2000) > 0
    True
    """
    product, counter = 1, 1
    while counter <= n:
        product, counter = counter * product, counter + 1
    return product


def factorial_shape(n):
    """Return n!, printing what waits on the way down and what returns.

    >>> factorial_shape(2)
      n = 2    waits to multiply by 2
      n = 1    waits to multiply by 1
      n = 0    base case
      n = 0    returns 1
      n = 1    returns 1
      n = 2    returns 2
    2
    """
    if n == 0:
        print("  n = 0    base case")
        result = 1
    else:
        print("  n =", n, "   waits to multiply by", n)
        result = n * factorial_shape(n - 1)
    print("  n =", n, "   returns", result)
    return result


def fact_iter_shape(product, counter, max_count):
    """Return the value of fact_iter, printing the state of every call.

    >>> fact_iter_shape(1, 1, 3)
      product = 1    counter = 1
      product = 1    counter = 2
      product = 2    counter = 3
      product = 6    counter = 4    base case: returns 6
    6
    """
    if counter > max_count:
        print("  product =", product, "   counter =", counter,
              "   base case: returns", product)
        return product
    print("  product =", product, "   counter =", counter)
    return fact_iter_shape(counter * product, counter + 1, max_count)


def fact_loop_shape(n):
    """Return n! with a loop, printing the state before every pass.

    >>> fact_loop_shape(3)
      product = 1    counter = 1
      product = 1    counter = 2
      product = 2    counter = 3
      product = 6    counter = 4    the loop ends
    6
    """
    product, counter = 1, 1
    while counter <= n:
        print("  product =", product, "   counter =", counter)
        product, counter = counter * product, counter + 1
    print("  product =", product, "   counter =", counter, "   the loop ends")
    return product


def sum_digits(n):
    """Return the sum of the digits of n by a recursive process.

    >>> sum_digits(2027)
    11
    """
    if n < 10:
        return n
    return sum_digits(n // 10) + n % 10


def sum_digits_iter(n, total):
    """Return total plus the sum of the digits of n, by an iterative process.

    >>> sum_digits_iter(2027, 0)
    11
    >>> sum_digits_iter(27, 100)
    109
    """
    if n == 0:
        return total
    return sum_digits_iter(n // 10, total + n % 10)


def gcd(a, b):
    """Return the greatest common divisor of a and b: Euclid's algorithm.

    >>> gcd(206, 40)
    2
    >>> gcd(16, 28)
    4
    """
    if b == 0:
        return a
    return gcd(b, a % b)


print("A recursive process: factorial(4)")
value = factorial_shape(4)
print("  value:", value)

print()
print("An iterative process written as a recursive function: fact_iter(1, 1, 4)")
value = fact_iter_shape(1, 1, 4)
print("  value:", value)

print()
print("The same iterative process as a loop: fact_loop(4)")
value = fact_loop_shape(4)
print("  value:", value)

print()
print("The three functions agree")
print("  factorial(10)       =", factorial(10))
print("  fact_iter(1, 1, 10) =", fact_iter(1, 1, 10))
print("  fact_loop(10)       =", fact_loop(10))

print()
print("Only the loop can take two thousand steps in Python")
print("  fact_loop(2000) > 0 is", fact_loop(2000) > 0)
print("  factorial(2000) and fact_iter(1, 1, 2000) stop with a RecursionError.")

print()
print("An accumulator turns a deferred addition into a state variable")
print("  sum_digits(2027)         =", sum_digits(2027))
print("  sum_digits_iter(2027, 0) =", sum_digits_iter(2027, 0))
print("  gcd(1071, 462)           =", gcd(1071, 462))

"""Week 4 example: recursive functions that report what they do.

Each function is a function of the lecture with print calls added. A print
call before the recursive call runs on the way down, while the frames are
created. A print call after it runs on the way back, while the calls
return.

Run this file:    python3 recursion_trace.py

To study a recursive function of your own, add print calls in the same way.
Remove them when you have understood the function.
"""


def factorial_traced(n):
    """Return n!, printing every call and every return.

    >>> factorial_traced(2)
      factorial( 2 ) is called
      factorial( 1 ) is called
      factorial( 0 ) is called
      factorial( 0 ) returns 1
      factorial( 1 ) returns 1
      factorial( 2 ) returns 2
    2
    """
    print("  factorial(", n, ") is called")
    if n == 0:
        result = 1
    else:
        result = n * factorial_traced(n - 1)
    print("  factorial(", n, ") returns", result)
    return result


def sum_digits_traced(n):
    """Return the sum of the digits of n, printing every call and return.

    >>> sum_digits_traced(407)
      sum_digits( 407 ) is called
      sum_digits( 40 ) is called
      sum_digits( 4 ) is called
      sum_digits( 4 ) returns 4
      sum_digits( 40 ) returns 4
      sum_digits( 407 ) returns 11
    11
    """
    print("  sum_digits(", n, ") is called")
    if n < 10:
        result = n
    else:
        result = sum_digits_traced(n // 10) + n % 10
    print("  sum_digits(", n, ") returns", result)
    return result


def cascade(n):
    """Print n with fewer and fewer digits, and then with more and more.

    >>> cascade(314)
    314
    31
    3
    31
    314
    """
    if n < 10:
        print(n)
    else:
        print(n)
        cascade(n // 10)
        print(n)


def count_down(n):
    """Print n, n - 1, ..., 1: the print call comes before the recursive call.

    >>> count_down(3)
    3
    2
    1
    """
    if n > 0:
        print(n)
        count_down(n - 1)


def count_up(n):
    """Print 1, 2, ..., n: the print call comes after the recursive call.

    >>> count_up(3)
    1
    2
    3
    """
    if n > 0:
        count_up(n - 1)
        print(n)


def is_even(n):
    """Return whether the non-negative integer n is even.

    >>> is_even(4)
    True
    >>> is_even(7)
    False
    """
    if n == 0:
        return True
    return is_odd(n - 1)


def is_odd(n):
    """Return whether the non-negative integer n is odd.

    >>> is_odd(7)
    True
    >>> is_odd(0)
    False
    """
    if n == 0:
        return False
    return is_even(n - 1)


print("Calls and returns of factorial(4)")
value = factorial_traced(4)
print("  value:", value)

print()
print("Calls and returns of sum_digits(2027)")
value = sum_digits_traced(2027)
print("  value:", value)

print()
print("cascade(2027): before and after the recursive call")
cascade(2027)

print()
print("count_down(4): the print call is before the recursive call")
count_down(4)

print()
print("count_up(4): the print call is after the recursive call")
count_up(4)

print()
print("Mutual recursion")
print("  is_even(10) =", is_even(10), "  is_odd(10) =", is_odd(10))
print("  is_even(7)  =", is_even(7), "  is_odd(7)  =", is_odd(7))

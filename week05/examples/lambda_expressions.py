"""Week 5 example: lambda expressions.

A lambda expression is an expression whose value is a function. This file
puts lambda expressions next to the def statements that do the same, and
shows the mistakes that are easy to make.

Run this file:    python3 lambda_expressions.py

Every line of the output is labelled with the expression that produced it.
Cover the right-hand side and predict it.
"""


def apply_twice(f, x):
    """Return f(f(x)).

    >>> apply_twice(lambda x: x + 5, 1)
    11
    >>> apply_twice(abs, -4)
    4
    """
    return f(f(x))


def tabulate(f, a, b):
    """Print k and f(k) for the integers k = a, a + 1, ..., b.

    >>> tabulate(lambda k: k * k, 1, 3)
    1 1
    2 4
    3 9
    """
    while a <= b:
        print(a, f(a))
        a = a + 1


def first_match(test, a, b):
    """Return the first of the integers a, a + 1, ..., b that passes the test.

    Return None if none of them passes.

    >>> first_match(lambda k: k * k > 50, 1, 100)
    8
    >>> first_match(lambda k: k % 7 == 0 and k % 5 == 0, 1, 100)
    35
    >>> print(first_match(lambda k: k < 0, 1, 100))
    None
    """
    while a <= b:
        if test(a):
            return a
        a = a + 1
    return None


# The same function, defined in two ways.

def cube(x):
    return x * x * x


cube_again = lambda x: x * x * x


# A choice in a lambda expression is a conditional expression.

larger = lambda a, b: a if a > b else b


print("A lambda expression is called like any other function")
print("  (lambda x: x * x)(4)        =", (lambda x: x * x)(4))
print("  (lambda a, b: a + b)(3, 4)  =", (lambda a, b: a + b)(3, 4))
print("  (lambda: 42)()              =", (lambda: 42)())

print()
print("def and lambda make the same kind of value")
print("  cube(3) =", cube(3), "   cube_again(3) =", cube_again(3))

print()
print("A lambda expression as an argument")
print("  apply_twice(lambda x: 10 * x, 7) =", apply_twice(lambda x: 10 * x, 7))
print("  the first k from 1 to 100 with k * k > 50:",
      first_match(lambda k: k * k > 50, 1, 100))
print("  a table of k * (5 - k), for k from 0 to 5:")
tabulate(lambda k: k * (5 - k), 0, 5)

print()
print("A conditional expression in the body")
print("  larger(3, 8), larger(8, 3), larger(5, 5) =",
      larger(3, 8), larger(8, 3), larger(5, 5))

print()
print("Function or result? cube is a function, cube(2) is a number")
print("  apply_twice(cube, 2) =", apply_twice(cube, 2))
print("  apply_twice(cube(2), 2) stops with: TypeError: 'int' object is not callable")

print()
print("The body of a lambda extends as far to the right as it can")
print("  (lambda x: x + 1)(5) =", (lambda x: x + 1)(5))
print("  lambda x: x + 1(5) would try to call the number 1.")

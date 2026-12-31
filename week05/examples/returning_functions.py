"""Week 5 example: functions that return functions.

A function that is created inside a call can be returned. It keeps its
parent frame, so it remembers the arguments of the call that made it: it is
a closure.

Run this file:    python3 returning_functions.py

Before you read a line of the output, say for every part of the expression
whether it is a number or a function.
"""


def identity(x):
    return x


def square(x):
    return x * x


def successor(x):
    return x + 1


def make_adder(n):
    """Return a function that adds n to its argument.

    >>> add_three = make_adder(3)
    >>> add_three(4)
    7
    >>> make_adder(100)(1)
    101
    """
    def adder(k):
        return k + n
    return adder


def make_multiplier(m):
    """Return a function that multiplies its argument by m.

    >>> make_multiplier(10)(7)
    70
    """
    return lambda x: m * x


def divisible_by(d):
    """Return a predicate that tells whether its argument is divisible by d.

    >>> divisible_by(7)(2023)
    True
    >>> divisible_by(7)(2027)
    False
    """
    return lambda n: n % d == 0


def compose(f, g):
    """Return the function that maps x to f(g(x)).

    >>> compose(square, successor)(5)
    36
    >>> compose(successor, square)(5)
    26
    """
    return lambda x: f(g(x))


def twice(f):
    """Return the function that applies f two times.

    >>> twice(square)(3)
    81
    """
    return compose(f, f)


def repeated(f, n):
    """Return the function that applies f n times: a recursion on n.

    >>> repeated(square, 2)(5)
    625
    >>> repeated(successor, 10)(0)
    10
    >>> repeated(square, 0)(7)
    7
    """
    if n == 0:
        return identity
    return compose(f, repeated(f, n - 1))


def repeated_loop(f, n):
    """Return the function that applies f n times: the loop is in the closure.

    >>> repeated_loop(square, 2)(5)
    625
    >>> repeated_loop(successor, 5000)(0)
    5000
    """
    def repeat(x):
        k = 0
        while k < n:
            x, k = f(x), k + 1
        return x
    return repeat


def curry2(f):
    """Return the function g for which g(x)(y) is f(x, y).

    >>> curry2(pow)(2)(10)
    1024
    >>> curry2(max)(3)(8)
    8
    """
    return lambda x: lambda y: f(x, y)


add_three = make_adder(3)
add_ten = make_adder(10)
is_even = divisible_by(2)

print("Two functions from one definition")
print("  add_three(4) =", add_three(4), "   add_ten(4) =", add_ten(4))
print("  make_adder(1)(make_adder(2)(3)) =", make_adder(1)(make_adder(2)(3)))
print("  is_even(10), is_even(7) =", is_even(10), is_even(7))

print()
print("compose(f, g) applies g first")
print("  compose(square, successor)(5) =", compose(square, successor)(5))
print("  compose(successor, square)(5) =", compose(successor, square)(5))
print("  compose(add_three, make_multiplier(2))(5) =",
      compose(add_three, make_multiplier(2))(5))

print()
print("twice and repeated")
print("  twice(square)(3)              =", twice(square)(3))
print("  twice(twice(successor))(0)    =", twice(twice(successor))(0))
print("  twice(twice)(successor)(0)    =", twice(twice)(successor)(0))
print("  repeated(make_multiplier(2), 10)(1) =", repeated(make_multiplier(2), 10)(1))
print("  repeated_loop(successor, 5000)(0)   =", repeated_loop(successor, 5000)(0))
print("  repeated(successor, 5000) stops with a RecursionError: the recursion on n")
print("  would be 5000 calls deep.")

print()
print("Currying: one argument at a time")
print("  curry2(pow)(2)(10)  =", curry2(pow)(2)(10))
print("  curry2(max)(3)(8)   =", curry2(max)(3)(8))
print("  make_adder is the curried form of addition: make_adder(3)(4) =",
      make_adder(3)(4))

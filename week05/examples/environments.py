"""Week 5 example: nested definitions and the environment rule.

Every function has a parent: the frame in which it was created. A name is
looked up in the current frame, then in its parent, and so on to the global
frame. This file shows the rule at work in four small experiments.

Run this file:    python3 environments.py

For each experiment, draw the frames with their parents before you read the
output.
"""


def summation(n, term):
    """Return term(1) + term(2) + ... + term(n).

    >>> summation(3, lambda k: k * k)
    14
    """
    total, k = 0, 1
    while k <= n:
        total, k = total + term(k), k + 1
    return total


def sum_powers(n, p):
    """Return 1**p + 2**p + ... + n**p.

    The inner function finds p in its parent, the frame of sum_powers.

    >>> sum_powers(4, 2)
    30
    >>> sum_powers(3, 3)
    36
    """
    def term(k):
        return k ** p
    return summation(n, term)


def sqrt(x):
    """Return an approximation of the square root of the positive number x.

    The program of Week 3, with the helpers inside. They use x without
    receiving it as an argument.

    >>> round(sqrt(9), 3)
    3.0
    >>> round(sqrt(2), 3)
    1.414
    """
    def improve(guess):
        return (guess + x / guess) / 2

    def good_enough(guess):
        return abs(guess * guess - x) < 0.001

    guess = 1.0
    while not good_enough(guess):
        guess = improve(guess)
    return guess


# Experiment 1: the parent is where a function was defined, not where it
# was called.

n = 100


def show_n():
    return n


def caller():
    """Return what show_n finds, although n is 5 here.

    >>> caller()
    100
    """
    n = 5
    return show_n()


# Experiment 2: an inner function finds the parameter of the outer function
# before the global name.

x = 100


def outer(x):
    def inner(y):
        return x + y
    return inner


# Experiment 3: a parameter of the inner function hides the name of the outer
# function, inside the inner function only.

def shadow(a):
    """Return inner(a + 1) + a, where the parameter of inner is also a.

    >>> shadow(5)
    17
    """
    def inner(a):
        return a * 2
    return inner(a + 1) + a


# Experiment 4: three levels. The innermost function reaches two frames up.

def level_one(a):
    def level_two(b):
        def level_three(c):
            return a * 100 + b * 10 + c
        return level_three
    return level_two


print("A nested definition uses the names around it")
print("  sum_powers(4, 1) =", sum_powers(4, 1))
print("  sum_powers(4, 2) =", sum_powers(4, 2))
print("  sum_powers(4, 3) =", sum_powers(4, 3))
print("  sqrt(2) =", sqrt(2))

print()
print("Experiment 1: defined at the top level, called from a frame where n is 5")
print("  caller() =", caller())

print()
print("Experiment 2: the parent frame comes before the global frame")
print("  outer(1)(10) =", outer(1)(10), "  and the global x is still", x)

print()
print("Experiment 3: a parameter hides an outer name, inside its function only")
print("  shadow(5) =", shadow(5))

print()
print("Experiment 4: a chain of three frames")
print("  level_one(1)(2)(3) =", level_one(1)(2)(3))

"""Week 1 example: watching the order in which calls happen.

Each function here prints a line when its body starts to run. The output
shows two rules from the lecture:

  1. The operands of a call are evaluated before the function is applied.
  2. Every call gets its own local frame, with its own parameter values.

Run this file:    python3 call_trace.py
"""


def square(x):
    print("      square starts with x =", x)
    return x * x


def sum_squares(x, y):
    print("   sum_squares starts with x =", x, "and y =", y)
    return square(x) + square(y)


def f(a):
    print("f starts with a =", a)
    return sum_squares(a + 1, a * 2)


print("Evaluating f(5)")
result = f(5)
print("The value of f(5) is", result)

print()
print("Evaluating square(square(3)): the inner call runs first")
result = square(square(3))
print("The value of square(square(3)) is", result)

print()
print("A parameter is local: the global x does not change")
x = 3
print("Before the call, the global x is", x)
result = square(x + 4)
print("The value of square(x + 4) is", result)
print("After the call, the global x is", x)

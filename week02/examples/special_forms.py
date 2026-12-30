"""Week 2 example: why if cannot be an ordinary function.

A call expression evaluates every operand before the function is applied.
The if statement, the conditional expression, and, and or do not: each has
an evaluation rule of its own.

Run this file:    python3 special_forms.py

Read the output next to the code and explain every line of it.
"""


def loud(value):
    """Print a line that shows value, then return value unchanged.

    >>> loud("x")
    evaluating x
    'x'
    """
    print("evaluating", value)
    return value


def if_function(condition, true_result, false_result):
    """Return true_result if condition is true, and false_result otherwise.

    >>> if_function(3 > 2, 10, 20)
    10
    >>> if_function(3 < 2, 10, 20)
    20
    """
    if condition:
        return true_result
    else:
        return false_result


def and_function(left, right):
    """Return the value of left and right, for two values already computed.

    >>> and_function(True, False)
    False
    """
    return left and right


def reciprocal(x):
    """Return 1 / x, or 0 if x is zero.

    >>> reciprocal(4)
    0.25
    >>> reciprocal(0)
    0
    """
    if x != 0:
        return 1 / x
    else:
        return 0


print("1. if_function is a function: both results are evaluated first")
result = if_function(True, loud("the consequent"), loud("the alternative"))
print("   value:", result)

print()
print("2. A conditional expression evaluates only the part that it needs")
result = loud("the consequent") if True else loud("the alternative")
print("   value:", result)

print()
print("3. and_function is a function: the right operand is evaluated")
result = and_function(loud(False), loud(True))
print("   value:", result)

print()
print("4. The operator and skips the right operand")
result = loud(False) and loud(True)
print("   value:", result)

print()
print("5. reciprocal uses an if statement, so 1 / x is not evaluated for x = 0")
print("   reciprocal(4) =", reciprocal(4))
print("   reciprocal(0) =", reciprocal(0))
print("   With x bound to 0, if_function(x != 0, 1 / x, 0) would stop with a")
print("   ZeroDivisionError, because 1 / x is evaluated before the call.")

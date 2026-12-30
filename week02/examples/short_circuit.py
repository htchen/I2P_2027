"""Week 2 example: short-circuit evaluation of and and or.

The function loud prints a line every time it is called, so the output shows
which operands were evaluated, and in which order.

Run this file:    python3 short_circuit.py

Read the output next to the code and explain every line of it.
"""


def loud(value):
    """Print a line that shows value, then return value unchanged.

    >>> loud(3)
    evaluating 3
    3
    """
    print("evaluating", value)
    return value


def divides_safely(d, n):
    """Return whether d divides n without a remainder; False if d is zero.

    >>> divides_safely(3, 12)
    True
    >>> divides_safely(5, 12)
    False
    >>> divides_safely(0, 12)
    False
    """
    return d != 0 and n % d == 0


def reciprocal_above_two(x):
    """Return whether 1 / x is greater than 2; False if x is zero.

    >>> reciprocal_above_two(0.25)
    True
    >>> reciprocal_above_two(4)
    False
    >>> reciprocal_above_two(0)
    False
    """
    return x != 0 and 1 / x > 2


print("1. loud(False) and loud(True): the right operand is skipped")
result = loud(False) and loud(True)
print("   value:", result)

print()
print("2. loud(True) and loud(False): both operands are needed")
result = loud(True) and loud(False)
print("   value:", result)

print()
print("3. loud(True) or loud(False): the right operand is skipped")
result = loud(True) or loud(False)
print("   value:", result)

print()
print("4. loud(False) or loud(True): both operands are needed")
result = loud(False) or loud(True)
print("   value:", result)

print()
print("5. A chain stops at the first operand that decides the result")
result = loud(1) > 0 and loud(2) > 5 and loud(3) > 0
print("   value:", result)

print()
print("6. A guard on the left protects the division on the right")
print("   divides_safely(3, 12)       =", divides_safely(3, 12))
print("   divides_safely(0, 12)       =", divides_safely(0, 12))
print("   reciprocal_above_two(0.25)  =", reciprocal_above_two(0.25))
print("   reciprocal_above_two(0)     =", reciprocal_above_two(0))
print("   With the operands in the other order, 1 / x > 2 and x != 0, the last")
print("   call would stop with a ZeroDivisionError.")

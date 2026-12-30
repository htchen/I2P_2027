"""Week 1 example: return hands back a value, print only displays text.

Run this file:    python3 print_vs_return.py

Read the output next to the code and explain every line of it.
"""


def square(x):
    """Return x times x. This is a pure function."""
    return x * x


def print_square(x):
    """Display x times x. This function returns None."""
    print(x * x)


print("1. A returned value can be used in a larger expression")
print("   square(4) + 1 =", square(4) + 1)

print()
print("2. A function that prints returns None")
result = print_square(4)
print("   the value of print_square(4) is", result)

print()
print("3. print(print(1), print(2)): the operands are evaluated first")
print(print(1), print(2))

print()
print("4. A pure function can be nested; the printed value cannot be reused")
print("   square(square(3)) =", square(square(3)))
print("   calling print_square(3) displays:")
print_square(3)
print("   but print_square(print_square(3)) would fail, because the inner call")
print("   returns None and None cannot be multiplied.")

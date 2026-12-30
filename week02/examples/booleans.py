"""Week 2 example: comparisons, boolean values, and boolean operators.

Run this file:

    python3 booleans.py

Then change one expression, predict the new output, and run the file again.
"""

print("Comparisons have boolean values")
print("  3 < 5       =", 3 < 5)
print("  5 <= 5      =", 5 <= 5)
print("  3 > 5       =", 3 > 5)
print("  2 + 2 == 4  =", 2 + 2 == 4)
print("  2 + 2 != 4  =", 2 + 2 != 4)
print("  7 == 7.0    =", 7 == 7.0)

print()
print("Arithmetic is done before the comparison")
print("  1 + 2 < 2 * 2      =", 1 + 2 < 2 * 2)
print("  2 ** 3 < 3 ** 2    =", 2 ** 3 < 3 ** 2)
print("  17 // 5 == 3       =", 17 // 5 == 3)

print()
print("= binds a name, == asks a question")
x = 5
print("  after x = 5:  x == 5 is", x == 5, "and x == 6 is", x == 6)

print()
print("A boolean is a value and can be bound to a name")
is_warm = 28 > 25
print("  after is_warm = 28 > 25:  is_warm is", is_warm)

print()
print("The truth table of and")
print("  True  and True   =", True and True)
print("  True  and False  =", True and False)
print("  False and True   =", False and True)
print("  False and False  =", False and False)

print()
print("The truth table of or")
print("  True  or True   =", True or True)
print("  True  or False  =", True or False)
print("  False or True   =", False or True)
print("  False or False  =", False or False)

print()
print("The truth table of not")
print("  not True   =", not True)
print("  not False  =", not False)

print()
print("Precedence: comparisons, then not, then and, then or")
print("  not 1 == 2                 =", not 1 == 2)
print("  True or False and False    =", True or False and False)
print("  (True or False) and False  =", (True or False) and False)

print()
print("A chained comparison")
n = 7
print("  with n = 7:  0 <= n <= 9          =", 0 <= n <= 9)
print("  with n = 7:  0 <= n and n <= 9    =", 0 <= n and n <= 9)

print()
print("Floats are approximations: compare them by closeness")
print("  0.1 + 0.2 == 0.3                    =", 0.1 + 0.2 == 0.3)
print("  abs((0.1 + 0.2) - 0.3) < 0.000001   =", abs((0.1 + 0.2) - 0.3) < 0.000001)

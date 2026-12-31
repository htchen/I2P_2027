"""Week 1 example: numbers, operators, and call expressions.

Run this file:

    python3 expressions.py

Then change one expression, predict the new output, and run the file again.
"""

from math import sqrt
from operator import add, mul, sub

print("Arithmetic operators")
print("  7 / 2      =", 7 / 2)
print("  8 / 2      =", 8 / 2)
print("  7 // 2     =", 7 // 2)
print("  7 % 2      =", 7 % 2)
print("  2 ** 10    =", 2 ** 10)

print()
print("Taking a number apart with // and %")
print("  2027 % 10        =", 2027 % 10)
print("  2027 // 10       =", 2027 // 10)
print("  2027 // 10 % 10  =", 2027 // 10 % 10)

print()
print("Precedence")
print("  1 + 2 * 3    =", 1 + 2 * 3)
print("  (1 + 2) * 3  =", (1 + 2) * 3)
print("  10 - 4 - 3   =", 10 - 4 - 3)
print("  2 * 3 ** 2   =", 2 * 3 ** 2)

print()
print("Call expressions")
print("  max(7.5, 9.5)  =", max(7.5, 9.5))
print("  pow(2, 10)     =", pow(2, 10))
print("  abs(-3)        =", abs(-3))
print("  sqrt(16)       =", sqrt(16))

print()
print("Nested call expressions")
print("  add(mul(2, 3), 4)                          =", add(mul(2, 3), 4))
print("  mul(add(2, mul(4, 6)), add(3, 5))          =",
      mul(add(2, mul(4, 6)), add(3, 5)))
print("  mul(add(2, mul(4, 6)), add(add(3, 5), 7))  =",
      mul(add(2, mul(4, 6)), add(add(3, 5), 7)))
print("  sub(100, mul(7, add(8, 4)))                =", sub(100, mul(7, add(8, 4))))

print()
print("An operator and its function form give the same value")
print("  2 * 3 + 4          =", 2 * 3 + 4)
print("  add(mul(2, 3), 4)  =", add(mul(2, 3), 4))

print()
print("Integers are exact, floats are approximations")
print("  2 ** 100   =", 2 ** 100)
print("  0.1 + 0.2  =", 0.1 + 0.2)
print("  round(0.1 + 0.2, 6)  =", round(0.1 + 0.2, 6))

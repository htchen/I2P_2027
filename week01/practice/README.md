# Week 1 Practice — Expressions and Functions

16 ungraded problems. Work on as many as you can; the examinations use problems of the same style and the same four levels.

## How to work on a problem

1. Open the starter file and read the statement at the top.
2. Replace `"*** YOUR CODE HERE ***"` with your own code. Use only the Python features introduced in the lectures so far.
3. Run the examples in the docstrings:

   ```sh
   python3 -m doctest p01_total_seconds.py
   ```

   No output means that every example passed. Add `-v` to see each example.

The examples are only examples. The online judge runs more tests in four groups: basic inputs, general cases, edge cases, and advanced cases (larger inputs or efficiency).

Three rules hold for every problem, here and in the examinations:

- A function *returns* its result. It prints nothing, unless the problem asks for output.
- The type of a result matters: `4` and `4.0` are different results.
- **Restrictions** are part of the problem. A solution that breaks one receives no credit, even if its results are correct.

## Problems

| # | Problem | Level | Minutes | File |
|---|---------|-------|---------|------|
| 1 | [Total Seconds](#p01-total-seconds) | Fundamental | 5 | [`p01_total_seconds.py`](p01_total_seconds.py) |
| 2 | [Fahrenheit to Celsius](#p02-fahrenheit-to-celsius) | Fundamental | 5 | [`p02_fahrenheit_to_celsius.py`](p02_fahrenheit_to_celsius.py) |
| 3 | [Sum of Squares](#p03-sum-of-squares) | Fundamental | 6 | [`p03_sum_of_squares.py`](p03_sum_of_squares.py) |
| 4 | [Ones and Tens](#p04-ones-and-tens) | Fundamental | 8 | [`p04_ones_and_tens.py`](p04_ones_and_tens.py) |
| 5 | [Print Is Not Return](#p05-print-is-not-return) | Fundamental | 5 | [`p05_print_is_not_return.py`](p05_print_is_not_return.py) |
| 6 | [Area of a Ring](#p06-area-of-a-ring) | Standard | 10 | [`p06_area_of_a_ring.py`](p06_area_of_a_ring.py) |
| 7 | [Distance Between Two Points](#p07-distance-between-two-points) | Standard | 10 | [`p07_distance_between_two_points.py`](p07_distance_between_two_points.py) |
| 8 | [Clock Parts](#p08-clock-parts) | Standard | 12 | [`p08_clock_parts.py`](p08_clock_parts.py) |
| 9 | [Swap Two Digits](#p09-swap-two-digits) | Standard | 12 | [`p09_swap_two_digits.py`](p09_swap_two_digits.py) |
| 10 | [Find and Fix: Average](#p10-find-and-fix-average) | Standard | 12 | [`p10_find_and_fix_average.py`](p10_find_and_fix_average.py) |
| 11 | [Sum of the Two Larger Squares](#p11-sum-of-the-two-larger-squares) | Intermediate | 20 | [`p11_two_larger_squares.py`](p11_two_larger_squares.py) |
| 12 | [Fewest Coins](#p12-fewest-coins) | Intermediate | 20 | [`p12_fewest_coins.py`](p12_fewest_coins.py) |
| 13 | [Reverse Three Digits](#p13-reverse-three-digits) | Intermediate | 20 | [`p13_reverse_three_digits.py`](p13_reverse_three_digits.py) |
| 14 | [Boxes Needed](#p14-boxes-needed) | Intermediate | 20 | [`p14_boxes_needed.py`](p14_boxes_needed.py) |
| 15 | [Add Seconds to a Clock Time](#p15-add-seconds-to-a-clock-time) | Challenging | 30 | [`p15_add_seconds.py`](p15_add_seconds.py) |
| 16 | [Check Digit](#p16-check-digit) | Challenging | 30 | [`p16_check_digit.py`](p16_check_digit.py) |

---

## P01. Total Seconds

*Fundamental · about 5 minutes · [`p01_total_seconds.py`](p01_total_seconds.py)*

A length of time is given as a number of hours, minutes, and seconds.
Write a function `total_seconds(hours, minutes, seconds)` that returns the
same length of time as a single number of seconds.

All three arguments are non-negative integers. They are not limited to the
usual clock ranges: `total_seconds(0, 90, 0)` means ninety minutes.

```python
def total_seconds(hours, minutes, seconds):
    """Return the number of seconds in the given hours, minutes, and seconds.

    >>> total_seconds(0, 0, 45)
    45
    >>> total_seconds(0, 2, 5)
    125
    >>> total_seconds(1, 1, 1)
    3661
    """
    "*** YOUR CODE HERE ***"
```

---

## P02. Fahrenheit to Celsius

*Fundamental · about 5 minutes · [`p02_fahrenheit_to_celsius.py`](p02_fahrenheit_to_celsius.py)*

Write a function `to_celsius(fahrenheit)` that converts a temperature from
degrees Fahrenheit to degrees Celsius. A temperature of F degrees Fahrenheit
is (F - 32) * 5 / 9 degrees Celsius.

The argument may be any number. The result is a float.

```python
def to_celsius(fahrenheit):
    """Return the Celsius temperature for a Fahrenheit temperature.

    >>> to_celsius(212)
    100.0
    >>> to_celsius(32)
    0.0
    >>> round(to_celsius(98.6), 1)
    37.0
    """
    "*** YOUR CODE HERE ***"
```

---

## P03. Sum of Squares

*Fundamental · about 6 minutes · [`p03_sum_of_squares.py`](p03_sum_of_squares.py)*

Define two functions.

- `square(x)` returns `x` multiplied by itself.
- `sum_of_squares(x, y)` returns the square of `x` plus the square of `y`.
  It must call `square` to do so.

The arguments may be any numbers.

**Restrictions**

- Your solution must use `square`.

```python
def square(x):
    """Return x times x.

    >>> square(3)
    9
    >>> square(-4)
    16
    """
    "*** YOUR CODE HERE ***"


def sum_of_squares(x, y):
    """Return the sum of the squares of x and y.

    >>> sum_of_squares(3, 4)
    25
    >>> sum_of_squares(1, 1)
    2
    """
    "*** YOUR CODE HERE ***"
```

---

## P04. Ones and Tens

*Fundamental · about 8 minutes · [`p04_ones_and_tens.py`](p04_ones_and_tens.py)*

Define two functions for a non-negative integer `n`.

- `ones_digit(n)` returns the last digit of `n`.
- `tens_digit(n)` returns the digit just before the last one. If `n` has only
  one digit, its tens digit is 0.

For example, the ones digit of 2027 is 7 and its tens digit is 2.

**Restrictions**

- Do not use `str`.

```python
def ones_digit(n):
    """Return the last digit of the non-negative integer n.

    >>> ones_digit(2027)
    7
    >>> ones_digit(40)
    0
    """
    "*** YOUR CODE HERE ***"


def tens_digit(n):
    """Return the tens digit of the non-negative integer n.

    >>> tens_digit(2027)
    2
    >>> tens_digit(7)
    0
    """
    "*** YOUR CODE HERE ***"
```

---

## P05. Print Is Not Return

*Fundamental · about 5 minutes · [`p05_print_is_not_return.py`](p05_print_is_not_return.py)*

The function `double` was meant to return twice its argument, and `quadruple`
calls `double` twice. The example for `double` already passes, yet
`quadruple(3)` stops with an error instead of returning 12.

Find the bug and repair it. Leave `quadruple` as it is.

**Restrictions**

- Your solution must use `double`.

```python
def double(x):
    """Return twice x.

    >>> double(4)
    8
    """
    print(x * 2)


def quadruple(x):
    """Return four times x.

    >>> quadruple(3)
    12
    """
    return double(double(x))
```

---

## P06. Area of a Ring

*Standard · about 10 minutes · [`p06_area_of_a_ring.py`](p06_area_of_a_ring.py)*

A ring is a disc of radius `outer` with a round hole of radius `inner` cut
from its centre. Define two functions.

- `circle_area(radius)` returns the area of a circle, pi times the radius
  squared.
- `ring_area(outer, inner)` returns the area of the ring. It must call
  `circle_area`.

The radii are non-negative numbers and `inner` is not larger than `outer`.
The name `pi` is already imported for you.

**Restrictions**

- Your solution must use `circle_area`.

```python
from math import pi


def circle_area(radius):
    """Return the area of a circle with the given radius.

    >>> round(circle_area(1), 4)
    3.1416
    >>> round(circle_area(2), 4)
    12.5664
    """
    "*** YOUR CODE HERE ***"


def ring_area(outer, inner):
    """Return the area between two circles with the same centre.

    >>> round(ring_area(2, 1), 4)
    9.4248
    >>> ring_area(5, 5)
    0.0
    """
    "*** YOUR CODE HERE ***"
```

---

## P07. Distance Between Two Points

*Standard · about 10 minutes · [`p07_distance_between_two_points.py`](p07_distance_between_two_points.py)*

Write a function `distance(x1, y1, x2, y2)` that returns the straight-line
distance between the points (x1, y1) and (x2, y2) in the plane. The distance
is the square root of the sum of the squared differences of the coordinates.

The coordinates may be any numbers. The result is a float. The function
`sqrt` is already imported for you.

**Restrictions**

- Do not use `hypot`.
- Do not use `dist`.

```python
from math import sqrt


def distance(x1, y1, x2, y2):
    """Return the distance between the points (x1, y1) and (x2, y2).

    >>> distance(0, 0, 3, 4)
    5.0
    >>> distance(1, 1, 4, 5)
    5.0
    >>> distance(2, 7, 2, 7)
    0.0
    """
    "*** YOUR CODE HERE ***"
```

---

## P08. Clock Parts

*Standard · about 12 minutes · [`p08_clock_parts.py`](p08_clock_parts.py)*

A digital clock stores the time of day as the number of seconds since
midnight, an integer `t` with 0 <= t < 86400. Define three functions that
give the numbers the clock displays.

- `hours_part(t)` returns the hours, from 0 to 23.
- `minutes_part(t)` returns the minutes, from 0 to 59.
- `seconds_part(t)` returns the seconds, from 0 to 59.

For example, 3725 seconds after midnight the clock shows 1:02:05.

```python
def hours_part(t):
    """Return the hours shown t seconds after midnight.

    >>> hours_part(3725)
    1
    >>> hours_part(86399)
    23
    """
    "*** YOUR CODE HERE ***"


def minutes_part(t):
    """Return the minutes shown t seconds after midnight.

    >>> minutes_part(3725)
    2
    >>> minutes_part(86399)
    59
    """
    "*** YOUR CODE HERE ***"


def seconds_part(t):
    """Return the seconds shown t seconds after midnight.

    >>> seconds_part(3725)
    5
    >>> seconds_part(86399)
    59
    """
    "*** YOUR CODE HERE ***"
```

---

## P09. Swap Two Digits

*Standard · about 12 minutes · [`p09_swap_two_digits.py`](p09_swap_two_digits.py)*

Write a function `swap_digits(n)` that exchanges the tens digit and the ones
digit of `n` and returns the resulting number.

`n` is an integer with 0 <= n <= 99. A number below 10 has the tens digit 0,
so swapping 4 gives 40, and swapping 50 gives 5.

**Restrictions**

- Do not use `str`.

```python
def swap_digits(n):
    """Return n with its tens digit and ones digit exchanged.

    >>> swap_digits(37)
    73
    >>> swap_digits(50)
    5
    >>> swap_digits(4)
    40
    """
    "*** YOUR CODE HERE ***"
```

---

## P10. Find and Fix: Average

*Standard · about 12 minutes · [`p10_find_and_fix_average.py`](p10_find_and_fix_average.py)*

This function is supposed to return the average of two numbers, but it has a
bug:

```python
def average(a, b):
    return a + b / 2
```

Do two things.

1. Bind the names `a` and `b` to two numbers for which `average(a, b)`
   returns a wrong result. For some arguments the buggy function happens to
   be right, so choose with care.
2. Write `fixed_average(a, b)`, which returns the correct average of any two
   numbers.

```python
a = 0
b = 0


def fixed_average(a, b):
    """Return the average of a and b.

    >>> fixed_average(1, 2)
    1.5
    >>> fixed_average(4, 6)
    5.0
    """
    "*** YOUR CODE HERE ***"
```

---

## P11. Sum of the Two Larger Squares

*Intermediate · about 20 minutes · [`p11_two_larger_squares.py`](p11_two_larger_squares.py)*

Write a function `two_larger_squares(a, b, c)` that takes three numbers and
returns the sum of the squares of the two larger ones.

For example, the two larger numbers among 1, 2, and 3 are 2 and 3, so the
result is 4 + 9 = 13. "Larger" refers to the numbers themselves, not to their
squares: among -5, 1, and 2 the two larger numbers are 1 and 2. If two of the
numbers are equal, either of them may be counted.

Hint: you know the built-in functions `max` and `min`.

**Restrictions**

- Do not use `if` statements or conditional expressions.
- Do not use `sorted`.

```python
def two_larger_squares(a, b, c):
    """Return the sum of the squares of the two larger numbers among a, b, c.

    >>> two_larger_squares(1, 2, 3)
    13
    >>> two_larger_squares(5, 3, 4)
    41
    >>> two_larger_squares(-5, 1, 2)
    5
    """
    "*** YOUR CODE HERE ***"
```

---

## P12. Fewest Coins

*Intermediate · about 20 minutes · [`p12_fewest_coins.py`](p12_fewest_coins.py)*

Coins come in four values: 50, 10, 5, and 1. Write a function
`fewest_coins(amount)` that returns the smallest number of coins whose values
add up to `amount`.

For these four values the smallest number is reached by taking the largest
coin as many times as possible, then the next largest, and so on. For
example, 68 = 50 + 10 + 5 + 1 + 1 + 1 needs 6 coins.

`amount` is a non-negative integer.

```python
def fewest_coins(amount):
    """Return the smallest number of coins of values 50, 10, 5, 1 that make amount.

    >>> fewest_coins(68)
    6
    >>> fewest_coins(50)
    1
    >>> fewest_coins(9)
    5
    """
    "*** YOUR CODE HERE ***"
```

---

## P13. Reverse Three Digits

*Intermediate · about 20 minutes · [`p13_reverse_three_digits.py`](p13_reverse_three_digits.py)*

Write a function `reverse3(n)` that returns the number formed by the digits
of `n` in reverse order.

`n` is an integer with 100 <= n <= 999. The result is an ordinary number, so
zeros that would come first disappear: reversing 120 gives 21.

**Restrictions**

- Do not use `str`.

```python
def reverse3(n):
    """Return the three-digit number n with its digits in reverse order.

    >>> reverse3(123)
    321
    >>> reverse3(120)
    21
    >>> reverse3(505)
    505
    """
    "*** YOUR CODE HERE ***"
```

---

## P14. Boxes Needed

*Intermediate · about 20 minutes · [`p14_boxes_needed.py`](p14_boxes_needed.py)*

A box holds at most `capacity` items. Write a function
`boxes_needed(items, capacity)` that returns the smallest number of boxes
that can hold `items` items.

`items` is a non-negative integer and `capacity` is a positive integer. The
result is an integer, and it must be exact even when the arguments have
thirty digits. Use integer arithmetic only.

**Restrictions**

- Do not use the `/` operator.
- Do not use `math`.

```python
def boxes_needed(items, capacity):
    """Return the smallest number of boxes of the given capacity for the items.

    >>> boxes_needed(10, 5)
    2
    >>> boxes_needed(11, 5)
    3
    >>> boxes_needed(0, 5)
    0
    """
    "*** YOUR CODE HERE ***"
```

---

## P15. Add Seconds to a Clock Time

*Challenging · about 30 minutes · [`p15_add_seconds.py`](p15_add_seconds.py)*

A 24-hour clock time is written as one integer `hhmmss`: 23:59:59 is 235959,
00:07:30 is 730, and midnight is 0.

Write a function `add_seconds(time, delta)` that returns the clock time
`delta` seconds after `time`, in the same form. The clock starts again at
midnight after 23:59:59.

`time` is a valid clock time in this form and `delta` is a non-negative
integer, which may be longer than a day.

Plan before you write. One way: turn the clock time into a number of seconds
since midnight, add, bring the result back into one day, and turn it into a
clock time again. Each of these steps deserves a function of its own.

**Restrictions**

- Do not use `str`.

```python
# Define your helper functions here.


def add_seconds(time, delta):
    """Return the clock time hhmmss that is delta seconds after time.

    >>> add_seconds(120000, 60)
    120100
    >>> add_seconds(95959, 1)
    100000
    >>> add_seconds(235959, 1)
    0
    """
    "*** YOUR CODE HERE ***"
```

---

## P16. Check Digit

*Challenging · about 30 minutes · [`p16_check_digit.py`](p16_check_digit.py)*

A product code has six digits. To catch typing mistakes, a seventh digit, the
check digit, is computed from the six and printed after them.

Write the code with six digits, adding zeros on the left if it is shorter.
Let s be three times the sum of the first, third, and fifth digits, plus the
sum of the second, fourth, and sixth digits. The check digit is the smallest
non-negative integer that makes s plus the check digit a multiple of 10.

For the code 123456, s = 3 * (1 + 3 + 5) + (2 + 4 + 6) = 39, so the check
digit is 1.

Define two functions.

- `digit(n, k)` returns the digit of the non-negative integer `n` that stands
  `k` places from the right end. `digit(n, 0)` is the ones digit. A place
  beyond the left end of the number holds 0.
- `check_digit(code)` returns the check digit of `code`, an integer with
  0 <= code <= 999999. It must use `digit`.

**Restrictions**

- Your solution must use `digit`.
- Do not use `str`.

```python
def digit(n, k):
    """Return the digit of n that stands k places from the right end.

    >>> digit(2027, 0)
    7
    >>> digit(2027, 3)
    2
    >>> digit(2027, 5)
    0
    """
    "*** YOUR CODE HERE ***"


def check_digit(code):
    """Return the check digit of a six-digit product code.

    >>> check_digit(123456)
    1
    >>> check_digit(17)
    0
    """
    "*** YOUR CODE HERE ***"
```

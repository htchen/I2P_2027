# Week 2 Practice — Conditional Computation

21 ungraded problems. Work on as many as you can; the examinations use problems of the same style and the same four levels.

## How to work on a problem

1. Open the starter file and read the statement at the top.
2. Replace `"*** YOUR CODE HERE ***"` with your own code. Use only the Python features introduced in the lectures so far.
3. Run the examples in the docstrings:

   ```sh
   python3 -m doctest p01_even_predicate.py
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
| 1 | [Even Predicate](#p01-even-predicate) | Fundamental | 5 | [`p01_even_predicate.py`](p01_even_predicate.py) |
| 2 | [Larger of Two](#p02-larger-of-two) | Fundamental | 5 | [`p02_larger_of_two.py`](p02_larger_of_two.py) |
| 3 | [Sign](#p03-sign) | Fundamental | 6 | [`p03_sign.py`](p03_sign.py) |
| 4 | [In Range](#p04-in-range) | Fundamental | 6 | [`p04_in_range.py`](p04_in_range.py) |
| 5 | [Fix the Grade Function](#p05-fix-the-grade-function) | Fundamental | 8 | [`p05_fix_the_grade_function.py`](p05_fix_the_grade_function.py) |
| 6 | [Leap Year](#p06-leap-year) | Standard | 10 | [`p06_leap_year.py`](p06_leap_year.py) |
| 7 | [Triangle Type](#p07-triangle-type) | Standard | 12 | [`p07_triangle_type.py`](p07_triangle_type.py) |
| 8 | [Guarded Ratio](#p08-guarded-ratio) | Standard | 10 | [`p08_guarded_ratio.py`](p08_guarded_ratio.py) |
| 9 | [Days in a Month](#p09-days-in-a-month) | Standard | 12 | [`p09_days_in_a_month.py`](p09_days_in_a_month.py) |
| 10 | [Find and Fix: Middle of Three](#p10-find-and-fix-middle-of-three) | Standard | 12 | [`p10_find_and_fix_middle_of_three.py`](p10_find_and_fix_middle_of_three.py) |
| 11 | [Overlapping Intervals](#p11-overlapping-intervals) | Intermediate | 20 | [`p11_overlapping_intervals.py`](p11_overlapping_intervals.py) |
| 12 | [Logic Without `if`](#p12-logic-without-if) | Intermediate | 20 | [`p12_logic_without_if.py`](p12_logic_without_if.py) |
| 13 | [Compare Fractions](#p13-compare-fractions) | Intermediate | 20 | [`p13_compare_fractions.py`](p13_compare_fractions.py) |
| 14 | [Taxi Fare](#p14-taxi-fare) | Intermediate | 20 | [`p14_taxi_fare.py`](p14_taxi_fare.py) |
| 15 | [Next Day](#p15-next-day) | Challenging | 30 | [`p15_next_day.py`](p15_next_day.py) |
| 16 | [Number of Solutions](#p16-number-of-solutions) | Challenging | 30 | [`p16_number_of_solutions.py`](p16_number_of_solutions.py) |
| 17 | [Mock Exam, Problem 1: The Surface of a Box](#p17-mock-exam-problem-1-the-surface-of-a-box) | Fundamental | 10 | [`p17_mock_exam_problem_1_the_surface_of_a_box.py`](p17_mock_exam_problem_1_the_surface_of_a_box.py) |
| 18 | [Mock Exam, Problem 2: Which Time Is Earlier?](#p18-mock-exam-problem-2-which-time-is-earlier) | Standard | 15 | [`p18_mock_exam_problem_2_which_time_is_earlier.py`](p18_mock_exam_problem_2_which_time_is_earlier.py) |
| 19 | [Mock Exam, Problem 3: The Order of Three Digits](#p19-mock-exam-problem-3-the-order-of-three-digits) | Intermediate | 25 | [`p19_mock_exam_problem_3_the_order_of_three_digits.py`](p19_mock_exam_problem_3_the_order_of_three_digits.py) |
| 20 | [Mock Exam, Problem 4: Two Circles](#p20-mock-exam-problem-4-two-circles) | Challenging | 30 | [`p20_mock_exam_problem_4_two_circles.py`](p20_mock_exam_problem_4_two_circles.py) |
| 21 | [Write the Tests: The 12-Hour Clock](#p21-write-the-tests-the-12-hour-clock) | Standard | 12 | [`p21_write_the_tests_the_12_hour_clock.py`](p21_write_the_tests_the_12_hour_clock.py) |

---

## P01. Even Predicate

*Fundamental · about 5 minutes · [`p01_even_predicate.py`](p01_even_predicate.py)*

Write a predicate `is_even(n)` that returns `True` if the integer `n` is
even and `False` if it is odd.

`n` may be positive, zero, or negative. The result must be a boolean value,
not a number.

**Restrictions**

- Do not use `if` statements or conditional expressions.

```python
def is_even(n):
    """Return whether the integer n is even.

    >>> is_even(4)
    True
    >>> is_even(7)
    False
    >>> is_even(0)
    True
    """
    "*** YOUR CODE HERE ***"
```

---

## P02. Larger of Two

*Fundamental · about 5 minutes · [`p02_larger_of_two.py`](p02_larger_of_two.py)*

Write a function `larger(a, b)` that returns the larger of the two numbers
`a` and `b`. If the two are equal, it returns that common value.

The arguments may be any numbers.

**Restrictions**

- Do not use `max`.
- Do not use `min`.
- Do not use `sorted`.

```python
def larger(a, b):
    """Return the larger of a and b.

    >>> larger(3, 5)
    5
    >>> larger(5, 3)
    5
    >>> larger(4, 4)
    4
    """
    "*** YOUR CODE HERE ***"
```

---

## P03. Sign

*Fundamental · about 6 minutes · [`p03_sign.py`](p03_sign.py)*

Write a function `sign(x)` that returns the sign of the number `x` as an
integer: `1` if `x` is positive, `-1` if `x` is negative, and `0` if `x` is
zero.

`x` may be an integer or a float. The result is always one of the three
integers.

```python
def sign(x):
    """Return 1, -1, or 0 according to the sign of x.

    >>> sign(5)
    1
    >>> sign(-2.5)
    -1
    >>> sign(0)
    0
    """
    "*** YOUR CODE HERE ***"
```

---

## P04. In Range

*Fundamental · about 6 minutes · [`p04_in_range.py`](p04_in_range.py)*

Write a predicate `in_range(x, low, high)` that returns `True` if the number
`x` lies between `low` and `high`, and `False` otherwise. Both ends belong to
the range: `in_range(1, 1, 10)` and `in_range(10, 1, 10)` are true.

The arguments are numbers, and `low` is not larger than `high`.

**Restrictions**

- Do not use `if` statements or conditional expressions.

```python
def in_range(x, low, high):
    """Return whether x is at least low and at most high.

    >>> in_range(5, 1, 10)
    True
    >>> in_range(11, 1, 10)
    False
    >>> in_range(10, 1, 10)
    True
    """
    "*** YOUR CODE HERE ***"
```

---

## P05. Fix the Grade Function

*Fundamental · about 8 minutes · [`p05_fix_the_grade_function.py`](p05_fix_the_grade_function.py)*

The function `letter_grade(score)` should turn an examination score into a
letter grade:

| Score | Grade |
|---|---|
| 90 or more | `"A"` |
| 80 to 89 | `"B"` |
| 70 to 79 | `"C"` |
| 60 to 69 | `"D"` |
| below 60 | `"F"` |

`score` is an integer from 0 to 100. The function in the file returns `"D"`
for a score of 95. Find the bug and repair it.

```python
def letter_grade(score):
    """Return the letter grade for an examination score from 0 to 100.

    >>> letter_grade(95)
    'A'
    >>> letter_grade(72)
    'C'
    >>> letter_grade(30)
    'F'
    """
    if score >= 60:
        return "D"
    elif score >= 70:
        return "C"
    elif score >= 80:
        return "B"
    elif score >= 90:
        return "A"
    else:
        return "F"
```

---

## P06. Leap Year

*Standard · about 10 minutes · [`p06_leap_year.py`](p06_leap_year.py)*

In the Gregorian calendar a year is a leap year if it is divisible by 4,
with one exception: a year divisible by 100 is a leap year only if it is
also divisible by 400. So 2028 and 2000 are leap years, and 2027 and 1900
are not.

Write a predicate `is_leap_year(year)` that returns `True` if `year` is a
leap year and `False` otherwise. `year` is a positive integer.

**Restrictions**

- Do not use `if` statements or conditional expressions.

```python
def is_leap_year(year):
    """Return whether year is a leap year in the Gregorian calendar.

    >>> is_leap_year(2028)
    True
    >>> is_leap_year(2027)
    False
    >>> is_leap_year(1900)
    False
    >>> is_leap_year(2000)
    True
    """
    "*** YOUR CODE HERE ***"
```

---

## P07. Triangle Type

*Standard · about 12 minutes · [`p07_triangle_type.py`](p07_triangle_type.py)*

Three positive integers `a`, `b`, and `c` are the lengths of three sticks.
Write a function `triangle_type(a, b, c)` that returns one of four strings:

- `"not a triangle"` if the sticks cannot be the sides of a triangle. That
  is the case when one length is greater than or equal to the sum of the
  other two.
- `"equilateral"` if they form a triangle with three equal sides.
- `"isosceles"` if they form a triangle with exactly two equal sides.
- `"scalene"` if they form a triangle with three different sides.

```python
def triangle_type(a, b, c):
    """Return the type of the triangle with side lengths a, b, and c.

    >>> triangle_type(3, 3, 3)
    'equilateral'
    >>> triangle_type(5, 5, 8)
    'isosceles'
    >>> triangle_type(3, 4, 5)
    'scalene'
    >>> triangle_type(1, 1, 5)
    'not a triangle'
    """
    "*** YOUR CODE HERE ***"
```

---

## P08. Guarded Ratio

*Standard · about 10 minutes · [`p08_guarded_ratio.py`](p08_guarded_ratio.py)*

Write a predicate `ratio_exceeds(a, b, limit)` that returns `True` if the
ratio `a / b` is greater than `limit`, and `False` otherwise.

The arguments are numbers. When `b` is zero there is no ratio: the function
then returns `False`, and it must not stop with an error.

**Restrictions**

- Do not use `if` statements or conditional expressions.

```python
def ratio_exceeds(a, b, limit):
    """Return whether a / b is greater than limit; False if b is zero.

    >>> ratio_exceeds(10, 2, 4)
    True
    >>> ratio_exceeds(10, 2, 5)
    False
    >>> ratio_exceeds(10, 0, 5)
    False
    """
    "*** YOUR CODE HERE ***"
```

---

## P09. Days in a Month

*Standard · about 12 minutes · [`p09_days_in_a_month.py`](p09_days_in_a_month.py)*

Define two functions.

- `is_leap_year(year)` returns `True` if `year` is a leap year and `False`
  otherwise. A year is a leap year if it is divisible by 4, except that a
  year divisible by 100 is a leap year only if it is also divisible by 400.
- `days_in_month(year, month)` returns the number of days of the given month
  in the given year. It must call `is_leap_year`.

`year` is a positive integer, and `month` is an integer from 1 (January) to
12 (December). April, June, September, and November have 30 days. February
has 28 days, or 29 in a leap year. Every other month has 31 days.

**Restrictions**

- Your solution must use `is_leap_year`.

```python
def is_leap_year(year):
    """Return whether year is a leap year in the Gregorian calendar.

    >>> is_leap_year(2028)
    True
    >>> is_leap_year(1900)
    False
    """
    "*** YOUR CODE HERE ***"


def days_in_month(year, month):
    """Return the number of days of the given month in the given year.

    >>> days_in_month(2027, 1)
    31
    >>> days_in_month(2027, 4)
    30
    >>> days_in_month(2027, 2)
    28
    >>> days_in_month(2028, 2)
    29
    """
    "*** YOUR CODE HERE ***"
```

---

## P10. Find and Fix: Middle of Three

*Standard · about 12 minutes · [`p10_find_and_fix_middle_of_three.py`](p10_find_and_fix_middle_of_three.py)*

The middle of three numbers is the one that comes second when the three are
arranged from smallest to largest. The middle of 7, 2, 5 is 5, and the
middle of 4, 9, 4 is 4. This function is supposed to return the middle of
its arguments, but it has a bug:

```python
def middle(a, b, c):
    if a < b < c or c < b < a:
        return b
    elif b < a < c or c < a < b:
        return a
    else:
        return c
```

Do two things.

1. Bind the names `a`, `b`, and `c` to three numbers for which
   `middle(a, b, c)` returns a wrong result. The function is right for most
   arguments, so choose with care.
2. Write `fixed_middle(a, b, c)`, which returns the middle of any three
   numbers.

```python
a = 1
b = 2
c = 3


def fixed_middle(a, b, c):
    """Return the middle of the three numbers a, b, and c.

    >>> fixed_middle(7, 2, 5)
    5
    >>> fixed_middle(4, 9, 4)
    4
    >>> fixed_middle(1, 2, 3)
    2
    """
    "*** YOUR CODE HERE ***"
```

---

## P11. Overlapping Intervals

*Intermediate · about 20 minutes · [`p11_overlapping_intervals.py`](p11_overlapping_intervals.py)*

The interval from `a` to `b` consists of every number `x` with
`a <= x <= b`, so both ends belong to it. Two intervals overlap if at least
one number belongs to both of them.

Define two functions. Each takes the ends of two intervals: the first runs
from `a1` to `b1`, the second from `a2` to `b2`.

- `overlaps(a1, b1, a2, b2)` returns `True` if the two intervals overlap and
  `False` otherwise.
- `overlap_length(a1, b1, a2, b2)` returns the length of the part that
  belongs to both intervals. The length is 0 if the intervals do not overlap
  or have only one number in common.

All four arguments are integers, with `a1 <= b1` and `a2 <= b2`. The two
intervals may be given in either order, and an interval may be a single
number.

```python
def overlaps(a1, b1, a2, b2):
    """Return whether the intervals a1..b1 and a2..b2 have a number in common.

    >>> overlaps(1, 5, 3, 8)
    True
    >>> overlaps(1, 2, 5, 8)
    False
    >>> overlaps(1, 3, 3, 5)
    True
    """
    "*** YOUR CODE HERE ***"


def overlap_length(a1, b1, a2, b2):
    """Return the length of the common part of the intervals a1..b1 and a2..b2.

    >>> overlap_length(1, 5, 3, 8)
    2
    >>> overlap_length(1, 2, 5, 8)
    0
    >>> overlap_length(1, 3, 3, 5)
    0
    """
    "*** YOUR CODE HERE ***"
```

---

## P12. Logic Without `if`

*Intermediate · about 20 minutes · [`p12_logic_without_if.py`](p12_logic_without_if.py)*

Define two predicates on boolean values.

- `xor(a, b)`, "exclusive or", returns `True` if exactly one of `a` and `b`
  is `True`, and `False` otherwise.
- `majority(a, b, c)` returns `True` if at least two of `a`, `b`, and `c`
  are `True`, and `False` otherwise.

Every argument is `True` or `False`.

**Restrictions**

- Combine values only with `and`, `or`, and `not`: no `if`, no comparison operators, and no arithmetic.

```python
def xor(a, b):
    """Return whether exactly one of the booleans a and b is True.

    >>> xor(True, False)
    True
    >>> xor(True, True)
    False
    >>> xor(False, False)
    False
    """
    "*** YOUR CODE HERE ***"


def majority(a, b, c):
    """Return whether at least two of the booleans a, b, and c are True.

    >>> majority(True, True, False)
    True
    >>> majority(False, True, False)
    False
    """
    "*** YOUR CODE HERE ***"
```

---

## P13. Compare Fractions

*Intermediate · about 20 minutes · [`p13_compare_fractions.py`](p13_compare_fractions.py)*

Write a function `compare_fractions(a, b, c, d)` that compares the fraction
a/b with the fraction c/d. It returns

- `-1` if a/b is smaller than c/d,
- `0` if the two fractions are equal,
- `1` if a/b is larger than c/d.

All four arguments are integers, and the denominators `b` and `d` are
positive. The result must be exact even when the arguments have thirty
digits, so compare with integer arithmetic only.

**Restrictions**

- Do not use the `/` operator.

```python
def compare_fractions(a, b, c, d):
    """Return -1, 0, or 1 as a/b is smaller than, equal to, or larger than c/d.

    >>> compare_fractions(1, 2, 3, 4)
    -1
    >>> compare_fractions(2, 4, 1, 2)
    0
    >>> compare_fractions(3, 4, 2, 3)
    1
    """
    "*** YOUR CODE HERE ***"
```

---

## P14. Taxi Fare

*Intermediate · about 20 minutes · [`p14_taxi_fare.py`](p14_taxi_fare.py)*

A taxi fare depends on the length of the trip in metres and on the time of
day.

- The first 1000 metres, or any part of them, cost 70.
- The rest of the trip is charged in units of 250 metres, at 5 for each
  unit. A unit that has been started is charged in full: a trip of 1001
  metres and a trip of 1250 metres both cost 75, and a trip of 1251 metres
  costs 80.
- At night, 20 is added to the fare.

Write a function `taxi_fare(distance, at_night)` that returns the fare, an
integer. `distance` is a positive integer, and `at_night` is `True` or
`False`.

**Restrictions**

- Do not use the `/` operator.

```python
def taxi_fare(distance, at_night):
    """Return the fare for a trip of the given length in metres.

    >>> taxi_fare(800, False)
    70
    >>> taxi_fare(1250, False)
    75
    >>> taxi_fare(3000, False)
    110
    >>> taxi_fare(3000, True)
    130
    """
    "*** YOUR CODE HERE ***"
```

---

## P15. Next Day

*Challenging · about 30 minutes · [`p15_next_day.py`](p15_next_day.py)*

A calendar date is written as one integer `yyyymmdd`: 14 March 2027 is
20270314. Write a function `next_day(date)` that returns the date of the
following day, in the same form.

`date` is a valid date of the Gregorian calendar. April, June, September,
and November have 30 days. February has 28 days, or 29 in a leap year. Every
other month has 31 days. A year is a leap year if it is divisible by 4,
except that a year divisible by 100 is a leap year only if it is also
divisible by 400.

The year is 1 or more and may have more than four digits: 123450101 is
1 January of the year 12345.

Plan before you write. Small helper functions and predicates, each with one
job, keep the case analysis readable.

**Restrictions**

- Do not use `str`.
- Do not use `datetime`.
- Do not use `calendar`.

```python
# Define your helper functions here.


def next_day(date):
    """Return the day after date; both are integers of the form yyyymmdd.

    >>> next_day(20270314)
    20270315
    >>> next_day(20270131)
    20270201
    >>> next_day(20271231)
    20280101
    >>> next_day(20280228)
    20280229
    """
    "*** YOUR CODE HERE ***"
```

---

## P16. Number of Solutions

*Challenging · about 30 minutes · [`p16_number_of_solutions.py`](p16_number_of_solutions.py)*

Write a function `count_solutions(a, b, c)` that returns how many different
real numbers x satisfy the equation

    a * x * x + b * x + c = 0

The coefficients `a`, `b`, and `c` are integers. Each of them may be
positive, negative, or zero. If every real number satisfies the equation,
return `-1`.

The result must be exact for coefficients of any size, so use integer
arithmetic only.

```python
def count_solutions(a, b, c):
    """Return the number of real solutions of a*x*x + b*x + c = 0; -1 if all x.

    >>> count_solutions(1, -3, 2)
    2
    >>> count_solutions(1, 2, 1)
    1
    >>> count_solutions(1, 0, 1)
    0
    """
    "*** YOUR CODE HERE ***"
```

---

## P17. Mock Exam, Problem 1: The Surface of a Box

*Fundamental · about 10 minutes · [`p17_mock_exam_problem_1_the_surface_of_a_box.py`](p17_mock_exam_problem_1_the_surface_of_a_box.py)*

A box has a width, a height, and a depth. Its surface is made of six
rectangles, two of each kind: width by height, width by depth, and height
by depth.

Define two functions.

- `rectangle_area(a, b)` returns the area of a rectangle with the sides `a`
  and `b`.
- `box_surface(width, height, depth)` returns the area of the whole surface
  of the box. It must call `rectangle_area`.

The arguments are non-negative numbers.

**Restrictions**

- Your solution must use `rectangle_area`.

```python
def rectangle_area(a, b):
    """Return the area of a rectangle with the sides a and b.

    >>> rectangle_area(3, 4)
    12
    """
    "*** YOUR CODE HERE ***"


def box_surface(width, height, depth):
    """Return the area of the surface of a box.

    >>> box_surface(1, 2, 3)
    22
    >>> box_surface(2, 2, 2)
    24
    """
    "*** YOUR CODE HERE ***"
```

---

## P18. Mock Exam, Problem 2: Which Time Is Earlier?

*Standard · about 15 minutes · [`p18_mock_exam_problem_2_which_time_is_earlier.py`](p18_mock_exam_problem_2_which_time_is_earlier.py)*

A time of day is given by two integers: the hour, from 0 to 23, and the
minute, from 0 to 59.

Write a predicate `is_earlier(hour1, minute1, hour2, minute2)`. It returns
`True` if the first time is earlier in the day than the second time, and
`False` otherwise. A time is not earlier than itself.

**Restrictions**

- Do not use `if` statements or conditional expressions.

```python
def is_earlier(hour1, minute1, hour2, minute2):
    """Return whether the time hour1:minute1 is earlier than hour2:minute2.

    >>> is_earlier(9, 30, 14, 5)
    True
    >>> is_earlier(14, 5, 9, 30)
    False
    >>> is_earlier(9, 30, 9, 45)
    True
    >>> is_earlier(9, 30, 9, 30)
    False
    """
    "*** YOUR CODE HERE ***"
```

---

## P19. Mock Exam, Problem 3: The Order of Three Digits

*Intermediate · about 25 minutes · [`p19_mock_exam_problem_3_the_order_of_three_digits.py`](p19_mock_exam_problem_3_the_order_of_three_digits.py)*

`n` is an integer from 100 to 999, so it has three digits. Write a function
`digit_order(n)` that returns one of three strings:

- `"increasing"` if every digit is larger than the digit to its left, as in
  159;
- `"decreasing"` if every digit is smaller than the digit to its left, as
  in 720;
- `"neither"` in every other case, as in 585 and in 447.

Plan before you write. Small helper functions, each with one job, keep
`digit_order` readable.

**Restrictions**

- Do not use `str`.

```python
# Define your helper functions here.


def digit_order(n):
    """Return "increasing", "decreasing", or "neither" for the three digits of n.

    >>> digit_order(159)
    'increasing'
    >>> digit_order(720)
    'decreasing'
    >>> digit_order(585)
    'neither'
    """
    "*** YOUR CODE HERE ***"
```

---

## P20. Mock Exam, Problem 4: Two Circles

*Challenging · about 30 minutes · [`p20_mock_exam_problem_4_two_circles.py`](p20_mock_exam_problem_4_two_circles.py)*

A circle is given by three integers: the coordinates `x` and `y` of its
centre, and its radius `r`, which is positive.

Write a function `common_points(x1, y1, r1, x2, y2, r2)` that returns the
number of points that lie on both circles.

If the two circles are the same circle, every point of one lies on the
other, and the function returns `-1`. For two different circles, let d be
the distance between the two centres:

- if d is equal to the sum of the radii, or to the difference of the radii,
  the circles touch: the result is 1;
- if d is smaller than the sum of the radii and larger than their
  difference, the circles cross: the result is 2;
- in every other case the circles have no common point: the result is 0.

The difference of the radii is the larger radius minus the smaller one.
The square of d is the sum of the squares of `x2 - x1` and `y2 - y1`.

The result must be exact for coordinates of any size. So use integer
arithmetic only: compare squares, and do not take a square root.

Plan before you write.

**Restrictions**

- Do not use `sqrt`.
- Do not use `hypot`.
- Do not use `dist`.

```python
# Define your helper functions here.


def common_points(x1, y1, r1, x2, y2, r2):
    """Return how many points two circles have in common; -1 for the same circle.

    >>> common_points(0, 0, 5, 8, 0, 5)
    2
    >>> common_points(0, 0, 2, 4, 0, 2)
    1
    >>> common_points(0, 0, 1, 5, 0, 1)
    0
    >>> common_points(0, 0, 3, 0, 0, 3)
    -1
    """
    "*** YOUR CODE HERE ***"
```

---

## P21. Write the Tests: The 12-Hour Clock

*Standard · about 12 minutes · [`p21_write_the_tests_the_12_hour_clock.py`](p21_write_the_tests_the_12_hour_clock.py)*

A 24-hour clock numbers the hours of a day from 0 to 23. A 12-hour clock
shows 12 for the hour 0 (midnight) and for the hour 12 (noon). It shows 1
to 11 for the hours 1 to 11, and 1 to 11 again for the hours 13 to 23.

Somebody has written a function `to_12_hour(hour)`. It takes an integer
from 0 to 23 and should return the number that the 12-hour clock shows.
You do not see this function, and you do not write it. You write the tests
that decide whether it is right.

One test is one call of the given function `expect`. The call
`expect(9, 9)` says: "for the hour 9, the right result is 9". Write your
tests in the body of `my_tests`, at most 8 of them.

The hidden tests try your tests on several versions of `to_12_hour`. All
of them are wrong: each returns a wrong result for at least one hour. Your
tests *catch* a wrong version if one of them asks for an hour at which the
version is wrong. You earn points for every wrong version that your tests
catch.

So do not ask which hours are typical. Ask where somebody who writes this
function could make a mistake, and put your tests there.

- The first argument of `expect` is an integer from 0 to 23, and the
  second is the right result for that hour. A test that expects a wrong
  result catches nothing and costs points: it would reject a function
  that is right.
- Only your first 8 tests count. Of two tests for the same hour, only the
  first counts.

```python
def expect(hour, result):
    """Say that to_12_hour(hour) should return result. (Given.)

    Here the function only displays the test. The hidden tests replace it
    by a function that collects your tests.

    >>> expect(9, 9)
    hour 9 should give 9
    >>> expect(5, 5)
    hour 5 should give 5
    """
    print("hour", hour, "should give", result)


def my_tests():
    """Test to_12_hour: call expect once for each test, at most 8 times."""
    "*** YOUR CODE HERE ***"
```

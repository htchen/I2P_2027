# Week 6 Practice — Data Abstraction

18 ungraded problems. Work on as many as you can; the examinations use problems of the same style and the same four levels.

## How to work on a problem

1. Open the starter file and read the statement at the top.
2. Replace `"*** YOUR CODE HERE ***"` with your own code. Use only the Python features introduced in the lectures so far.
3. Run the examples in the docstrings:

   ```sh
   python3 -m doctest p01_parts_of_a_pair.py
   ```

   No output means that every example passed. Add `-v` to see each example.

Some starter files import from [`sicp.py`](sicp.py), the small library of the course. The file is in this folder; keep it next to the starter files.

The examples are only examples. The online judge runs more tests in four groups: basic inputs, general cases, edge cases, and advanced cases (larger inputs or efficiency).

Three rules hold for every problem, here and in the examinations:

- A function *returns* its result. It prints nothing, unless the problem asks for output.
- The type of a result matters: `4` and `4.0` are different results.
- **Restrictions** are part of the problem. A solution that breaks one receives no credit, even if its results are correct.

## Problems

| # | Problem | Level | Minutes | File |
|---|---------|-------|---------|------|
| 1 | [The Parts of a Pair](#p01-the-parts-of-a-pair) | Fundamental | 6 | [`p01_parts_of_a_pair.py`](p01_parts_of_a_pair.py) |
| 2 | [Vectors in the Plane](#p02-vectors-in-the-plane) | Fundamental | 8 | [`p02_vectors_in_the_plane.py`](p02_vectors_in_the_plane.py) |
| 3 | [Above the Barrier](#p03-above-the-barrier) | Fundamental | 8 | [`p03_above_the_barrier.py`](p03_above_the_barrier.py) |
| 4 | [Durations](#p04-durations) | Fundamental | 10 | [`p04_durations.py`](p04_durations.py) |
| 5 | [Fix the Subtraction](#p05-fix-the-subtraction) | Fundamental | 6 | [`p05_fix_the_subtraction.py`](p05_fix_the_subtraction.py) |
| 6 | [Mixed Numbers](#p06-mixed-numbers) | Standard | 12 | [`p06_mixed_numbers.py`](p06_mixed_numbers.py) |
| 7 | [Triangles](#p07-triangles) | Standard | 15 | [`p07_triangles.py`](p07_triangles.py) |
| 8 | [Rectangles in Two Representations](#p08-rectangles-in-two-representations) | Standard | 15 | [`p08_rectangles_in_two_representations.py`](p08_rectangles_in_two_representations.py) |
| 9 | [A Triple Made of Functions](#p09-a-triple-made-of-functions) | Standard | 12 | [`p09_a_triple_made_of_functions.py`](p09_a_triple_made_of_functions.py) |
| 10 | [Find and Fix: Equal Fractions](#p10-find-and-fix-equal-fractions) | Standard | 12 | [`p10_find_and_fix_equal_fractions.py`](p10_find_and_fix_equal_fractions.py) |
| 11 | [Intervals with Exact Bounds](#p11-intervals-with-exact-bounds) | Intermediate | 22 | [`p11_intervals_with_exact_bounds.py`](p11_intervals_with_exact_bounds.py) |
| 12 | [A Pair in One Number](#p12-a-pair-in-one-number) | Intermediate | 20 | [`p12_a_pair_in_one_number.py`](p12_a_pair_in_one_number.py) |
| 13 | [Egyptian Fractions](#p13-egyptian-fractions) | Intermediate | 25 | [`p13_egyptian_fractions.py`](p13_egyptian_fractions.py) |
| 14 | [Days between Dates](#p14-days-between-dates) | Intermediate | 25 | [`p14_days_between_dates.py`](p14_days_between_dates.py) |
| 15 | [The Closest Fraction](#p15-the-closest-fraction) | Challenging | 30 | [`p15_the_closest_fraction.py`](p15_the_closest_fraction.py) |
| 16 | [Powers of Anything](#p16-powers-of-anything) | Challenging | 30 | [`p16_powers_of_anything.py`](p16_powers_of_anything.py) |
| 17 | [Write the Tests: Minutes before a Time of Day](#p17-write-the-tests-minutes-before-a-time-of-day) | Standard | 15 | [`p17_write_the_tests_minutes_before_a_time_of_day.py`](p17_write_the_tests_minutes_before_a_time_of_day.py) |
| 18 | [Read and Rewrite: The Segment Puzzle](#p18-read-and-rewrite-the-segment-puzzle) | Intermediate | 20 | [`p18_read_and_rewrite_the_segment_puzzle.py`](p18_read_and_rewrite_the_segment_puzzle.py) |

---

## P01. The Parts of a Pair

*Fundamental · about 6 minutes · [`p01_parts_of_a_pair.py`](p01_parts_of_a_pair.py)*

Write two functions that take pairs apart and build new pairs. Use `pair`,
`first`, and `rest` from the module `sicp`.

- `swap(p)` returns a pair with the two parts of the pair `p` in the other
  order: the rest of `p` becomes the first part, and the first part of `p`
  becomes the rest. A part of `p` may be any value, also a pair; `swap` does
  not look inside the parts.
- `add_pairs(p, q)` takes two pairs whose parts are numbers. It returns the
  pair whose first part is the sum of the two first parts and whose rest is
  the sum of the two rests.

```python
from sicp import pair, first, rest


def swap(p):
    """Return a pair with the two parts of the pair p in the other order.

    >>> swap(pair(1, 2))
    pair(2, 1)
    >>> swap(pair(pair(1, 2), 3))
    pair(3, pair(1, 2))
    """
    "*** YOUR CODE HERE ***"


def add_pairs(p, q):
    """Return the pair of first(p) + first(q) and rest(p) + rest(q).

    >>> add_pairs(pair(1, 2), pair(10, 20))
    pair(11, 22)
    >>> add_pairs(pair(0.5, -1), pair(0.5, 1))
    pair(1.0, 0)
    """
    "*** YOUR CODE HERE ***"
```

---

## P02. Vectors in the Plane

*Fundamental · about 8 minutes · [`p02_vectors_in_the_plane.py`](p02_vectors_in_the_plane.py)*

A vector in the plane has two coordinates, `x` and `y`. Define a data type
for vectors: a constructor, two selectors, and three operations.

- `make_vect(x, y)` returns the vector with the coordinates `x` and `y`.
- `x_vect(v)` and `y_vect(v)` return the coordinates of the vector `v`.
- `add_vect(v, w)` returns the sum of two vectors: its coordinates are the
  sums of the coordinates.
- `sub_vect(v, w)` returns the difference `v` - `w`.
- `scale_vect(k, v)` returns the vector `v` with both coordinates multiplied
  by the number `k`.

The three operations must work above the abstraction barrier: they use
`make_vect`, `x_vect`, and `y_vect`, and they do not know how a vector is
stored. Some of the hidden tests replace your constructor and selectors by
functions that store a vector in another way, and then call your three
operations.

**Restrictions**

- Respect the abstraction barrier: only `make_vect`, `x_vect`, and `y_vect` may use `pair`, `first`, or `rest`.

```python
from sicp import pair, first, rest


def make_vect(x, y):
    """Return the vector with the coordinates x and y.

    >>> v = make_vect(3, 4)
    >>> x_vect(v)
    3
    >>> y_vect(v)
    4
    """
    "*** YOUR CODE HERE ***"


def x_vect(v):
    """Return the x coordinate of the vector v."""
    "*** YOUR CODE HERE ***"


def y_vect(v):
    """Return the y coordinate of the vector v."""
    "*** YOUR CODE HERE ***"


def add_vect(v, w):
    """Return the sum of the vectors v and w.

    >>> s = add_vect(make_vect(1, 2), make_vect(10, 20))
    >>> x_vect(s)
    11
    >>> y_vect(s)
    22
    """
    "*** YOUR CODE HERE ***"


def sub_vect(v, w):
    """Return the difference v - w of the vectors v and w.

    >>> d = sub_vect(make_vect(1, 2), make_vect(10, 30))
    >>> x_vect(d)
    -9
    >>> y_vect(d)
    -28
    """
    "*** YOUR CODE HERE ***"


def scale_vect(k, v):
    """Return the vector v with both coordinates multiplied by the number k.

    >>> t = scale_vect(3, make_vect(1, -2))
    >>> x_vect(t)
    3
    >>> y_vect(t)
    -6
    """
    "*** YOUR CODE HERE ***"
```

---

## P03. Above the Barrier

*Fundamental · about 8 minutes · [`p03_above_the_barrier.py`](p03_above_the_barrier.py)*

The rational numbers of the lecture are given below: `make_rat(n, d)` builds
the rational number `n`/`d`, and `numer` and `denom` return its numerator
and its denominator, in lowest terms and with a positive denominator. The
operations `add_rat` and `mul_rat` are given as well.

Write three more operations. They must work above the abstraction barrier:
with the given functions, and without `pair`, `first`, or `rest`.

- `rat_from_int(n)` returns the rational number that equals the integer `n`.
- `abs_rat(x)` returns the absolute value of the rational number `x`.
- `average_rat(x, y)` returns the rational number that lies halfway between
  the rational numbers `x` and `y`.

Some of the hidden tests replace `make_rat`, `numer`, and `denom` by
functions that store a rational number in another way, and then call your
three functions.

**Restrictions**

- Respect the abstraction barrier: only `make_rat`, `numer`, and `denom` may use `pair`, `first`, or `rest`.

```python
from sicp import pair, first, rest


def gcd(a, b):
    """Return the greatest common divisor of the non-negative integers a and b."""
    while b != 0:
        a, b = b, a % b
    return a


def make_rat(n, d):
    """Return the rational number n/d, for integers n and d with d not 0."""
    assert d != 0, "the denominator of a rational number cannot be 0"
    g = gcd(abs(n), abs(d))
    if d < 0:
        g = -g
    return pair(n // g, d // g)


def numer(x):
    """Return the numerator of the rational number x."""
    return first(x)


def denom(x):
    """Return the denominator of the rational number x; it is positive."""
    return rest(x)


def add_rat(x, y):
    """Return the sum of the rational numbers x and y."""
    return make_rat(numer(x) * denom(y) + numer(y) * denom(x),
                    denom(x) * denom(y))


def mul_rat(x, y):
    """Return the product of the rational numbers x and y."""
    return make_rat(numer(x) * numer(y), denom(x) * denom(y))


def rat_from_int(n):
    """Return the rational number that equals the integer n.

    >>> seven = rat_from_int(7)
    >>> numer(seven)
    7
    >>> denom(seven)
    1
    """
    "*** YOUR CODE HERE ***"


def abs_rat(x):
    """Return the absolute value of the rational number x.

    >>> a = abs_rat(make_rat(-3, 4))
    >>> numer(a)
    3
    >>> denom(a)
    4
    """
    "*** YOUR CODE HERE ***"


def average_rat(x, y):
    """Return the rational number halfway between the rational numbers x and y.

    >>> m = average_rat(make_rat(1, 2), make_rat(1, 3))
    >>> numer(m)
    5
    >>> denom(m)
    12
    """
    "*** YOUR CODE HERE ***"
```

---

## P04. Durations

*Fundamental · about 10 minutes · [`p04_durations.py`](p04_durations.py)*

A duration is a length of time in minutes and seconds, such as the 3:45 of a
song. Define a data type for durations.

- `make_duration(m, s)` returns the duration of `m` minutes and `s` seconds.
  Both arguments are non-negative integers, and `s` may be 60 or more:
  `make_duration(1, 75)` is the duration 2:15.
- `duration_minutes(d)` returns the number of full minutes in the duration
  `d`.
- `duration_seconds(d)` returns the seconds that remain after the full
  minutes: an integer from 0 to 59.
- `total_seconds(d)` returns the whole duration `d` in seconds.
- `add_durations(d, e)` returns the duration that is as long as `d` and `e`
  together.

How a duration is stored is your decision. `total_seconds` and
`add_durations` must work above the abstraction barrier: they use the
constructor and the two selectors and do not know how a duration is stored.
Some of the hidden tests replace your constructor and selectors by functions
that store a duration in another way, and then call those two functions.

**Restrictions**

- Respect the abstraction barrier: only `make_duration`, `duration_minutes`, and `duration_seconds` may use `pair`, `first`, or `rest`.

```python
from sicp import pair, first, rest


def make_duration(m, s):
    """Return the duration of m minutes and s seconds, for integers m, s >= 0.

    >>> d = make_duration(1, 75)
    >>> duration_minutes(d)
    2
    >>> duration_seconds(d)
    15
    """
    "*** YOUR CODE HERE ***"


def duration_minutes(d):
    """Return the number of full minutes in the duration d."""
    "*** YOUR CODE HERE ***"


def duration_seconds(d):
    """Return the seconds of the duration d that remain after the full minutes."""
    "*** YOUR CODE HERE ***"


def total_seconds(d):
    """Return the duration d in seconds.

    >>> total_seconds(make_duration(3, 45))
    225
    """
    "*** YOUR CODE HERE ***"


def add_durations(d, e):
    """Return the duration that is as long as the durations d and e together.

    >>> total = add_durations(make_duration(3, 45), make_duration(4, 30))
    >>> duration_minutes(total)
    8
    >>> duration_seconds(total)
    15
    """
    "*** YOUR CODE HERE ***"
```

---

## P05. Fix the Subtraction

*Fundamental · about 6 minutes · [`p05_fix_the_subtraction.py`](p05_fix_the_subtraction.py)*

Rational numbers are represented as in the lecture. `make_rat(n, d)` returns
a rational number in lowest terms with a positive denominator, and `numer`
and `denom` are its selectors. Every rational number in a program must keep
that promise, because other functions rely on it.

`sub_rat(x, y)` should return the difference `x` - `y`. The function below
computes the right fraction, but some of its results break the promise, and
its docstring examples fail. Find the mistake and repair it. Change only
`sub_rat`.

```python
from sicp import pair, first, rest


def gcd(a, b):
    """Return the greatest common divisor of the non-negative integers a and b."""
    while b != 0:
        a, b = b, a % b
    return a


def make_rat(n, d):
    """Return the rational number n/d, for integers n and d with d not 0.

    The numerator and the denominator of the result have no common factor,
    and the denominator is positive.
    """
    assert d != 0, "the denominator of a rational number cannot be 0"
    g = gcd(abs(n), abs(d))
    if d < 0:
        g = -g
    return pair(n // g, d // g)


def numer(x):
    """Return the numerator of the rational number x."""
    return first(x)


def denom(x):
    """Return the denominator of the rational number x."""
    return rest(x)


def sub_rat(x, y):
    """Return the difference x - y of the rational numbers x and y.

    >>> d = sub_rat(make_rat(3, 4), make_rat(1, 4))
    >>> numer(d)
    1
    >>> denom(d)
    2
    >>> numer(sub_rat(make_rat(1, 2), make_rat(1, 3)))
    1
    """
    return pair(numer(x) * denom(y) - numer(y) * denom(x),
                denom(x) * denom(y))
```

---

## P06. Mixed Numbers

*Standard · about 12 minutes · [`p06_mixed_numbers.py`](p06_mixed_numbers.py)*

A mixed number such as 3 1/2 writes a fraction as an integer plus a fraction
between 0 and 1. The rational numbers of the lecture are given below:
`make_rat`, `numer`, and `denom`, with a result in lowest terms and a
positive denominator. Write three functions above the abstraction barrier.

- `floor_rat(x)` returns the largest integer that is not greater than the
  rational number `x`. The result is an integer, not a rational number.
- `fraction_part(x)` returns the rational number `x` minus `floor_rat(x)`.
  It is at least 0 and less than 1, also for a negative `x`.
- `round_rat(x)` returns the integer that is nearest to `x`. A number that
  lies exactly halfway between two integers is rounded up: 5/2 becomes 3,
  and -5/2 becomes -2.

Numerators and denominators may have more than 30 digits, so compute with
integers, not with floats. Some of the hidden tests replace `make_rat`,
`numer`, and `denom` by functions that store a rational number in another
way, and then call your three functions.

**Restrictions**

- Respect the abstraction barrier: only `make_rat`, `numer`, and `denom` may use `pair`, `first`, or `rest`.

```python
from sicp import pair, first, rest


def gcd(a, b):
    """Return the greatest common divisor of the non-negative integers a and b."""
    while b != 0:
        a, b = b, a % b
    return a


def make_rat(n, d):
    """Return the rational number n/d, for integers n and d with d not 0."""
    assert d != 0, "the denominator of a rational number cannot be 0"
    g = gcd(abs(n), abs(d))
    if d < 0:
        g = -g
    return pair(n // g, d // g)


def numer(x):
    """Return the numerator of the rational number x."""
    return first(x)


def denom(x):
    """Return the denominator of the rational number x; it is positive."""
    return rest(x)


def floor_rat(x):
    """Return the largest integer that is not greater than the rational number x.

    >>> floor_rat(make_rat(7, 2))
    3
    >>> floor_rat(make_rat(-7, 2))
    -4
    """
    "*** YOUR CODE HERE ***"


def fraction_part(x):
    """Return the rational number x - floor_rat(x), which is in [0, 1).

    >>> f = fraction_part(make_rat(7, 2))
    >>> numer(f)
    1
    >>> denom(f)
    2
    >>> numer(fraction_part(make_rat(-7, 3)))
    2
    """
    "*** YOUR CODE HERE ***"


def round_rat(x):
    """Return the integer nearest to the rational number x; halves go up.

    >>> round_rat(make_rat(7, 3))
    2
    >>> round_rat(make_rat(5, 2))
    3
    >>> round_rat(make_rat(-5, 2))
    -2
    """
    "*** YOUR CODE HERE ***"
```

---

## P07. Triangles

*Standard · about 15 minutes · [`p07_triangles.py`](p07_triangles.py)*

A triangle has three corners, and each corner is a point. Points are given
below, as in the lecture: `make_point`, `x_point`, `y_point`, and the
function `distance`. Define a data type for triangles on top of them.

- `make_triangle(a, b, c)` returns the triangle with the corner points `a`,
  `b`, and `c`.
- `corner_a(t)`, `corner_b(t)`, and `corner_c(t)` return the three corners
  of the triangle `t`, in the order in which they were given.
- `perimeter(t)` returns the sum of the lengths of the three sides.
- `area(t)` returns the area of the triangle. For the corners (x1, y1),
  (x2, y2), and (x3, y3), the area is half of the absolute value of
  `x1 * (y2 - y3) + x2 * (y3 - y1) + x3 * (y1 - y2)`. Use this formula, and
  divide with `/`.

A pair has two parts and a triangle has three corners, so the constructor
needs more than one pair. `perimeter` and `area` must work above both
abstraction barriers: they use the functions for triangles and for points,
and they do not use `pair`, `first`, or `rest`. Some of the hidden tests
replace the constructors and selectors of both types by functions that
store the data in another way.

**Restrictions**

- Respect the abstraction barrier: only `make_point`, `x_point`, `y_point`, `make_triangle`, `corner_a`, `corner_b`, and `corner_c` may use `pair`, `first`, or `rest`.

```python
from math import sqrt

from sicp import pair, first, rest


def make_point(x, y):
    """Return the point with the coordinates x and y."""
    return pair(x, y)


def x_point(p):
    """Return the x coordinate of the point p."""
    return first(p)


def y_point(p):
    """Return the y coordinate of the point p."""
    return rest(p)


def distance(p, q):
    """Return the distance between the points p and q."""
    dx = x_point(p) - x_point(q)
    dy = y_point(p) - y_point(q)
    return sqrt(dx * dx + dy * dy)


def make_triangle(a, b, c):
    """Return the triangle with the corner points a, b, and c.

    >>> t = make_triangle(make_point(0, 0), make_point(4, 0), make_point(4, 3))
    >>> x_point(corner_b(t))
    4
    >>> y_point(corner_c(t))
    3
    """
    "*** YOUR CODE HERE ***"


def corner_a(t):
    """Return the first corner of the triangle t."""
    "*** YOUR CODE HERE ***"


def corner_b(t):
    """Return the second corner of the triangle t."""
    "*** YOUR CODE HERE ***"


def corner_c(t):
    """Return the third corner of the triangle t."""
    "*** YOUR CODE HERE ***"


def perimeter(t):
    """Return the sum of the lengths of the three sides of the triangle t.

    >>> perimeter(make_triangle(make_point(0, 0), make_point(4, 0), make_point(4, 3)))
    12.0
    """
    "*** YOUR CODE HERE ***"


def area(t):
    """Return the area of the triangle t.

    >>> area(make_triangle(make_point(0, 0), make_point(4, 0), make_point(4, 3)))
    6.0
    >>> area(make_triangle(make_point(1, 1), make_point(2, 5), make_point(6, 2)))
    9.5
    """
    "*** YOUR CODE HERE ***"
```

---

## P08. Rectangles in Two Representations

*Standard · about 15 minutes · [`p08_rectangles_in_two_representations.py`](p08_rectangles_in_two_representations.py)*

A rectangle in the plane has sides that are parallel to the axes. Points are
given below, as in the lecture: `make_point`, `x_point`, and `y_point`.
Define a data type for rectangles on top of them.

- `make_rect(p, q)` returns the rectangle of which the points `p` and `q`
  are two opposite corners. The corners may be given in any order: `p` may
  lie to the left or to the right of `q`, and above or below it.
- `rect_width(r)` returns the length of the horizontal sides of the
  rectangle `r`, and `rect_height(r)` returns the length of its vertical
  sides. Neither is negative.
- `perimeter(r)` returns the sum of the lengths of the four sides.
- `area(r)` returns the area of the rectangle.
- `is_square(r)` returns `True` if all four sides have the same length, and
  `False` otherwise.

`perimeter`, `area`, and `is_square` must work above the abstraction
barrier: they use `rect_width` and `rect_height` and do not know how a
rectangle is stored. The hidden tests check this with a second
representation. They replace your `make_rect`, `rect_width`, and
`rect_height` by functions that store a rectangle as one corner, a width,
and a height, and then call your three operations again.

**Restrictions**

- Respect the abstraction barrier: only `make_point`, `x_point`, `y_point`, `make_rect`, `rect_width`, and `rect_height` may use `pair`, `first`, or `rest`.

```python
from sicp import pair, first, rest


def make_point(x, y):
    """Return the point with the coordinates x and y."""
    return pair(x, y)


def x_point(p):
    """Return the x coordinate of the point p."""
    return first(p)


def y_point(p):
    """Return the y coordinate of the point p."""
    return rest(p)


def make_rect(p, q):
    """Return the rectangle with the opposite corners p and q.

    >>> r = make_rect(make_point(1, 2), make_point(4, 6))
    >>> rect_width(r)
    3
    >>> rect_height(r)
    4
    """
    "*** YOUR CODE HERE ***"


def rect_width(r):
    """Return the length of the horizontal sides of the rectangle r.

    >>> rect_width(make_rect(make_point(4, 2), make_point(1, 6)))
    3
    """
    "*** YOUR CODE HERE ***"


def rect_height(r):
    """Return the length of the vertical sides of the rectangle r.

    >>> rect_height(make_rect(make_point(4, 6), make_point(1, 2)))
    4
    """
    "*** YOUR CODE HERE ***"


def perimeter(r):
    """Return the sum of the lengths of the four sides of the rectangle r.

    >>> perimeter(make_rect(make_point(1, 2), make_point(4, 6)))
    14
    """
    "*** YOUR CODE HERE ***"


def area(r):
    """Return the area of the rectangle r.

    >>> area(make_rect(make_point(1, 2), make_point(4, 6)))
    12
    """
    "*** YOUR CODE HERE ***"


def is_square(r):
    """Return True if all sides of the rectangle r have the same length.

    >>> is_square(make_rect(make_point(1, 2), make_point(4, 6)))
    False
    >>> is_square(make_rect(make_point(0, 0), make_point(5, -5)))
    True
    """
    "*** YOUR CODE HERE ***"
```

---

## P09. A Triple Made of Functions

*Standard · about 12 minutes · [`p09_a_triple_made_of_functions.py`](p09_a_triple_made_of_functions.py)*

The lecture made a pair out of a function. Do the same for a *triple*: one
value that holds three values. Nothing may be imported, and the triple must
be a function.

- `triple(a, b, c)` returns a function that stands for the triple of `a`,
  `b`, and `c`. How that function is called, and what it returns, is your
  decision.
- `first3(t)`, `second3(t)`, and `third3(t)` return the three parts of the
  triple `t`.
- `rotate(t)` returns a new triple with the parts of `t` moved one place to
  the left: the triple of `a`, `b`, and `c` becomes the triple of `b`, `c`,
  and `a`.
- `map3(f, t)` returns the triple of `f(a)`, `f(b)`, and `f(c)`, for a
  function `f` of one argument.

The parts may be any values, also functions or other triples. `rotate` and
`map3` must work above the abstraction barrier: they use `triple`, `first3`,
`second3`, and `third3`, and do not know how a triple is stored. Some of the
hidden tests replace those four functions by another representation, and
then call `rotate` and `map3`.

**Restrictions**

- Do not import anything.
- Do not use indexing or slicing.

```python
def triple(a, b, c):
    """Return a function that stands for the triple of a, b, and c.

    >>> t = triple(10, 20, 30)
    >>> first3(t)
    10
    >>> second3(t)
    20
    >>> third3(t)
    30
    """
    "*** YOUR CODE HERE ***"


def first3(t):
    """Return the first part of the triple t."""
    "*** YOUR CODE HERE ***"


def second3(t):
    """Return the second part of the triple t."""
    "*** YOUR CODE HERE ***"


def third3(t):
    """Return the third part of the triple t."""
    "*** YOUR CODE HERE ***"


def rotate(t):
    """Return the triple of the second, the third, and the first part of t.

    >>> r = rotate(triple(10, 20, 30))
    >>> first3(r)
    20
    >>> third3(r)
    10
    """
    "*** YOUR CODE HERE ***"


def map3(f, t):
    """Return the triple of f applied to each part of the triple t.

    >>> m = map3(lambda x: x * x, triple(2, 3, 4))
    >>> second3(m)
    9
    """
    "*** YOUR CODE HERE ***"
```

---

## P10. Find and Fix: Equal Fractions

*Standard · about 12 minutes · [`p10_find_and_fix_equal_fractions.py`](p10_find_and_fix_equal_fractions.py)*

In this program a rational number is stored as it is given: `make_rat` does
not reduce the fraction, and it does not move a sign.

```python
def make_rat(n, d):
    return pair(n, d)

def numer(x):
    return first(x)

def denom(x):
    return rest(x)

def equal_rat(x, y):
    return numer(x) == numer(y) and denom(x) == denom(y)
```

`equal_rat(x, y)` is supposed to return `True` if the rational numbers `x`
and `y` are equal as numbers, and `False` otherwise. It has a bug.

Do two things.

1. Bind the names `n1`, `d1`, `n2`, and `d2` to four integers for which
   `equal_rat(make_rat(n1, d1), make_rat(n2, d2))` returns the wrong answer.
   Neither denominator may be 0. For many fractions the function is right,
   so choose with care.
2. Write `fixed_equal_rat(x, y)`, which returns the correct answer for all
   rational numbers `x` and `y`. A numerator may be zero or negative, and a
   denominator may be negative. Leave `make_rat`, `numer`, and `denom` as
   they are, and repair the comparison above the abstraction barrier: some
   of the hidden tests replace the three functions by another
   representation.

**Restrictions**

- Respect the abstraction barrier: only `make_rat`, `numer`, and `denom` may use `pair`, `first`, or `rest`.

```python
from sicp import pair, first, rest


def make_rat(n, d):
    """Return the rational number n/d, stored as it is given."""
    return pair(n, d)


def numer(x):
    """Return the numerator of the rational number x, as it was given."""
    return first(x)


def denom(x):
    """Return the denominator of the rational number x, as it was given."""
    return rest(x)


n1, d1 = 1, 2
n2, d2 = 1, 3


def fixed_equal_rat(x, y):
    """Return True if the rational numbers x and y are equal as numbers.

    >>> fixed_equal_rat(make_rat(1, 2), make_rat(3, 6))
    True
    >>> fixed_equal_rat(make_rat(1, 2), make_rat(1, 3))
    False
    >>> fixed_equal_rat(make_rat(1, -2), make_rat(-2, 4))
    True
    """
    "*** YOUR CODE HERE ***"
```

---

## P11. Intervals with Exact Bounds

*Intermediate · about 22 minutes · [`p11_intervals_with_exact_bounds.py`](p11_intervals_with_exact_bounds.py)*

The interval arithmetic of the lecture computed with floats. In this problem
the bounds of an interval are rational numbers, so every result is exact.
Two data types are given below.

- Rational numbers: `make_rat`, `numer`, and `denom`, with the operations
  `add_rat`, `sub_rat`, `mul_rat`, and `less_rat`.
- Intervals: `make_interval(low, high)`, `lower_bound`, and `upper_bound`.
  Both bounds are rational numbers, and `low` is not greater than `high`.

Write four operations on intervals.

- `add_interval(i, j)` returns the interval of all sums of a number in `i`
  and a number in `j`.
- `mul_interval(i, j)` returns the interval of all products of a number in
  `i` and a number in `j`. Bounds may be negative, so the smallest product
  can come from any of the four pairs of bounds.
- `width(i)` returns half of the distance between the two bounds of `i`, as
  a rational number.
- `contains(i, x)` returns `True` if the rational number `x` lies in the
  interval `i`, and `False` otherwise. The bounds belong to the interval.

Your functions stand above two abstraction barriers. They may not use
`pair`, `first`, or `rest`. Some of the hidden tests replace the
constructors and selectors of both types by other representations.

Plan before you write. The built-in `min` and `max` cannot compare rational
numbers; two small helper functions that can are worth their lines.

**Restrictions**

- Respect the abstraction barrier: only `make_rat`, `numer`, `denom`, `make_interval`, `lower_bound`, and `upper_bound` may use `pair`, `first`, or `rest`.

```python
from sicp import pair, first, rest


def gcd(a, b):
    """Return the greatest common divisor of the non-negative integers a and b."""
    while b != 0:
        a, b = b, a % b
    return a


def make_rat(n, d):
    """Return the rational number n/d, for integers n and d with d not 0."""
    assert d != 0, "the denominator of a rational number cannot be 0"
    g = gcd(abs(n), abs(d))
    if d < 0:
        g = -g
    return pair(n // g, d // g)


def numer(x):
    """Return the numerator of the rational number x."""
    return first(x)


def denom(x):
    """Return the denominator of the rational number x; it is positive."""
    return rest(x)


def add_rat(x, y):
    """Return the sum of the rational numbers x and y."""
    return make_rat(numer(x) * denom(y) + numer(y) * denom(x),
                    denom(x) * denom(y))


def sub_rat(x, y):
    """Return the difference x - y of the rational numbers x and y."""
    return make_rat(numer(x) * denom(y) - numer(y) * denom(x),
                    denom(x) * denom(y))


def mul_rat(x, y):
    """Return the product of the rational numbers x and y."""
    return make_rat(numer(x) * numer(y), denom(x) * denom(y))


def less_rat(x, y):
    """Return True if the rational number x is smaller than y."""
    return numer(x) * denom(y) < numer(y) * denom(x)


def make_interval(low, high):
    """Return the interval from the rational number low to the rational number high."""
    return pair(low, high)


def lower_bound(i):
    """Return the lower bound of the interval i, a rational number."""
    return first(i)


def upper_bound(i):
    """Return the upper bound of the interval i, a rational number."""
    return rest(i)


# Define your helper functions here.


def add_interval(i, j):
    """Return the interval of all sums a + b, for a in i and b in j.

    >>> s = add_interval(make_interval(make_rat(1, 2), make_rat(2, 3)),
    ...                  make_interval(make_rat(1, 3), make_rat(1, 2)))
    >>> numer(lower_bound(s))
    5
    >>> denom(lower_bound(s))
    6
    >>> numer(upper_bound(s))
    7
    """
    "*** YOUR CODE HERE ***"


def mul_interval(i, j):
    """Return the interval of all products a * b, for a in i and b in j.

    >>> p = mul_interval(make_interval(make_rat(-1, 2), make_rat(1, 3)),
    ...                  make_interval(make_rat(1, 2), make_rat(3, 1)))
    >>> numer(lower_bound(p))
    -3
    >>> denom(lower_bound(p))
    2
    >>> numer(upper_bound(p))
    1
    """
    "*** YOUR CODE HERE ***"


def width(i):
    """Return half of the distance between the bounds of the interval i.

    >>> w = width(make_interval(make_rat(1, 3), make_rat(1, 2)))
    >>> numer(w)
    1
    >>> denom(w)
    12
    """
    "*** YOUR CODE HERE ***"


def contains(i, x):
    """Return True if the rational number x lies in the interval i.

    >>> third_to_half = make_interval(make_rat(1, 3), make_rat(1, 2))
    >>> contains(third_to_half, make_rat(2, 5))
    True
    >>> contains(third_to_half, make_rat(3, 5))
    False
    >>> contains(third_to_half, make_rat(1, 2))
    True
    """
    "*** YOUR CODE HERE ***"
```

---

## P12. A Pair in One Number

*Intermediate · about 20 minutes · [`p12_a_pair_in_one_number.py`](p12_a_pair_in_one_number.py)*

Two non-negative integers `a` and `b` can be stored in one integer: the
product of 2 to the power `a` and 3 to the power `b`. The pair of 2 and 3 is
the number 4 * 27 = 108. Because 2 and 3 are prime numbers, every such
product can be taken apart again in exactly one way: `a` is the number of
times that 2 divides the product, and `b` is the number of times that 3
divides it.

Write the three functions of this representation of pairs. Nothing may be
imported.

- `number_pair(a, b)` returns the integer that stands for the pair of the
  non-negative integers `a` and `b`.
- `number_first(p)` returns `a`, and `number_rest(p)` returns `b`, for an
  integer `p` that `number_pair(a, b)` could have returned.

The functions keep the promise of pairs: `number_first(number_pair(a, b))`
is `a`, and `number_rest(number_pair(a, b))` is `b`. A pair of this kind is
a non-negative integer itself, so it can be a part of another pair.

Plan before you write. The two selectors do the same work with different
numbers; one helper function serves both.

**Restrictions**

- Do not import anything.

```python
# Define your helper functions here.


def number_pair(a, b):
    """Return the integer 2**a * 3**b, which stands for the pair of a and b.

    >>> number_pair(2, 3)
    108
    >>> number_pair(0, 0)
    1
    """
    "*** YOUR CODE HERE ***"


def number_first(p):
    """Return the first part of the pair that the integer p stands for.

    >>> number_first(108)
    2
    >>> number_first(number_pair(5, 7))
    5
    """
    "*** YOUR CODE HERE ***"


def number_rest(p):
    """Return the rest of the pair that the integer p stands for.

    >>> number_rest(108)
    3
    >>> number_rest(number_pair(5, 7))
    7
    """
    "*** YOUR CODE HERE ***"
```

---

## P13. Egyptian Fractions

*Intermediate · about 25 minutes · [`p13_egyptian_fractions.py`](p13_egyptian_fractions.py)*

The mathematicians of ancient Egypt wrote a fraction between 0 and 1 as a
sum of different *unit fractions*, which are fractions with the numerator 1:
4/13 = 1/4 + 1/18 + 1/468.

The *greedy method* finds such a sum for every rational number `x` with
0 < `x` < 1. Take the largest unit fraction that is not greater than `x`.
Subtract it from `x`. Repeat with the difference until the difference is 0.
For 4/13 the method takes 1/4, which leaves 3/52; then 1/18, which leaves
1/468; then 1/468, which leaves 0.

The rational numbers of the lecture are given below: `make_rat`, `numer`,
`denom`, and `sub_rat`. Write three functions above the abstraction barrier.

- `largest_unit(x)` returns the denominator of the largest unit fraction
  that is not greater than `x`, for a rational number `x` with
  0 < `x` <= 1. For `n`/`d` it is `d` divided by `n`, rounded up.
- `egyptian_count(x)` returns the number of unit fractions in the sum that
  the greedy method finds for `x`, for 0 < `x` < 1.
- `egyptian_last(x)` returns the denominator of the last unit fraction of
  that sum, which is the smallest one.

The denominators grow fast: the last one for 5/121 has 25 digits. Compute
with integers and rational numbers, not with floats. Some of the hidden
tests replace `make_rat`, `numer`, and `denom` by another representation.

**Restrictions**

- Respect the abstraction barrier: only `make_rat`, `numer`, and `denom` may use `pair`, `first`, or `rest`.

```python
from sicp import pair, first, rest


def gcd(a, b):
    """Return the greatest common divisor of the non-negative integers a and b."""
    while b != 0:
        a, b = b, a % b
    return a


def make_rat(n, d):
    """Return the rational number n/d, for integers n and d with d not 0."""
    assert d != 0, "the denominator of a rational number cannot be 0"
    g = gcd(abs(n), abs(d))
    if d < 0:
        g = -g
    return pair(n // g, d // g)


def numer(x):
    """Return the numerator of the rational number x."""
    return first(x)


def denom(x):
    """Return the denominator of the rational number x; it is positive."""
    return rest(x)


def sub_rat(x, y):
    """Return the difference x - y of the rational numbers x and y."""
    return make_rat(numer(x) * denom(y) - numer(y) * denom(x),
                    denom(x) * denom(y))


def largest_unit(x):
    """Return the denominator of the largest unit fraction that is not greater than x.

    >>> largest_unit(make_rat(4, 13))
    4
    >>> largest_unit(make_rat(3, 52))
    18
    >>> largest_unit(make_rat(1, 5))
    5
    """
    "*** YOUR CODE HERE ***"


def egyptian_count(x):
    """Return the number of unit fractions in the greedy sum for x, 0 < x < 1.

    >>> egyptian_count(make_rat(4, 13))
    3
    >>> egyptian_count(make_rat(3, 4))
    2
    """
    "*** YOUR CODE HERE ***"


def egyptian_last(x):
    """Return the denominator of the last unit fraction in the greedy sum for x.

    >>> egyptian_last(make_rat(4, 13))
    468
    >>> egyptian_last(make_rat(3, 4))
    4
    """
    "*** YOUR CODE HERE ***"
```

---

## P14. Days between Dates

*Intermediate · about 25 minutes · [`p14_days_between_dates.py`](p14_days_between_dates.py)*

Problem 15 of Week 2 stored a calendar date in one integer. Now a date is a
value with three parts: a year, a month, and a day. Define the data type and
three operations.

- `make_date(y, m, d)` returns the date with the year `y`, the month `m`,
  and the day `d`. The arguments form a valid date of the Gregorian
  calendar. The year is 1 or more and may have more than four digits.
- `year(date)`, `month(date)`, and `day(date)` return the three parts.
- `is_before(a, b)` returns `True` if the date `a` is earlier than the date
  `b`, and `False` otherwise.
- `day_of_year(date)` returns the position of the date in its year:
  1 for 1 January, 32 for 1 February, and 365 or 366 for 31 December.
- `days_between(a, b)` returns the number of days from the date `a` to the
  date `b`, which is not earlier than `a`. From a date to the same date it
  is 0, and to the next day it is 1.

April, June, September, and November have 30 days. February has 28 days, or
29 in a leap year. Every other month has 31 days. A year is a leap year if
it is divisible by 4, except that a year divisible by 100 is a leap year
only if it is also divisible by 400.

The two dates of `days_between` may be tens of thousands of years apart, so
walking from one to the other day by day is too slow. The three operations
must work above the abstraction barrier: some of the hidden tests replace
`make_date`, `year`, `month`, and `day` by another representation.

Plan before you write. Helper functions with one job each keep this problem
readable: a leap-year test, the days of a month, the days before a year.

**Restrictions**

- Respect the abstraction barrier: only `make_date`, `year`, `month`, and `day` may use `pair`, `first`, or `rest`.
- Do not use `datetime`.
- Do not use `calendar`.

```python
from sicp import pair, first, rest


def make_date(y, m, d):
    """Return the date with the year y, the month m, and the day d.

    >>> date = make_date(2027, 9, 13)
    >>> year(date)
    2027
    >>> month(date)
    9
    >>> day(date)
    13
    """
    "*** YOUR CODE HERE ***"


def year(date):
    """Return the year of the date."""
    "*** YOUR CODE HERE ***"


def month(date):
    """Return the month of the date, an integer from 1 to 12."""
    "*** YOUR CODE HERE ***"


def day(date):
    """Return the day of the date, an integer from 1 to 31."""
    "*** YOUR CODE HERE ***"


# Define your helper functions here.


def is_before(a, b):
    """Return True if the date a is earlier than the date b.

    >>> is_before(make_date(2027, 9, 13), make_date(2027, 12, 25))
    True
    >>> is_before(make_date(2027, 9, 13), make_date(2026, 12, 25))
    False
    """
    "*** YOUR CODE HERE ***"


def day_of_year(date):
    """Return the position of the date in its year; 1 January is day 1.

    >>> day_of_year(make_date(2027, 2, 1))
    32
    >>> day_of_year(make_date(2027, 12, 31))
    365
    >>> day_of_year(make_date(2028, 12, 31))
    366
    """
    "*** YOUR CODE HERE ***"


def days_between(a, b):
    """Return the number of days from the date a to the date b, which is not earlier.

    >>> days_between(make_date(2027, 9, 13), make_date(2027, 9, 20))
    7
    >>> days_between(make_date(2027, 12, 25), make_date(2028, 1, 1))
    7
    >>> days_between(make_date(2027, 9, 13), make_date(2028, 9, 13))
    366
    """
    "*** YOUR CODE HERE ***"
```

---

## P15. The Closest Fraction

*Challenging · about 30 minutes · [`p15_the_closest_fraction.py`](p15_the_closest_fraction.py)*

How well can a number be approximated by a fraction with a small
denominator? Among all fractions with a denominator of at most 10, the
closest one to 3.14159265358979 is 22/7. With denominators up to 113 it is
355/113, which is right to six decimal places.

The rational numbers of the lecture are given below: `make_rat`, `numer`,
`denom`, `sub_rat`, and `less_rat`. Write `closest_rat(x, limit)`.

- `x` is a rational number. It may be negative, and it may be an integer.
- `limit` is a positive integer.
- Look at all rational numbers whose denominator, in lowest terms, is at
  most `limit`. Return the one that is closest to `x`. If two of them are
  equally close to `x`, return the smaller one.

For example, with the limit 3 the candidates near 5/12 are 1/3 and 1/2. Both
differ from 5/12 by 1/12, so the result is 1/3.

A float cannot tell such cases apart: compute with rational numbers. The
hidden tests use limits up to 400, so the function may try every denominator
from 1 to `limit`; think about which numerators are worth trying for one
denominator. `closest_rat` must work above the abstraction barrier: some of
the hidden tests replace `make_rat`, `numer`, and `denom` by another
representation.

Plan before you write. A helper function that chooses between two candidates
keeps the loop short.

**Restrictions**

- Respect the abstraction barrier: only `make_rat`, `numer`, and `denom` may use `pair`, `first`, or `rest`.

```python
from sicp import pair, first, rest


def gcd(a, b):
    """Return the greatest common divisor of the non-negative integers a and b."""
    while b != 0:
        a, b = b, a % b
    return a


def make_rat(n, d):
    """Return the rational number n/d, for integers n and d with d not 0."""
    assert d != 0, "the denominator of a rational number cannot be 0"
    g = gcd(abs(n), abs(d))
    if d < 0:
        g = -g
    return pair(n // g, d // g)


def numer(x):
    """Return the numerator of the rational number x."""
    return first(x)


def denom(x):
    """Return the denominator of the rational number x; it is positive."""
    return rest(x)


def sub_rat(x, y):
    """Return the difference x - y of the rational numbers x and y."""
    return make_rat(numer(x) * denom(y) - numer(y) * denom(x),
                    denom(x) * denom(y))


def less_rat(x, y):
    """Return True if the rational number x is smaller than y."""
    return numer(x) * denom(y) < numer(y) * denom(x)


# Define your helper functions here.


def closest_rat(x, limit):
    """Return the rational number closest to x with a denominator of at most limit.

    >>> pi = make_rat(314159265358979, 100000000000000)
    >>> best = closest_rat(pi, 10)
    >>> numer(best)
    22
    >>> denom(best)
    7
    >>> numer(closest_rat(make_rat(5, 12), 3))
    1
    >>> denom(closest_rat(make_rat(5, 12), 3))
    3
    """
    "*** YOUR CODE HERE ***"
```

---

## P16. Powers of Anything

*Challenging · about 30 minutes · [`p16_powers_of_anything.py`](p16_powers_of_anything.py)*

Week 4 computed `b` to the power `n` with about log2(`n`) multiplications,
by successive squaring. The method needs two things of the values that it
multiplies: a way to multiply two of them, and a value that plays the role
of 1. So it works for every kind of data that has those two things.

**Part 1.** Write `power(x, n, mul, one)`. It returns `x` multiplied by
itself until there are `n` factors: `x` for `n` = 1, `mul(x, x)` for
`n` = 2, and so on. `n` is a non-negative integer. `mul` is a function of
two arguments. You may assume that it is associative: `mul(mul(a, b), c)`
equals `mul(a, mul(b, c))`. `one` is the value for which `mul(one, a)` and
`mul(a, one)` equal `a`; it is the result for `n` = 0.

`power` must be fast. For an `n` with `k` binary digits it may call `mul` at
most 2 * `k` times; 1000000 has 20 binary digits. The hidden tests count
the calls.

**Part 2.** A 2-by-2 matrix has four numbers in two rows. Define a data type
for it: `make_matrix(a, b, c, d)` returns the matrix with the first row `a`,
`b` and the second row `c`, `d`, and the selectors `top_left`, `top_right`,
`bottom_left`, and `bottom_right` return the four numbers.

`mul_matrix(p, q)` returns the product of two matrices. If `p` has the rows
`a`, `b` and `c`, `d`, and `q` has the rows `e`, `f` and `g`, `h`, then the
product has the rows

- `a * e + b * g`, `a * f + b * h`
- `c * e + d * g`, `c * f + d * h`

**Part 3.** The matrix with the rows 1, 1 and 1, 0, multiplied by itself
until there are `n` factors, has the rows F(`n` + 1), F(`n`) and F(`n`),
F(`n` - 1), where F(`n`) is the `n`-th Fibonacci number: F(0) = 0,
F(1) = 1, F(2) = 1, F(3) = 2. Write `fib(n)` with `power` and the matrix
type. It returns F(`n`) for an integer `n` >= 0.

`mul_matrix` and `fib` must work above the abstraction barrier: some of the
hidden tests replace the constructor and the four selectors by another
representation.

**Restrictions**

- Respect the abstraction barrier: only `make_matrix`, `top_left`, `top_right`, `bottom_left`, and `bottom_right` may use `pair`, `first`, or `rest`.
- Your solution must use `power`.

```python
from sicp import pair, first, rest


def power(x, n, mul, one):
    """Return the product of n factors x under mul; one is the product of no factors.

    >>> power(2, 10, lambda a, b: a * b, 1)
    1024
    >>> power(7, 0, lambda a, b: a * b, 1)
    1
    >>> power(5, 3, lambda a, b: a + b, 0)
    15
    """
    "*** YOUR CODE HERE ***"


def make_matrix(a, b, c, d):
    """Return the 2-by-2 matrix with the first row a, b and the second row c, d.

    >>> m = make_matrix(1, 2, 3, 4)
    >>> top_right(m)
    2
    >>> bottom_left(m)
    3
    """
    "*** YOUR CODE HERE ***"


def top_left(m):
    """Return the first number of the first row of the matrix m."""
    "*** YOUR CODE HERE ***"


def top_right(m):
    """Return the second number of the first row of the matrix m."""
    "*** YOUR CODE HERE ***"


def bottom_left(m):
    """Return the first number of the second row of the matrix m."""
    "*** YOUR CODE HERE ***"


def bottom_right(m):
    """Return the second number of the second row of the matrix m."""
    "*** YOUR CODE HERE ***"


def mul_matrix(p, q):
    """Return the product of the 2-by-2 matrices p and q.

    >>> product = mul_matrix(make_matrix(1, 2, 3, 4), make_matrix(5, 6, 7, 8))
    >>> top_left(product)
    19
    >>> bottom_right(product)
    50
    """
    "*** YOUR CODE HERE ***"


def fib(n):
    """Return the n-th Fibonacci number, for an integer n >= 0.

    >>> fib(10)
    55
    >>> fib(0)
    0
    >>> fib(90)
    2880067194370816120
    """
    "*** YOUR CODE HERE ***"
```

---

## P17. Write the Tests: Minutes before a Time of Day

*Standard · about 15 minutes · [`p17_write_the_tests_minutes_before_a_time_of_day.py`](p17_write_the_tests_minutes_before_a_time_of_day.py)*

A time of day, such as 09:50, is a value of the data type of the lecture:
`make_time(h, m)` makes it, and `hours` and `minutes` return its parts. The
three functions are given below.

Somebody has written a function `time_before(t, k)`. It takes a time of
day `t` and an integer `k` from 0 to 1440, which is the number of minutes
of one day. It should return the time of day that comes `k` minutes before
`t`. That time may lie on the day before. The result is a time of day
again, with hours from 0 to 23 and minutes from 0 to 59.

You do not see this function, and you do not write it. You write the tests
that decide whether it is right.

One test is one call of the given function `expect`. The call
`expect(make_time(9, 50), 20, make_time(9, 30))` says: "20 minutes before
09:50, the right result is 09:30". Write your tests in the body of
`my_tests`, at most 5 of them.

The hidden tests try your tests on several versions of `time_before`. All
of them are wrong: each returns a wrong result for at least one time of
day and one number of minutes. Your tests *catch* a wrong version if one
of them asks for a time of day and a number of minutes for which the
version is wrong. You earn points for every wrong version that your tests
catch.

So do not ask which times are typical. Ask where somebody who writes this
function could make a mistake. Think of the hour that changes, of the day
that changes, and of the results that stand just at such a change. Then
put your tests there.

- The first argument of `expect` is a time of day, the second is an
  integer from 0 to 1440, and the third is the right result for the two,
  which is a time of day too. A test that expects a wrong result catches
  nothing and costs points: it would reject a function that is right.
- Make every time of day with `make_time(h, m)`, for an integer `h` from 0
  to 23 and an integer `m` from 0 to 59. Your tests stay above the
  abstraction barrier: do not use `pair`, `first`, or `rest` in them. The
  hidden tests read your times with `hours` and `minutes`.
- Only your first 5 tests count. Of two tests for the same time of day and
  the same number of minutes, only the first counts.

**Restrictions**

- Respect the abstraction barrier: only `make_time`, `hours`, and `minutes` may use `pair`, `first`, or `rest`.

```python
from sicp import pair, first, rest


def make_time(h, m):
    """Return the time of day h:m, for 0 <= h < 24 and 0 <= m < 60. (Given.)"""
    return pair(h, m)


def hours(t):
    """Return the hours of the time of day t. (Given.)"""
    return first(t)


def minutes(t):
    """Return the minutes of the time of day t. (Given.)"""
    return rest(t)


def expect(t, k, result):
    """Say that time_before(t, k) should return the time of day result. (Given.)

    Here the function only displays the test. The hidden tests replace it
    by a function that collects your tests.

    >>> expect(make_time(9, 50), 20, make_time(9, 30))
    20 minutes before 09:50 should give 09:30
    >>> expect(make_time(7, 45), 15, make_time(7, 30))
    15 minutes before 07:45 should give 07:30
    """
    print(k, " minutes before ",
          hours(t) // 10, hours(t) % 10, ":", minutes(t) // 10, minutes(t) % 10,
          " should give ",
          hours(result) // 10, hours(result) % 10, ":",
          minutes(result) // 10, minutes(result) % 10, sep="")


def my_tests():
    """Test time_before: call expect once for each test, at most 5 times."""
    "*** YOUR CODE HERE ***"
```

---

## P18. Read and Rewrite: The Segment Puzzle

*Intermediate · about 20 minutes · [`p18_read_and_rewrite_the_segment_puzzle.py`](p18_read_and_rewrite_the_segment_puzzle.py)*

The file below defines points, line segments, and a function `puzzle` that
takes a segment and returns a segment. The points are the points of the
lecture. A segment is stored in another way than in the lecture: read
`make_segment`, `start_segment`, and `end_segment` to see how.

`puzzle` is correct, but it reaches below the abstraction barrier: it takes
a segment apart with `first` and `rest`, and it builds its result with
`pair`. Neither its name nor its docstring says what it computes.

Read it first. Work out by hand what `puzzle` returns for the segment from
(2, 1) to (5, 3), and say in one sentence what the function does with a
segment.

Then write `puzzle_above(s)`. For every segment `s` whose points have
integer coordinates, it returns a segment with the same start and the same
end as `puzzle(s)`. But it stays above the barrier: it uses `make_point`,
`x_point`, `y_point`, `make_segment`, `start_segment`, and `end_segment`,
and it uses neither `pair`, `first`, `rest`, nor `puzzle`. A helper
function of your own must stay above the barrier too.

`puzzle` works on the parts of a pair. Above the barrier you have only the
start and the end of a segment, so a copy with other names is not enough:
decide what the start and the end of the result are before you write.

Some of the hidden tests replace the six functions by functions that store
points and segments in another way, and then call `puzzle_above`.

**Restrictions**

- Respect the abstraction barrier: only `make_point`, `x_point`, `y_point`, `make_segment`, `start_segment`, `end_segment`, and `puzzle` may use `pair`, `first`, or `rest`.
- Do not use `puzzle`.

```python
from sicp import pair, first, rest


def make_point(x, y):
    """Return the point with the coordinates x and y. (Given.)"""
    return pair(x, y)


def x_point(p):
    """Return the x coordinate of the point p. (Given.)"""
    return first(p)


def y_point(p):
    """Return the y coordinate of the point p. (Given.)"""
    return rest(p)


def make_segment(start, end):
    """Return the line segment from the point start to the point end. (Given.)"""
    return pair(start, pair(x_point(end) - x_point(start),
                            y_point(end) - y_point(start)))


def start_segment(s):
    """Return the point at which the segment s starts. (Given.)"""
    return first(s)


def end_segment(s):
    """Return the point at which the segment s ends. (Given.)"""
    return make_point(x_point(first(s)) + first(rest(s)),
                      y_point(first(s)) + rest(rest(s)))


def print_segment(s):
    """Print the start and the end of the segment s. (Given.)

    >>> print_segment(make_segment(make_point(1, 2), make_point(4, 6)))
    (1, 2) to (4, 6)
    """
    a, b = start_segment(s), end_segment(s)
    print("(", x_point(a), ", ", y_point(a), ") to (",
          x_point(b), ", ", y_point(b), ")", sep="")


def puzzle(s):
    """Return a segment that is computed from the segment s. (Given.)

    >>> print_segment(puzzle(make_segment(make_point(1, 2), make_point(4, 6))))
    (1, 2) to (-3, 5)
    >>> print_segment(puzzle(make_segment(make_point(0, 0), make_point(2, 0))))
    (0, 0) to (0, 2)
    """
    return pair(first(s), pair(-rest(rest(s)), first(rest(s))))


def puzzle_above(s):
    """Return the segment puzzle(s), computed above the abstraction barrier.

    >>> print_segment(puzzle_above(make_segment(make_point(1, 2), make_point(4, 6))))
    (1, 2) to (-3, 5)
    >>> print_segment(puzzle_above(make_segment(make_point(0, 0), make_point(2, 0))))
    (0, 0) to (0, 2)
    >>> print_segment(puzzle_above(make_segment(make_point(2, 1), make_point(5, 3))))
    (2, 1) to (0, 4)
    """
    "*** YOUR CODE HERE ***"
```

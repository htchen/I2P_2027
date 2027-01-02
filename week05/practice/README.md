# Week 5 Practice — Higher-Order Functions

17 ungraded problems. Work on as many as you can; the examinations use problems of the same style and the same four levels.

## How to work on a problem

1. Open the starter file and read the statement at the top.
2. Replace `"*** YOUR CODE HERE ***"` with your own code. Use only the Python features introduced in the lectures so far.
3. Run the examples in the docstrings:

   ```sh
   python3 -m doctest p01_sum_over_the_digits.py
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
| 1 | [A Sum over the Digits](#p01-a-sum-over-the-digits) | Fundamental | 8 | [`p01_sum_over_the_digits.py`](p01_sum_over_the_digits.py) |
| 2 | [Count the Matches](#p02-count-the-matches) | Fundamental | 6 | [`p02_count_the_matches.py`](p02_count_the_matches.py) |
| 3 | [Three Sums from One Function](#p03-three-sums-from-one-function) | Fundamental | 8 | [`p03_three_sums_from_one_function.py`](p03_three_sums_from_one_function.py) |
| 4 | [Make a Linear Function](#p04-make-a-linear-function) | Fundamental | 5 | [`p04_make_a_linear_function.py`](p04_make_a_linear_function.py) |
| 5 | [Fix the Pipeline](#p05-fix-the-pipeline) | Fundamental | 6 | [`p05_fix_the_pipeline.py`](p05_fix_the_pipeline.py) |
| 6 | [General Summation](#p06-general-summation) | Standard | 10 | [`p06_general_summation.py`](p06_general_summation.py) |
| 7 | [Filtered Accumulate](#p07-filtered-accumulate) | Standard | 15 | [`p07_filtered_accumulate.py`](p07_filtered_accumulate.py) |
| 8 | [Smoothing a Function](#p08-smoothing-a-function) | Standard | 12 | [`p08_smoothing_a_function.py`](p08_smoothing_a_function.py) |
| 9 | [Currying and Its Inverse](#p09-currying-and-its-inverse) | Standard | 10 | [`p09_currying_and_its_inverse.py`](p09_currying_and_its_inverse.py) |
| 10 | [Find and Fix: The Largest Value](#p10-find-and-fix-the-largest-value) | Standard | 12 | [`p10_find_and_fix_largest_value.py`](p10_find_and_fix_largest_value.py) |
| 11 | [Simpson's Rule](#p11-simpsons-rule) | Intermediate | 20 | [`p11_simpsons_rule.py`](p11_simpsons_rule.py) |
| 12 | [The Half-Interval Method](#p12-the-half-interval-method) | Intermediate | 20 | [`p12_half_interval_method.py`](p12_half_interval_method.py) |
| 13 | [Iterative Improvement](#p13-iterative-improvement) | Intermediate | 20 | [`p13_iterative_improvement.py`](p13_iterative_improvement.py) |
| 14 | [Continued Fractions](#p14-continued-fractions) | Intermediate | 25 | [`p14_continued_fractions.py`](p14_continued_fractions.py) |
| 15 | [Church Numerals](#p15-church-numerals) | Challenging | 30 | [`p15_church_numerals.py`](p15_church_numerals.py) |
| 16 | [Cycle Length](#p16-cycle-length) | Challenging | 30 | [`p16_cycle_length.py`](p16_cycle_length.py) |
| 17 | [Write the Tests: Where a Function Is Smallest](#p17-write-the-tests-where-a-function-is-smallest) | Standard | 15 | [`p17_write_the_tests_where_a_function_is_smallest.py`](p17_write_the_tests_where_a_function_is_smallest.py) |

---

## P01. A Sum over the Digits

*Fundamental · about 8 minutes · [`p01_sum_over_the_digits.py`](p01_sum_over_the_digits.py)*

Write a function `sum_digits_with(n, f)` that applies the function `f` to
every decimal digit of the non-negative integer `n` and returns the sum of
the results.

`f` takes one digit, an integer from 0 to 9, and returns a number. For
example, if `f` squares its argument, the result for 2027 is 4 + 0 + 4 + 49.
The number 0 has one digit, the digit 0.

One function then answers many questions about digits: their sum, how many
there are, how many of them are even. Only the argument `f` changes.

**Restrictions**

- Do not use `str`.

```python
def sum_digits_with(n, f):
    """Return the sum of f(d) for every decimal digit d of n.

    >>> sum_digits_with(2027, lambda d: d * d)
    57
    >>> sum_digits_with(2027, lambda d: d)
    11
    >>> sum_digits_with(505, lambda d: 1 if d == 0 else 0)
    1
    """
    "*** YOUR CODE HERE ***"
```

---

## P02. Count the Matches

*Fundamental · about 6 minutes · [`p02_count_the_matches.py`](p02_count_the_matches.py)*

Write a function `count_matches(test, a, b)` that returns how many of the
integers `a`, `a` + 1, ..., `b` pass a test.

`test` is a function that takes one integer and returns `True` or `False`.
`a` and `b` are integers. If `a` is greater than `b`, there is nothing to
count, and the result is 0.

The range may contain 100000 integers, so use a loop.

```python
def count_matches(test, a, b):
    """Return how many of the integers a, a + 1, ..., b pass the test.

    >>> count_matches(lambda k: k % 2 == 0, 1, 10)
    5
    >>> count_matches(lambda k: k * k < 50, 1, 100)
    7
    >>> count_matches(lambda k: k > 0, 5, 4)
    0
    """
    "*** YOUR CODE HERE ***"
```

---

## P03. Three Sums from One Function

*Fundamental · about 8 minutes · [`p03_three_sums_from_one_function.py`](p03_three_sums_from_one_function.py)*

The function `summation(n, term)` of the lecture is given. It returns
`term(1) + term(2) + ... + term(n)`.

Write three functions. The body of each one is a single `return` statement
that calls `summation` with a lambda expression. `n` is a non-negative
integer in the first two functions and a positive integer in the third.

- `sum_of_evens(n)` returns the sum of the first `n` even positive integers:
  2 + 4 + ... + 2`n`.
- `alternating_sum(n)` returns 1 - 2 + 3 - 4 + ... up to `n`: the odd numbers
  are added and the even numbers are subtracted.
- `count_divisors(n)` returns how many of the integers 1, 2, ..., `n` divide
  `n`. Counting is adding: add 1 for every divisor.

**Restrictions**

- The body of each required function must be a single `return` statement.
- Your solution must use `summation`.
- Do not use loops or comprehensions.
- Do not use recursion; no function may call itself.

```python
def summation(n, term):
    """Return term(1) + term(2) + ... + term(n)."""
    total, k = 0, 1
    while k <= n:
        total, k = total + term(k), k + 1
    return total


def sum_of_evens(n):
    """Return 2 + 4 + ... + 2n.

    >>> sum_of_evens(4)
    20
    >>> sum_of_evens(0)
    0
    """
    "*** YOUR CODE HERE ***"


def alternating_sum(n):
    """Return 1 - 2 + 3 - 4 + ... up to n.

    >>> alternating_sum(4)
    -2
    >>> alternating_sum(5)
    3
    """
    "*** YOUR CODE HERE ***"


def count_divisors(n):
    """Return how many of the integers 1, 2, ..., n divide n.

    >>> count_divisors(12)
    6
    >>> count_divisors(7)
    2
    """
    "*** YOUR CODE HERE ***"
```

---

## P04. Make a Linear Function

*Fundamental · about 5 minutes · [`p04_make_a_linear_function.py`](p04_make_a_linear_function.py)*

Write a function `make_linear(a, b)` that returns a function. The function
that it returns takes a number `x` and returns `a * x + b`.

`a` and `b` are numbers. `make_linear` itself computes nothing: it only
makes the function. Different calls of `make_linear` make different
functions, and each one keeps its own `a` and `b`.

```python
def make_linear(a, b):
    """Return the function that maps x to a * x + b.

    >>> double_plus_three = make_linear(2, 3)
    >>> double_plus_three(5)
    13
    >>> double_plus_three(0)
    3
    >>> make_linear(1, -1)(10)
    9
    """
    "*** YOUR CODE HERE ***"
```

---

## P05. Fix the Pipeline

*Fundamental · about 6 minutes · [`p05_fix_the_pipeline.py`](p05_fix_the_pipeline.py)*

`pipeline(f, g, h)` should return the function that applies `f` first, then
`g` to the result of `f`, and then `h` to the result of `g`. The three
functions are applied from left to right, in the order of the parameters.
Each of them takes one number and returns a number.

The function below was written for this, but its docstring examples fail.
Find the mistake and repair it.

```python
def pipeline(f, g, h):
    """Return the function that applies f, then g, then h.

    >>> pipeline(lambda x: x + 1, lambda x: x * 2, lambda x: x - 3)(5)
    9
    >>> pipeline(abs, lambda x: x + 1, lambda x: x * x)(-4)
    25
    """
    return lambda x: f(g(h(x)))
```

---

## P06. General Summation

*Standard · about 10 minutes · [`p06_general_summation.py`](p06_general_summation.py)*

The `summation` of the lecture always uses the indices 1, 2, ..., `n`. Write
the general form, `general_sum(term, a, step, b)`, in which the indices are
chosen by a function.

- Start with the index `a`.
- As long as the index is not greater than `b`, add `term(index)` to the
  sum, and replace the index by `step(index)`.
- Return the sum. If `a` is greater than `b`, the sum is 0.

`term` and `step` are functions of one number. `step` always returns a
number that is greater than its argument. For example, with a `step` that
adds 2, the indices from 1 to 9 are 1, 3, 5, 7, 9.

The sum may have 100000 terms, so use a loop.

```python
def general_sum(term, a, step, b):
    """Return the sum of term(k) for k = a, step(a), step(step(a)), ..., up to b.

    >>> general_sum(lambda k: k * k * k, 1, lambda k: k + 1, 4)
    100
    >>> general_sum(lambda k: k, 1, lambda k: k + 2, 9)
    25
    >>> general_sum(lambda k: k, 1, lambda k: 2 * k, 100)
    127
    """
    "*** YOUR CODE HERE ***"
```

---

## P07. Filtered Accumulate

*Standard · about 15 minutes · [`p07_filtered_accumulate.py`](p07_filtered_accumulate.py)*

`accumulate` of the lecture combines the terms for all the indices from 1
to `n`. Write `filtered_accumulate(combiner, base, n, term, keep)`, which
uses only the indices that pass a test:

- start with the result `base`;
- for `k` = 1, 2, ..., `n`, in this order: if `keep(k)` is true, replace the
  result by `combiner(term(k), result)`;
- return the result.

`combiner` is a function of two arguments, and `term` and `keep` are
functions of one argument. `n` is a non-negative integer that may be as
large as 100000.

Then use it. Write `product_of_coprimes(n)`, which returns the product of
all the positive integers smaller than `n` whose greatest common divisor
with `n` is 1, for a positive integer `n`. For 10 these integers are 1, 3,
7, and 9. The function `gcd` is given.

**Restrictions**

- Do not use recursion; no function may call itself.
- Your solution must use `filtered_accumulate`.

```python
def gcd(a, b):
    """Return the greatest common divisor of a and b."""
    if b == 0:
        return a
    return gcd(b, a % b)


def filtered_accumulate(combiner, base, n, term, keep):
    """Combine term(k) for the k from 1 to n that pass keep, starting from base.

    >>> is_even = lambda k: k % 2 == 0
    >>> filtered_accumulate(lambda x, y: x + y, 0, 10, lambda k: k, is_even)
    30
    >>> filtered_accumulate(max, 0, 5, lambda k: k * k, lambda k: k < 4)
    9
    """
    "*** YOUR CODE HERE ***"


def product_of_coprimes(n):
    """Return the product of the positive integers below n that are coprime to n.

    >>> product_of_coprimes(10)
    189
    >>> product_of_coprimes(7)
    720
    """
    "*** YOUR CODE HERE ***"
```

---

## P08. Smoothing a Function

*Standard · about 12 minutes · [`p08_smoothing_a_function.py`](p08_smoothing_a_function.py)*

Smoothing is an idea from signal processing. If `f` is a function and `dx`
is a small number, the *smoothed* version of `f` is the function whose
value at `x` is the average of the three numbers `f(x - dx)`, `f(x)`, and
`f(x + dx)`.

Write two functions.

- `smooth(f, dx)` returns the smoothed version of `f`.
- `n_fold_smooth(f, dx, n)` returns the function that is obtained by
  smoothing `f` `n` times: the smoothed version of the smoothed version of
  ... `f`. `n` is a non-negative integer. For `n` equal to 0 the result
  behaves like `f` itself.

`f` takes a number and returns a number.

**Restrictions**

- Your solution must use `smooth`.

```python
def smooth(f, dx):
    """Return the function that maps x to the average of f(x - dx), f(x), f(x + dx).

    >>> smooth(lambda x: x * x, 3)(0)
    6.0
    >>> smooth(lambda x: 2 * x + 1, 5)(10)
    21.0
    """
    "*** YOUR CODE HERE ***"


def n_fold_smooth(f, dx, n):
    """Return the function that is obtained by smoothing f n times.

    >>> n_fold_smooth(lambda x: x * x, 3, 2)(0)
    12.0
    >>> n_fold_smooth(lambda x: x * x, 3, 0)(4)
    16
    """
    "*** YOUR CODE HERE ***"
```

---

## P09. Currying and Its Inverse

*Standard · about 10 minutes · [`p09_currying_and_its_inverse.py`](p09_currying_and_its_inverse.py)*

The lecture defined `curry2`, which changes a function of two arguments
into a function that takes them one at a time. Write three more functions
of the same family. Each of them takes a function and returns a function.

- `uncurry2(g)` is the inverse of `curry2`. `g` takes its two arguments one
  at a time, as in `g(x)(y)`. The function that `uncurry2` returns takes
  both at once and returns the same value.
- `flip(f)` returns a function that does what `f` does with its two
  arguments in the other order: `flip(f)(x, y)` is `f(y, x)`.
- `curry3(f)` does for a function of three arguments what `curry2` does for
  a function of two: `curry3(f)(x)(y)(z)` is `f(x, y, z)`.

```python
def uncurry2(g):
    """Return the function f for which f(x, y) is g(x)(y).

    >>> uncurry2(lambda x: lambda y: x - y)(10, 3)
    7
    """
    "*** YOUR CODE HERE ***"


def flip(f):
    """Return the function that calls f with its two arguments exchanged.

    >>> flip(pow)(2, 10)
    100
    >>> flip(lambda a, b: a - b)(1, 10)
    9
    """
    "*** YOUR CODE HERE ***"


def curry3(f):
    """Return the function g for which g(x)(y)(z) is f(x, y, z).

    >>> curry3(lambda a, b, c: a * 100 + b * 10 + c)(1)(2)(3)
    123
    """
    "*** YOUR CODE HERE ***"
```

---

## P10. Find and Fix: The Largest Value

*Standard · about 12 minutes · [`p10_find_and_fix_largest_value.py`](p10_find_and_fix_largest_value.py)*

This function is supposed to return the largest of the values `f(a)`,
`f(a + 1)`, ..., `f(b)`, for a function `f` and integers `a` and `b` with
`a` not greater than `b`. It has a bug:

```python
def largest_value(f, a, b):
    best = 0
    k = a
    while k <= b:
        if f(k) > best:
            best = f(k)
        k = k + 1
    return best
```

Do two things.

1. Bind the name `counter_f` to a function of one argument for which
   `largest_value(counter_f, 1, 5)` returns the wrong answer. Your function
   must return an integer for each of the arguments 1, 2, 3, 4, and 5. For
   many functions the buggy code is right, so choose with care.
2. Write `fixed_largest_value(f, a, b)`, which returns the correct answer
   for every function `f` and all integers `a` and `b` with `a` not greater
   than `b`. The range may contain 100000 integers.

```python
counter_f = lambda x: x


def fixed_largest_value(f, a, b):
    """Return the largest of f(a), f(a + 1), ..., f(b), for integers a <= b.

    >>> fixed_largest_value(lambda x: x * (10 - x), 0, 10)
    25
    >>> fixed_largest_value(lambda x: x - 20, 3, 7)
    -13
    """
    "*** YOUR CODE HERE ***"
```

---

## P11. Simpson's Rule

*Intermediate · about 20 minutes · [`p11_simpsons_rule.py`](p11_simpsons_rule.py)*

The integral of a function `f` between `a` and `b` is the area under its
graph. Simpson's rule approximates it from the values of `f` at `n` + 1
points, for an even positive integer `n`.

Let `h` be `(b - a) / n`, and let `y(k)` be `f(a + k * h)`. Then the
approximation is

```text
h / 3 * (y(0) + 4 * y(1) + 2 * y(2) + 4 * y(3) + 2 * y(4) + ... + 4 * y(n - 1) + y(n))
```

The first value and the last value have the factor 1. Between them, the
values with an odd `k` have the factor 4, and the values with an even `k`
have the factor 2.

Write `simpson(f, a, b, n)`, which returns this approximation. `f` takes a
number and returns a number, and `a` and `b` are numbers. `n` may be as
large as 100000, so use a loop.

**Restrictions**

- Do not import anything.

```python
def simpson(f, a, b, n):
    """Return the approximation of the integral of f from a to b by Simpson's rule.

    >>> round(simpson(lambda x: x * x * x, 0, 1, 100), 6)
    0.25
    >>> round(simpson(lambda x: x, 0, 4, 2), 6)
    8.0
    >>> round(simpson(lambda x: 3 * x * x, 1, 2, 10), 6)
    7.0
    """
    "*** YOUR CODE HERE ***"
```

---

## P12. The Half-Interval Method

*Intermediate · about 20 minutes · [`p12_half_interval_method.py`](p12_half_interval_method.py)*

Let `f` be a function whose graph has no jumps, and let `low` and `high` be
numbers, `low` smaller than `high`, for which `f(low)` and `f(high)` have
opposite signs: one of them is negative and the other one is positive. Then
`f` has a zero somewhere between `low` and `high`. The half-interval method
finds it.

- Let `middle` be the average of `low` and `high`.
- If `f(middle)` is 0, `middle` is a zero.
- Otherwise `f(middle)` has the same sign as the value at one end of the
  interval. Replace that end by `middle`. The zero is still between `low`
  and `high`, and the interval is half as long as before.
- Repeat this until the interval is shorter than `tolerance`. Every number
  in it is then closer than `tolerance` to a zero.

Write `find_zero(f, low, high, tolerance=0.001)`, which returns a number
that differs from a zero of `f` by less than `tolerance`. The parameter
`tolerance` is a positive number with the default value 0.001.

The interval may be a million times longer than the tolerance. Halving
handles that in a few dozen steps. Walking through the interval in small
steps does not.

**Restrictions**

- Do not import anything.

```python
def find_zero(f, low, high, tolerance=0.001):
    """Return a number within tolerance of a zero of f between low and high.

    >>> abs(find_zero(lambda x: x * x - 2, 1.0, 2.0) - 1.41421356) < 0.001
    True
    >>> abs(find_zero(lambda x: 10 - 2 * x, 0.0, 8.0, tolerance=0.00001) - 5) < 0.00001
    True
    """
    "*** YOUR CODE HERE ***"
```

---

## P13. Iterative Improvement

*Intermediate · about 20 minutes · [`p13_iterative_improvement.py`](p13_iterative_improvement.py)*

Many numerical methods have the same form: start with a guess, and as long
as the guess is not good enough, improve it. Write this form once, as a
function that makes functions.

`iterative_improve(good_enough, improve)` takes two functions. Each of them
takes a guess. `good_enough` returns `True` or `False`, and `improve`
returns a better guess. `iterative_improve` returns a function that takes a
first guess and returns the first value in the sequence guess,
improve(guess), improve(improve(guess)), ... that is good enough. It may
take 100000 improvements to get there, so use a loop.

Then write two functions in terms of it.

- `sqrt(a)` returns an approximation of the square root of the positive
  number `a`. Start from the guess 1.0. A guess `y` is good enough when
  `y * y` differs from `a` by less than 0.000001. A guess `y` is improved by
  taking the average of `y` and `a / y`.
- `fixed_point(f, guess)` returns an approximate fixed point of `f`. A guess
  `x` is good enough when `f(x)` differs from `x` by less than 0.00001. A
  guess is improved by applying `f` to it.

**Restrictions**

- Your solution must use `iterative_improve`.
- Do not import anything.

```python
def iterative_improve(good_enough, improve):
    """Return a function that improves a guess until it is good enough.

    >>> iterative_improve(lambda x: x >= 100, lambda x: 2 * x)(3)
    192
    >>> iterative_improve(lambda x: x >= 100, lambda x: 2 * x)(500)
    500
    """
    "*** YOUR CODE HERE ***"


def sqrt(a):
    """Return an approximation of the square root of the positive number a.

    >>> round(sqrt(9), 3)
    3.0
    >>> round(sqrt(2), 3)
    1.414
    """
    "*** YOUR CODE HERE ***"


def fixed_point(f, guess):
    """Return a number x for which f(x) differs from x by less than 0.00001.

    >>> round(fixed_point(lambda x: x / 2 + 1, 10.0), 3)
    2.0
    """
    "*** YOUR CODE HERE ***"
```

---

## P14. Continued Fractions

*Intermediate · about 25 minutes · [`p14_continued_fractions.py`](p14_continued_fractions.py)*

A *finite continued fraction* with `k` terms is an expression of this form:

```text
              n(1)
---------------------------------
                  n(2)
d(1) + --------------------------
                      n(3)
       d(2) + -------------------
                           n(k)
              d(3) + ... + ------
                            d(k)
```

In one line: `n(1) / (d(1) + n(2) / (d(2) + n(3) / (... + n(k) / d(k))))`.
Here `n` and `d` are functions that take the index `i`, an integer from 1 to
`k`, and return the `i`-th numerator and the `i`-th denominator.

Write two functions.

- `cont_frac(n, d, k)` returns the value of the continued fraction with `k`
  terms, for a positive integer `k`. The fraction is easiest to compute from
  the inside out: start with the term for `k` and work back to the term
  for 1. `k` may be as large as 5000, so use a loop.
- `euler_e(k)` returns an approximation of the number e, the base of the
  natural logarithms. In 1737 Euler showed that e - 2 is the value of the
  continued fraction in which every `n(i)` is 1 and the `d(i)` are
  1, 2, 1, 1, 4, 1, 1, 6, 1, 1, 8, ...: at the indices 2, 5, 8, ... stand
  the even numbers 2, 4, 6, ..., and all the others are 1. Return 2 plus
  the value of this fraction with `k` terms.

**Restrictions**

- Your solution must use `cont_frac`.
- Do not import anything.

```python
def cont_frac(n, d, k):
    """Return the value of the continued fraction of n and d with k terms.

    >>> cont_frac(lambda i: 1, lambda i: 1, 1)
    1.0
    >>> cont_frac(lambda i: 1, lambda i: 1, 2)
    0.5
    >>> round(cont_frac(lambda i: 1, lambda i: 1, 12), 6)
    0.618026
    """
    "*** YOUR CODE HERE ***"


def euler_e(k):
    """Return 2 plus Euler's continued fraction for e - 2 with k terms.

    >>> euler_e(1)
    3.0
    >>> round(euler_e(10), 6)
    2.718282
    """
    "*** YOUR CODE HERE ***"
```

---

## P15. Church Numerals

*Challenging · about 30 minutes · [`p15_church_numerals.py`](p15_church_numerals.py)*

The logician Alonzo Church showed that numbers can be represented by
functions alone. The *Church numeral* for the number `n` is a function that
takes a function `f` and returns the function that applies `f` to its
argument `n` times. So if `three` is the Church numeral for 3, then
`three(f)(x)` is `f(f(f(x)))`.

Two definitions are given: `zero`, the numeral for 0, and `successor(n)`,
which returns the numeral that follows the numeral `n`. The function
`increment`, which adds 1 to an integer, is given as well.

Define six things. No integer arithmetic is needed for them, only function
calls, and the restrictions below exclude it.

- `one(f)` and `two(f)`: the numerals for 1 and 2, written directly, without
  `successor`.
- `church_to_int(n)` returns the integer that the numeral `n` stands for.
- `add_church(m, n)` returns the numeral for the sum of the numerals `m` and
  `n`.
- `mul_church(m, n)` returns the numeral for their product.
- `pow_church(m, n)` returns the numeral for `m` to the power `n`.

A hint for the last three: applying `f` `m` + `n` times means applying it
`n` times and then `m` times more. Applying `f` `m` x `n` times means
applying "`f` `n` times" `m` times.

**Restrictions**

- Do not use loops or comprehensions.
- Do not use recursion; no function may call itself.
- Do not import anything.
- Do not use the `+` operator.
- Do not use the `-` operator.
- Do not use the `*` operator.
- Do not use the `**` operator.
- Do not use `pow`.

```python
def zero(f):
    """The Church numeral for 0: apply f zero times."""
    return lambda x: x


def successor(n):
    """Return the Church numeral that follows the numeral n."""
    return lambda f: lambda x: f(n(f)(x))


def increment(k):
    """Return the integer k + 1."""
    return k + 1


def one(f):
    """The Church numeral for 1: apply f once.

    >>> one(lambda x: x * 10)(7)
    70
    """
    "*** YOUR CODE HERE ***"


def two(f):
    """The Church numeral for 2: apply f twice.

    >>> two(lambda x: x * 10)(7)
    700
    """
    "*** YOUR CODE HERE ***"


def church_to_int(n):
    """Return the integer that the Church numeral n stands for.

    >>> church_to_int(zero)
    0
    >>> church_to_int(successor(successor(successor(zero))))
    3
    """
    "*** YOUR CODE HERE ***"


def add_church(m, n):
    """Return the Church numeral for m + n.

    >>> church_to_int(add_church(two, successor(two)))
    5
    """
    "*** YOUR CODE HERE ***"


def mul_church(m, n):
    """Return the Church numeral for m * n.

    >>> church_to_int(mul_church(two, successor(two)))
    6
    """
    "*** YOUR CODE HERE ***"


def pow_church(m, n):
    """Return the Church numeral for m to the power n.

    >>> church_to_int(pow_church(two, successor(two)))
    8
    """
    "*** YOUR CODE HERE ***"
```

---

## P16. Cycle Length

*Challenging · about 30 minutes · [`p16_cycle_length.py`](p16_cycle_length.py)*

Start with a number `x` and apply a function `f` again and again: `x`,
`f(x)`, `f(f(x))`, and so on. If `f` can produce only finitely many
different values, the sequence must reach a value that it has had before.
From then on it goes round the same **cycle** forever.

For example, let `f(x)` be `(x * x + 1) % 255`, and start with 3. The
sequence is 3, 10, 101, 2, 5, 26, 167, 95, 101, 2, 5, ... The cycle is 101,
2, 5, 26, 167, 95, and its length is 6. The values 3 and 10 come before the
cycle and never return.

Write `cycle_length(f, x)`, which returns the number of values in the cycle
that the sequence enters. For the arguments that are used, the sequence
always enters a cycle. Up to a few hundred thousand applications of `f` may
be needed.

You have no means yet to remember all the values that you have seen. Two
values are enough. Let one walker go through the sequence one step at a
time, and a second walker two steps at a time, both starting from `x`. Once
both are in the cycle, the fast walker catches up with the slow one, and
they stand on the same value. That value is in the cycle. From a value in
the cycle the length is easy to count: walk on until you are back.

**Restrictions**

- Do not import anything.

```python
def cycle_length(f, x):
    """Return the length of the cycle that x, f(x), f(f(x)), ... enters.

    >>> cycle_length(lambda x: (x * x + 1) % 255, 3)
    6
    >>> cycle_length(lambda x: (x + 1) % 10, 0)
    10
    >>> cycle_length(lambda x: x // 2, 100)
    1
    """
    "*** YOUR CODE HERE ***"
```

---

## P17. Write the Tests: Where a Function Is Smallest

*Standard · about 15 minutes · [`p17_write_the_tests_where_a_function_is_smallest.py`](p17_write_the_tests_where_a_function_is_smallest.py)*

Somebody has written a function `where_smallest(f, a, b)`. It takes a
function `f` of one argument and two integers `a` and `b`, with `a` not
greater than `b`. For every integer from `a` to `b`, `f` returns an
integer. The function should return the integer from `a` to `b` for which
`f` returns the smallest value. If several integers give the smallest
value, the result is the smallest of these integers. The values of `f` may
be negative, and they may fall and rise several times between `a` and `b`.

You do not see this function, and you do not write it. You write the tests
that decide whether it is right.

One test is one call of the given function `expect`. The call
`expect(lambda x: (x - 3) * (x - 3), 0, 5, 3)` says: "for this function
and the integers from 0 to 5, the right result is 3". Write your tests in
the body of `my_tests`, at most 6 of them. As the first argument you may
use the given functions `square` and `opposite`, a `lambda` expression,
or a function that you define yourself.

The hidden tests try your tests on several versions of `where_smallest`.
All of them are wrong: each returns a wrong result for at least one
function and one range of integers. Your tests *catch* a wrong version if
one of them asks for a function and a range for which the version is
wrong. You earn points for every wrong version that your tests catch.

So do not ask which functions are typical. Ask where somebody who writes
this function could make a mistake. Think of the place in the range where
the smallest value stands, of a value that occurs more than once, and of
the shortest range. Then put your tests there.

- The first argument of `expect` is a function that returns an integer for
  every integer from `a` to `b`. The second and the third are the integers
  `a` and `b`, from -50 to 50, with `a` not greater than `b`. The fourth
  is the right result for the three. A test that expects a wrong result
  catches nothing and costs points: it would reject a function that is
  right.
- Only your first 6 tests count. Of two tests with the same `a`, the same
  `b`, and the same values of the function from `a` to `b`, only the first
  counts.

```python
def square(x):
    """Return the square of x. (Given.)"""
    return x * x


def opposite(x):
    """Return the opposite of x. (Given.)"""
    return -x


def expect(f, a, b, result):
    """Say that where_smallest(f, a, b) should return result. (Given.)

    Here the function only displays the test. The hidden tests replace it
    by a function that collects your tests.

    >>> expect(lambda x: (x - 3) * (x - 3), 0, 5, 3)
    from 0 to 5 the smallest value should be at 3
    >>> expect(lambda x: (x - 2) * (x - 2), 0, 9, 2)
    from 0 to 9 the smallest value should be at 2
    """
    print("from", a, "to", b, "the smallest value should be at", result)


def my_tests():
    """Test where_smallest: call expect once for each test, at most 6 times."""
    "*** YOUR CODE HERE ***"
```

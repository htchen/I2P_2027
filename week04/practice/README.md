# Week 4 Practice — Recursion

20 ungraded problems. Work on as many as you can; the examinations use problems of the same style and the same four levels.

## How to work on a problem

1. Open the starter file and read the statement at the top.
2. Replace `"*** YOUR CODE HERE ***"` with your own code. Use only the Python features introduced in the lectures so far.
3. Run the examples in the docstrings:

   ```sh
   python3 -m doctest p01_sum_of_squares.py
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
| 1 | [Sum of Squares](#p01-sum-of-squares) | Fundamental | 5 | [`p01_sum_of_squares.py`](p01_sum_of_squares.py) |
| 2 | [Product of a Range](#p02-product-of-a-range) | Fundamental | 6 | [`p02_product_of_a_range.py`](p02_product_of_a_range.py) |
| 3 | [Sum of the Even Digits](#p03-sum-of-the-even-digits) | Fundamental | 8 | [`p03_sum_of_the_even_digits.py`](p03_sum_of_the_even_digits.py) |
| 4 | [Every Digit Odd](#p04-every-digit-odd) | Fundamental | 8 | [`p04_every_digit_odd.py`](p04_every_digit_odd.py) |
| 5 | [Fix the Base Case](#p05-fix-the-base-case) | Fundamental | 8 | [`p05_fix_the_base_case.py`](p05_fix_the_base_case.py) |
| 6 | [Binary Numerals](#p06-binary-numerals) | Standard | 12 | [`p06_binary_numerals.py`](p06_binary_numerals.py) |
| 7 | [Hailstone Length](#p07-hailstone-length) | Standard | 10 | [`p07_hailstone_length.py`](p07_hailstone_length.py) |
| 8 | [Digital Root](#p08-digital-root) | Standard | 12 | [`p08_digital_root.py`](p08_digital_root.py) |
| 9 | [Ackermann's Function](#p09-ackermanns-function) | Standard | 10 | [`p09_ackermann.py`](p09_ackermann.py) |
| 10 | [Find and Fix: Increasing Digits](#p10-find-and-fix-increasing-digits) | Standard | 12 | [`p10_find_and_fix_increasing_digits.py`](p10_find_and_fix_increasing_digits.py) |
| 11 | [Fibonacci as an Iterative Process](#p11-fibonacci-as-an-iterative-process) | Intermediate | 20 | [`p11_fibonacci_as_an_iterative_process.py`](p11_fibonacci_as_an_iterative_process.py) |
| 12 | [Multiplication by Doubling](#p12-multiplication-by-doubling) | Intermediate | 20 | [`p12_multiplication_by_doubling.py`](p12_multiplication_by_doubling.py) |
| 13 | [Number Mountain](#p13-number-mountain) | Intermediate | 20 | [`p13_number_mountain.py`](p13_number_mountain.py) |
| 14 | [Binary GCD](#p14-binary-gcd) | Intermediate | 25 | [`p14_binary_gcd.py`](p14_binary_gcd.py) |
| 15 | [Fast Fibonacci](#p15-fast-fibonacci) | Challenging | 30 | [`p15_fast_fibonacci.py`](p15_fast_fibonacci.py) |
| 16 | [Sort the Digits](#p16-sort-the-digits) | Challenging | 30 | [`p16_sort_the_digits.py`](p16_sort_the_digits.py) |
| 17 | [Read and Predict: Halving](#p17-read-and-predict-halving) | Fundamental | 8 | [`p17_read_and_predict_halving.py`](p17_read_and_predict_halving.py) |
| 18 | [Read and Judge: Powers of Two](#p18-read-and-judge-powers-of-two) | Standard | 12 | [`p18_read_and_judge_powers_of_two.py`](p18_read_and_judge_powers_of_two.py) |
| 19 | [Read and Rewrite: The Puzzle](#p19-read-and-rewrite-the-puzzle) | Intermediate | 20 | [`p19_read_and_rewrite_the_puzzle.py`](p19_read_and_rewrite_the_puzzle.py) |
| 20 | [Write the Tests: The Digit at a Position](#p20-write-the-tests-the-digit-at-a-position) | Standard | 12 | [`p20_write_the_tests_the_digit_at_a_position.py`](p20_write_the_tests_the_digit_at_a_position.py) |

---

## P01. Sum of Squares

*Fundamental · about 5 minutes · [`p01_sum_of_squares.py`](p01_sum_of_squares.py)*

Write a recursive function `sum_squares(n)` that returns the sum of the
squares of the integers from 1 to `n`: 1 * 1 + 2 * 2 + ... + `n` * `n`.

`n` is a non-negative integer. The sum of no numbers, `sum_squares(0)`, is 0.

**Restrictions**

- Your solution must be recursive.
- Do not use loops or comprehensions.

```python
def sum_squares(n):
    """Return 1 * 1 + 2 * 2 + ... + n * n.

    >>> sum_squares(3)
    14
    >>> sum_squares(1)
    1
    >>> sum_squares(0)
    0
    """
    "*** YOUR CODE HERE ***"
```

---

## P02. Product of a Range

*Fundamental · about 6 minutes · [`p02_product_of_a_range.py`](p02_product_of_a_range.py)*

Write a recursive function `range_product(a, b)` that returns the product of
the integers from `a` to `b`, both included: `a` * (`a` + 1) * ... * `b`.

`a` and `b` are integers. If `a` is larger than `b`, there is no integer in
the range, and the product of no numbers is 1. The range holds at most 300
integers.

**Restrictions**

- Your solution must be recursive.
- Do not use loops or comprehensions.
- Do not import anything.

```python
def range_product(a, b):
    """Return the product a * (a + 1) * ... * b; an empty range gives 1.

    >>> range_product(3, 5)
    60
    >>> range_product(4, 4)
    4
    >>> range_product(5, 3)
    1
    """
    "*** YOUR CODE HERE ***"
```

---

## P03. Sum of the Even Digits

*Fundamental · about 8 minutes · [`p03_sum_of_the_even_digits.py`](p03_sum_of_the_even_digits.py)*

Write a recursive function `sum_even_digits(n)` that returns the sum of the
even decimal digits of `n`. Odd digits are not added. A number without an
even digit gives 0.

`n` is a non-negative integer.

**Restrictions**

- Your solution must be recursive.
- Do not use loops or comprehensions.
- Do not use `str`.

```python
def sum_even_digits(n):
    """Return the sum of the even decimal digits of n.

    >>> sum_even_digits(2468)
    20
    >>> sum_even_digits(2027)
    4
    >>> sum_even_digits(135)
    0
    """
    "*** YOUR CODE HERE ***"
```

---

## P04. Every Digit Odd

*Fundamental · about 8 minutes · [`p04_every_digit_odd.py`](p04_every_digit_odd.py)*

Write a recursive function `all_digits_odd(n)` that returns whether every
decimal digit of `n` is odd. The result is `True` or `False`.

`n` is a non-negative integer. The number 0 has one digit, which is even.

**Restrictions**

- Your solution must be recursive.
- Do not use loops or comprehensions.
- Do not use `str`.

```python
def all_digits_odd(n):
    """Return whether every decimal digit of n is odd.

    >>> all_digits_odd(1359)
    True
    >>> all_digits_odd(1259)
    False
    >>> all_digits_odd(7)
    True
    """
    "*** YOUR CODE HERE ***"
```

---

## P05. Fix the Base Case

*Fundamental · about 8 minutes · [`p05_fix_the_base_case.py`](p05_fix_the_base_case.py)*

The function `count_sevens(n)` is meant to return how many of the decimal
digits of `n` are 7. `n` is a non-negative integer.

The first example in its docstring passes, but the second one fails. Find
the bug and repair it. Make the three checks of the leap of faith before you
change anything. Is the base case right? Is the result right if the
recursive call is right? Does every call come closer to the base case?

**Restrictions**

- Your solution must be recursive.
- Do not use loops or comprehensions.
- Do not use `str`.

```python
def count_sevens(n):
    """Return how many decimal digits of n are 7.

    >>> count_sevens(2027)
    1
    >>> count_sevens(717)
    2
    """
    if n < 10:
        return 0
    if n % 10 == 7:
        return 1 + count_sevens(n // 10)
    return count_sevens(n // 10)
```

---

## P06. Binary Numerals

*Standard · about 12 minutes · [`p06_binary_numerals.py`](p06_binary_numerals.py)*

The binary numeral of 5 is 101, because 5 = 1 * 4 + 0 * 2 + 1 * 1. In this
problem a binary numeral is written as an ordinary integer whose decimal
digits are all 0 or 1: the integer one hundred and one stands for the
numeral 101. Define two recursive functions.

- `to_binary(n)` returns the binary numeral of the non-negative integer `n`,
  written in this way.
- `from_binary(b)` goes the other way. `b` is a non-negative integer whose
  decimal digits are all 0 or 1. The function returns the number that has
  this binary numeral.

Two facts help. The last binary digit of `n` is `n % 2`, and the binary
digits before it are those of `n // 2`.

**Restrictions**

- Your solution must be recursive.
- Do not use loops or comprehensions.
- Do not use `bin`.
- Do not use `int`.
- Do not use `str`.
- Do not use `format`.

```python
def to_binary(n):
    """Return the binary numeral of n as an integer with the digits 0 and 1.

    >>> to_binary(5)
    101
    >>> to_binary(2)
    10
    >>> to_binary(0)
    0
    """
    "*** YOUR CODE HERE ***"


def from_binary(b):
    """Return the number whose binary numeral is b.

    >>> from_binary(101)
    5
    >>> from_binary(10)
    2
    >>> from_binary(0)
    0
    """
    "*** YOUR CODE HERE ***"
```

---

## P07. Hailstone Length

*Standard · about 10 minutes · [`p07_hailstone_length.py`](p07_hailstone_length.py)*

Start with a positive integer `n` and repeat this step until the number is 1:

- if the number is even, halve it;
- if the number is odd, multiply it by 3 and add 1.

The numbers that appear form the hailstone sequence of `n`. From 6 the
sequence is 6, 3, 10, 5, 16, 8, 4, 2, 1. It has 9 terms.

Write a recursive function `hailstone_length(n)` that returns the number of
terms of the hailstone sequence of `n`. Both `n` and the final 1 are
counted. The sequence of 1 is the single term 1. (Last week's example
`hailstone_steps` counted the steps with a loop. The number of terms is one
more than the number of steps.)

`n` is a positive integer whose sequence has fewer than 300 terms. Nobody
has proved that the sequence reaches 1 for every `n`, but it does for every
number that has ever been tried.

**Restrictions**

- Your solution must be recursive.
- Do not use loops or comprehensions.

```python
def hailstone_length(n):
    """Return the number of terms of the hailstone sequence that starts at n.

    >>> hailstone_length(6)
    9
    >>> hailstone_length(8)
    4
    >>> hailstone_length(1)
    1
    """
    "*** YOUR CODE HERE ***"
```

---

## P08. Digital Root

*Standard · about 12 minutes · [`p08_digital_root.py`](p08_digital_root.py)*

Add the decimal digits of a number. If the result has more than one digit,
add the digits of the result, and go on until one digit is left. This digit
is the digital root of the number. For 9875 the sums are 29, then 11, then
2, so the digital root of 9875 is 2.

Last week these two functions were written with loops (Week 3, Problem 6).
Write them again as recursive functions, without a loop.

- `sum_digits(n)` returns the sum of the decimal digits of `n`.
- `digital_root(n)` returns the digital root of `n`. It must use
  `sum_digits`.

`n` is a non-negative integer.

**Restrictions**

- Your solution must be recursive.
- Do not use loops or comprehensions.
- Do not use `str`.
- Your solution must use `sum_digits`.

```python
def sum_digits(n):
    """Return the sum of the decimal digits of n.

    >>> sum_digits(9875)
    29
    >>> sum_digits(7)
    7
    """
    "*** YOUR CODE HERE ***"


def digital_root(n):
    """Return the digital root of n.

    >>> digital_root(9875)
    2
    >>> digital_root(38)
    2
    >>> digital_root(7)
    7
    """
    "*** YOUR CODE HERE ***"
```

---

## P09. Ackermann's Function

*Standard · about 10 minutes · [`p09_ackermann.py`](p09_ackermann.py)*

Ackermann's function takes two non-negative integers `m` and `n`. It is
defined by three rules:

- A(0, `n`) = `n` + 1
- A(`m`, 0) = A(`m` - 1, 1), for `m` > 0
- A(`m`, `n`) = A(`m` - 1, A(`m`, `n` - 1)), for `m` > 0 and `n` > 0

Write a recursive function `ackermann(m, n)` that returns A(`m`, `n`).

In the third rule, one recursive call is the argument of another. The
values grow extremely fast as `m` grows: A(4, 2) has 19729 digits. The tests
use `m` from 0 to 3 only, with values of at most 253.

**Restrictions**

- Your solution must be recursive.
- Do not use loops or comprehensions.

```python
def ackermann(m, n):
    """Return the value of Ackermann's function for m and n.

    >>> ackermann(0, 5)
    6
    >>> ackermann(1, 2)
    4
    >>> ackermann(2, 3)
    9
    >>> ackermann(3, 3)
    61
    """
    "*** YOUR CODE HERE ***"
```

---

## P10. Find and Fix: Increasing Digits

*Standard · about 12 minutes · [`p10_find_and_fix_increasing_digits.py`](p10_find_and_fix_increasing_digits.py)*

The digits of a number are *increasing* if every digit is larger than the
digit to its left: 1359 and 28 are increasing, 1339 and 2027 are not. A
number with one digit is increasing.

This function is supposed to return whether the digits of the non-negative
integer `n` are increasing, but it has a bug:

```python
def is_increasing(n):
    if n < 10:
        return True
    if n // 10 % 10 >= n % 10:
        return False
    return is_increasing(n // 100)
```

Do two things.

1. Bind the name `counterexample` to an integer from 0 to 9999 for which
   `is_increasing` returns the wrong answer. For most arguments the buggy
   function is right, so choose with care.
2. Write `fixed_is_increasing(n)`, which returns the correct answer for
   every non-negative integer `n`. Keep the idea of the recursion.

**Restrictions**

- Your solution must be recursive.
- Do not use loops or comprehensions.
- Do not use `str`.

```python
counterexample = 0


def fixed_is_increasing(n):
    """Return whether every decimal digit of n is larger than the digit to its left.

    >>> fixed_is_increasing(1359)
    True
    >>> fixed_is_increasing(1339)
    False
    >>> fixed_is_increasing(7)
    True
    """
    "*** YOUR CODE HERE ***"
```

---

## P11. Fibonacci as an Iterative Process

*Intermediate · about 20 minutes · [`p11_fibonacci_as_an_iterative_process.py`](p11_fibonacci_as_an_iterative_process.py)*

The Fibonacci numbers start with F(0) = 0 and F(1) = 1. Every later number
is the sum of the two before it: 0, 1, 1, 2, 3, 5, 8, 13, ...

Last week a loop computed F(`n`) with two state variables that hold two
neighbouring Fibonacci numbers. Write the same iterative process without a
loop: a function `fib(n)` that returns F(`n`).

Use a helper function that has the state variables as parameters, as
`fact_iter` has in the lecture. Every recursive call must be a tail call.

`n` is an integer from 0 to 300.

**Restrictions**

- Your solution must be tail-recursive: a function calls itself, and it returns the value of every such call at once, with nothing left to do.
- Do not use loops or comprehensions.

```python
# Define your helper function here.


def fib(n):
    """Return the Fibonacci number F(n).

    >>> fib(6)
    8
    >>> fib(10)
    55
    >>> fib(0)
    0
    """
    "*** YOUR CODE HERE ***"
```

---

## P12. Multiplication by Doubling

*Intermediate · about 20 minutes · [`p12_multiplication_by_doubling.py`](p12_multiplication_by_doubling.py)*

Suppose that a machine can add, and that it can double a number and halve an
even number, but that it cannot multiply. It can still compute a product
quickly, in the way in which `fast_expt` computes a power:

- `a` times 0 is 0;
- if `b` is even, `a` times `b` is the double of `a` times half of `b`;
- if `b` is odd, `a` times `b` is `a` plus `a` times (`b` - 1).

Write a recursive function `fast_multiply(a, b)` that returns the product of
`a` and `b` by these rules. Use the given functions `double` and `halve`.

`a` is an integer, and `b` is a non-negative integer that may have thirty
digits. Adding `a` to itself `b` times is then far too slow: the number of
steps must grow as the logarithm of `b`.

**Restrictions**

- Your solution must be recursive.
- Do not use loops or comprehensions.
- Do not use the `*` operator.
- Do not use the `**` operator.
- Do not use `pow`.
- Your solution must use `double`.
- Your solution must use `halve`.

```python
def double(x):
    """Return twice x."""
    return x + x


def halve(x):
    """Return half of the even integer x."""
    return x // 2


def fast_multiply(a, b):
    """Return a times b, for a non-negative integer b.

    >>> fast_multiply(3, 4)
    12
    >>> fast_multiply(7, 6)
    42
    >>> fast_multiply(5, 0)
    0
    """
    "*** YOUR CODE HERE ***"
```

---

## P13. Number Mountain

*Intermediate · about 20 minutes · [`p13_number_mountain.py`](p13_number_mountain.py)*

Define two recursive functions.

- `first_digits(k)` returns the integer whose decimal digits are 1, 2, ...,
  `k`. For example, `first_digits(4)` is 1234.
- `print_mountain(k, n)` prints `first_digits(k)`, then the numbers up to
  `first_digits(n)`, and then the same numbers in the opposite order, one
  number on each line. The number `first_digits(n)` is printed once. The
  function returns nothing. It must use `first_digits`.

For example, `print_mountain(1, 3)` prints these five lines:

```text
1
12
123
12
1
```

`k` and `n` are integers with 1 <= `k` <= `n` <= 9.

**Restrictions**

- Your solution must be recursive.
- Do not use loops or comprehensions.
- Do not use `str`.
- Your solution must use `first_digits`.

```python
def first_digits(k):
    """Return the integer whose decimal digits are 1, 2, ..., k.

    >>> first_digits(4)
    1234
    >>> first_digits(1)
    1
    """
    "*** YOUR CODE HERE ***"


def print_mountain(k, n):
    """Print first_digits(k) up to first_digits(n) and back, one per line.

    >>> print_mountain(1, 3)
    1
    12
    123
    12
    1
    >>> print_mountain(3, 4)
    123
    1234
    123
    >>> print_mountain(2, 2)
    12
    """
    "*** YOUR CODE HERE ***"
```

---

## P14. Binary GCD

*Intermediate · about 25 minutes · [`p14_binary_gcd.py`](p14_binary_gcd.py)*

Euclid's algorithm needs remainders. A machine that can only halve, double,
subtract, and test whether a number is even can still compute the greatest
common divisor (GCD) of two non-negative integers. These rules are enough:

1. The GCD of `a` and 0 is `a`, and the GCD of 0 and `b` is `b`.
2. If `a` and `b` are both even, their GCD is twice the GCD of `a` / 2 and
   `b` / 2.
3. If only `a` is even, the GCD is that of `a` / 2 and `b`. If only `b` is
   even, it is that of `a` and `b` / 2.
4. If both are odd and `a` >= `b`, the GCD is that of (`a` - `b`) / 2 and
   `b`. If both are odd and `a` < `b`, it is that of `a` and
   (`b` - `a`) / 2.

Write a recursive function `binary_gcd(a, b)` that returns the GCD of `a`
and `b` by these rules. Use the given function `is_even`.

`a` and `b` are non-negative integers that may have thirty digits. Every
rule halves at least one number, so the number of steps grows as the
logarithm of the arguments. A function that only subtracts is far too slow.

**Restrictions**

- Your solution must be recursive.
- Do not use loops or comprehensions.
- Do not use the `%` operator.
- Do not import anything.
- Your solution must use `is_even`.

```python
def is_even(n):
    """Return whether the integer n is even."""
    return n % 2 == 0


def binary_gcd(a, b):
    """Return the greatest common divisor of the non-negative integers a and b.

    >>> binary_gcd(48, 18)
    6
    >>> binary_gcd(206, 40)
    2
    >>> binary_gcd(9, 0)
    9
    """
    "*** YOUR CODE HERE ***"
```

---

## P15. Fast Fibonacci

*Challenging · about 30 minutes · [`p15_fast_fibonacci.py`](p15_fast_fibonacci.py)*

The loop for the Fibonacci numbers keeps two state variables `a` and `b` and
repeats one transformation of the state:

- the new `a` is `a` + `b`;
- the new `b` is the old `a`.

Call this transformation T. Starting from `a` = 1 and `b` = 0, applying T
`n` times leaves the Fibonacci number F(`n`) in `b`.

T is one member of a family of transformations. For two numbers `p` and
`q`, the transformation T(`p`, `q`) changes the state in this way:

- the new `a` is `b` * `q` + `a` * `q` + `a` * `p`;
- the new `b` is `b` * `p` + `a` * `q`.

T is T(0, 1). Applying T(`p`, `q`) twice has the same effect as applying
once another member of the family, T(`p2`, `q2`). Work out on paper how `p2`
and `q2` are computed from `p` and `q`. With this, a transformation can be
squared, as a number is squared in `fast_expt`.

Write a function `fib(n)` that returns F(`n`) with a number of steps that
grows as the logarithm of `n`. A helper function with the parameters `a`,
`b`, `p`, `q`, and `count` can follow these rules:

- if `count` is 0, the answer is `b`;
- if `count` is even, replace `p` and `q` by `p2` and `q2` and halve
  `count`, without changing `a` and `b`;
- if `count` is odd, apply T(`p`, `q`) to `a` and `b` once and subtract 1
  from `count`.

`n` is a non-negative integer of at most 20000. A function that needs `n`
steps is stopped by the recursion limit.

**Restrictions**

- Your solution must be recursive.
- Do not use loops or comprehensions.
- Do not import anything.

```python
# Define your helper function here.


def fib(n):
    """Return the Fibonacci number F(n).

    >>> fib(10)
    55
    >>> fib(6)
    8
    >>> fib(0)
    0
    """
    "*** YOUR CODE HERE ***"
```

---

## P16. Sort the Digits

*Challenging · about 30 minutes · [`p16_sort_the_digits.py`](p16_sort_the_digits.py)*

The largest number that can be written with the digits of 2027 is 7220: the
same digits, in order from the largest to the smallest. Define two recursive
functions.

- `insert_digit(n, d)` takes a positive integer `n` whose decimal digits are
  already in order from the largest to the smallest, and a digit `d` from 0
  to 9. It returns the number that has the digits of `n` and the digit `d`,
  again in order from the largest to the smallest. For example,
  `insert_digit(820, 5)` is 8520.
- `sort_digits(n)` returns the number that has the decimal digits of `n` in
  order from the largest to the smallest. `n` is a non-negative integer. The
  function must use `insert_digit`.

A plan for `sort_digits`: sort the number without its last digit, and then
insert the last digit into the result.

**Restrictions**

- Your solution must be recursive.
- Do not use loops or comprehensions.
- Do not use `str`.
- Do not use `sorted`.
- Your solution must use `insert_digit`.

```python
def insert_digit(n, d):
    """Return the digits of n and the digit d, from the largest to the smallest.

    >>> insert_digit(820, 5)
    8520
    >>> insert_digit(820, 9)
    9820
    >>> insert_digit(820, 0)
    8200
    """
    "*** YOUR CODE HERE ***"


def sort_digits(n):
    """Return the digits of n in order from the largest to the smallest.

    >>> sort_digits(2027)
    7220
    >>> sort_digits(314)
    431
    >>> sort_digits(5)
    5
    """
    "*** YOUR CODE HERE ***"
```

---

## P17. Read and Predict: Halving

*Fundamental · about 8 minutes · [`p17_read_and_predict_halving.py`](p17_read_and_predict_halving.py)*

This problem asks you to read a program, not to write one. The file below
defines two functions, `halvings` and `halvings_iter`. Both are correct. Do
not change them, and do not run them before you have your answers.

Trace the call `halvings(20)` by hand: write down every call that is made
and the value that it returns, as sections 2 and 8 of the lecture do for
`factorial` and `fact_iter`. Then trace the call `halvings_iter(20, 0)` in
the same way.

Below the two functions, replace each `"?"` by an integer.

For `halvings(20)`:

- `value` is the value of the call.
- `calls` is the number of calls of `halvings` that are made, with the first
  call, `halvings(20)`, included.
- `waiting` is the number of those calls that are waiting for a value at the
  moment when the base case is reached.
- `first_back` is the value that is returned first of all, by the call that
  finishes before every other call.
- `inner` is the value that the call `halvings(5)` returns. It is one of the
  calls on the way.

For `halvings_iter(20, 0)`:

- `iter_value` is the value of the call.
- `iter_calls` is the number of calls of `halvings_iter` that are made, with
  the first one included.
- `iter_last_count` is the value of `count` in the last call that is made.
- `iter_first_back` is the value that is returned first of all.
- `iter_inner` is the value that the call `halvings_iter(5, 2)` returns. It
  is one of the calls on the way.

The hidden tests say which of your answers are right. They do not say what
the right answers are: trace once more. When all ten are right, compare
`inner` with `iter_inner`. Their difference is the difference between a
recursive process and an iterative process.

```python
def halvings(n):
    """Return how many times the positive integer n is halved until 1 is left.

    Halving drops the remainder: 5 halved is 2.

    >>> halvings(8)
    3
    >>> halvings(1)
    0
    """
    if n == 1:
        return 0
    return 1 + halvings(n // 2)


def halvings_iter(n, count):
    """Return count plus the number of times that n is halved until 1 is left.

    >>> halvings_iter(8, 0)
    3
    >>> halvings_iter(1, 7)
    7
    """
    if n == 1:
        return count
    return halvings_iter(n // 2, count + 1)


value = "?"
calls = "?"
waiting = "?"
first_back = "?"
inner = "?"

iter_value = "?"
iter_calls = "?"
iter_last_count = "?"
iter_first_back = "?"
iter_inner = "?"
```

---

## P18. Read and Judge: Powers of Two

*Standard · about 12 minutes · [`p18_read_and_judge_powers_of_two.py`](p18_read_and_judge_powers_of_two.py)*

A *power of two* is one of the numbers 1, 2, 4, 8, 16, and so on: the number
1, doubled any number of times. The file below defines five functions,
`check_a` to `check_e`. Each of them is supposed to return whether the
positive integer `n` is a power of two, and each of them passes its two
examples. But only some of them are right for every positive integer.

Read the five functions and judge them. Below the functions, replace each
`"?"`:

- if the function is right for every positive integer, by `None`;
- if it is not, by the smallest positive integer for which the function
  returns the wrong answer.

`first_wrong_a` belongs to `check_a`, `first_wrong_b` to `check_b`, and so
on. Do not change the five functions.

Decide by reading first. Try 1, 2, 3, and 4 in your head, and ask what each
line does with an odd number and with an even number. Then you may call the
functions at the prompt, to test what you think.

An integer for which the function is wrong, but which is not the smallest
one, earns a part of the points.

```python
def check_a(n):
    """Return whether the positive integer n is a power of two.

    >>> check_a(16)
    True
    >>> check_a(64)
    True
    """
    if n == 1:
        return True
    if n % 2 == 1:
        return False
    return check_a(n // 2)


def check_b(n):
    """Return whether the positive integer n is a power of two.

    >>> check_b(16)
    True
    >>> check_b(64)
    True
    """
    if n == 2:
        return True
    if n % 2 == 1:
        return False
    return check_b(n // 2)


def check_c(n):
    """Return whether the positive integer n is a power of two.

    >>> check_c(16)
    True
    >>> check_c(64)
    True
    """
    if n == 1:
        return True
    if n % 2 == 1:
        return check_c(n - 1)
    return check_c(n // 2)


def check_d(n):
    """Return whether the positive integer n is a power of two.

    >>> check_d(16)
    True
    >>> check_d(64)
    True
    """
    if n == 1:
        return True
    return n % 2 == 0 and check_d(n // 2)


def check_e(n):
    """Return whether the positive integer n is a power of two.

    >>> check_e(16)
    True
    >>> check_e(64)
    True
    """
    if n == 1:
        return True
    if n % 4 != 0:
        return False
    return check_e(n // 4)


first_wrong_a = "?"
first_wrong_b = "?"
first_wrong_c = "?"
first_wrong_d = "?"
first_wrong_e = "?"
```

---

## P19. Read and Rewrite: The Puzzle

*Intermediate · about 20 minutes · [`p19_read_and_rewrite_the_puzzle.py`](p19_read_and_rewrite_the_puzzle.py)*

The file below defines a function `puzzle`. It is correct, but neither its
name nor its docstring says what it computes.

Read it first. Trace `puzzle(1234)` by hand, and say in one sentence what
the function does with the digits of `n`.

Then write `puzzle_iter(n)`. It returns the same value as `puzzle(n)` for
every non-negative integer `n`, but it describes an iterative process: use
one helper function that has the state as its parameters and calls itself,
as `fact_iter` does in the lecture. Every recursive call must be a tail
call.

In `puzzle` the subtractions are done on the way back. An iterative process
has no way back, so a running total is not enough: decide what else the
state must hold before you write.

`n` has at most 60 digits.

**Restrictions**

- Your solution must be tail-recursive: a function calls itself, and it returns the value of every such call at once, with nothing left to do.
- Do not use loops or comprehensions.
- Do not use `str`.
- Do not use `puzzle`.

```python
def puzzle(n):
    """Return a number that is computed from the digits of n.

    >>> puzzle(7)
    7
    >>> puzzle(52)
    -3
    """
    if n < 10:
        return n
    return n % 10 - puzzle(n // 10)


# Define your helper function here.


def puzzle_iter(n):
    """Return the value of puzzle(n), computed by an iterative process.

    >>> puzzle_iter(7)
    7
    >>> puzzle_iter(52)
    -3
    >>> puzzle_iter(1234)
    2
    """
    "*** YOUR CODE HERE ***"
```

---

## P20. Write the Tests: The Digit at a Position

*Standard · about 12 minutes · [`p20_write_the_tests_the_digit_at_a_position.py`](p20_write_the_tests_the_digit_at_a_position.py)*

Somebody has written a recursive function `digit_at(n, k)`. It takes a
non-negative integer `n` and a position `k`, which is a non-negative
integer too. It should return the digit of `n` that stands at the position
`k`. The positions are counted from the right and start at 0: the last
digit of `n` stands at position 0, the digit to its left at position 1,
and so on. If `n` has no digit at the position `k`, the result is `None`.
The number 0 has one digit, the digit 0.

You do not see this function, and you do not write it. You write the tests
that decide whether it is right.

One test is one call of the given function `expect`. The call
`expect(7207, 0, 7)` says: "for the number 7207 and the position 0, the
right result is 7". Write your tests in the body of `my_tests`, at most 6
of them.

The hidden tests try your tests on several versions of `digit_at`. All of
them are wrong: each returns a wrong result for at least one number and
one position. Your tests *catch* a wrong version if one of them asks for a
number and a position for which the version is wrong. You earn points for
every wrong version that your tests catch.

So do not ask which numbers are typical. Ask where somebody who writes
this function as a recursion could make a mistake: in a base case, in the
order of two base cases, or in the step to the smaller problem. Think of
the two ends of the number, of the positions that hold no digit, and of
the smallest numbers. Then put your tests there.

- The first argument of `expect` is an integer from 0 to 999999, the
  second is an integer from 0 to 9, and the third is the right result for
  the two: a digit, or `None`. A test that expects a wrong result catches
  nothing and costs points: it would reject a function that is right.
- Only your first 6 tests count. Of two tests for the same number and the
  same position, only the first counts.

```python
def expect(n, k, result):
    """Say that digit_at(n, k) should return result. (Given.)

    Here the function only displays the test. The hidden tests replace it
    by a function that collects your tests.

    >>> expect(7207, 0, 7)
    position 0 of 7207 should give 7
    >>> expect(5385, 0, 5)
    position 0 of 5385 should give 5
    """
    print("position", k, "of", n, "should give", result)


def my_tests():
    """Test digit_at: call expect once for each test, at most 6 times."""
    "*** YOUR CODE HERE ***"
```

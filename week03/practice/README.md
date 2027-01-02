# Week 3 Practice — Iteration

17 ungraded problems. Work on as many as you can; the examinations use problems of the same style and the same four levels.

## How to work on a problem

1. Open the starter file and read the statement at the top.
2. Replace `"*** YOUR CODE HERE ***"` with your own code. Use only the Python features introduced in the lectures so far.
3. Run the examples in the docstrings:

   ```sh
   python3 -m doctest p01_sum_to_n.py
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
| 1 | [Sum to N](#p01-sum-to-n) | Fundamental | 5 | [`p01_sum_to_n.py`](p01_sum_to_n.py) |
| 2 | [Factorial](#p02-factorial) | Fundamental | 6 | [`p02_factorial.py`](p02_factorial.py) |
| 3 | [Count the Digits](#p03-count-the-digits) | Fundamental | 8 | [`p03_count_the_digits.py`](p03_count_the_digits.py) |
| 4 | [Power by Repeated Multiplication](#p04-power-by-repeated-multiplication) | Fundamental | 8 | [`p04_power_by_multiplication.py`](p04_power_by_multiplication.py) |
| 5 | [Fix the Loop](#p05-fix-the-loop) | Fundamental | 8 | [`p05_fix_the_loop.py`](p05_fix_the_loop.py) |
| 6 | [Sum of Digits](#p06-sum-of-digits) | Standard | 12 | [`p06_sum_of_digits.py`](p06_sum_of_digits.py) |
| 7 | [Reverse a Number](#p07-reverse-a-number) | Standard | 12 | [`p07_reverse_a_number.py`](p07_reverse_a_number.py) |
| 8 | [Greatest Common Divisor](#p08-greatest-common-divisor) | Standard | 12 | [`p08_greatest_common_divisor.py`](p08_greatest_common_divisor.py) |
| 9 | [Fibonacci](#p09-fibonacci) | Standard | 12 | [`p09_fibonacci.py`](p09_fibonacci.py) |
| 10 | [Find and Fix: Primality Test](#p10-find-and-fix-primality-test) | Standard | 12 | [`p10_find_and_fix_primality_test.py`](p10_find_and_fix_primality_test.py) |
| 11 | [Palindromic Number](#p11-palindromic-number) | Intermediate | 20 | [`p11_palindromic_number.py`](p11_palindromic_number.py) |
| 12 | [Square Root by Newton's Method](#p12-square-root-by-newtons-method) | Intermediate | 25 | [`p12_newton_square_root.py`](p12_newton_square_root.py) |
| 13 | [The N-th Prime](#p13-the-n-th-prime) | Intermediate | 20 | [`p13_nth_prime.py`](p13_nth_prime.py) |
| 14 | [Largest Prime Factor](#p14-largest-prime-factor) | Intermediate | 25 | [`p14_largest_prime_factor.py`](p14_largest_prime_factor.py) |
| 15 | [Fast Modular Exponentiation](#p15-fast-modular-exponentiation) | Challenging | 30 | [`p15_fast_modular_exponentiation.py`](p15_fast_modular_exponentiation.py) |
| 16 | [Integer Square Root](#p16-integer-square-root) | Challenging | 30 | [`p16_integer_square_root.py`](p16_integer_square_root.py) |
| 17 | [Write the Tests: Counting a Digit](#p17-write-the-tests-counting-a-digit) | Standard | 12 | [`p17_write_the_tests_counting_a_digit.py`](p17_write_the_tests_counting_a_digit.py) |

---

## P01. Sum to N

*Fundamental · about 5 minutes · [`p01_sum_to_n.py`](p01_sum_to_n.py)*

Write a function `sum_to(n)` that returns the sum of the integers from 1 to
`n`, that is, 1 + 2 + ... + n.

`n` is a non-negative integer. A sum of no numbers is 0, so `sum_to(0)` is 0.

**Restrictions**

- Use a `while` loop.
- Do not use recursion; no function may call itself.

```python
def sum_to(n):
    """Return the sum of the integers from 1 to n.

    >>> sum_to(4)
    10
    >>> sum_to(1)
    1
    >>> sum_to(0)
    0
    """
    "*** YOUR CODE HERE ***"
```

---

## P02. Factorial

*Fundamental · about 6 minutes · [`p02_factorial.py`](p02_factorial.py)*

The factorial of a non-negative integer `n`, written n!, is the product of
the integers from 1 to `n`. For example, 5! = 1 * 2 * 3 * 4 * 5 = 120. A
product of no numbers is 1, so 0! is 1.

Write a function `factorial(n)` that returns n!. `n` is a non-negative
integer.

**Restrictions**

- Do not use recursion; no function may call itself.
- Do not import anything.

```python
def factorial(n):
    """Return n!, the product of the integers from 1 to n.

    >>> factorial(5)
    120
    >>> factorial(1)
    1
    >>> factorial(0)
    1
    """
    "*** YOUR CODE HERE ***"
```

---

## P03. Count the Digits

*Fundamental · about 8 minutes · [`p03_count_the_digits.py`](p03_count_the_digits.py)*

Write a function `count_digits(n)` that returns the number of decimal digits
of `n`.

`n` is a non-negative integer of any size. The number 0 has one digit.

**Restrictions**

- Do not use `str`.
- Do not use recursion; no function may call itself.
- Do not import anything.

```python
def count_digits(n):
    """Return the number of decimal digits of the non-negative integer n.

    >>> count_digits(2027)
    4
    >>> count_digits(7)
    1
    >>> count_digits(0)
    1
    """
    "*** YOUR CODE HERE ***"
```

---

## P04. Power by Repeated Multiplication

*Fundamental · about 8 minutes · [`p04_power_by_multiplication.py`](p04_power_by_multiplication.py)*

Write a function `power(b, n)` that returns `b` raised to the power `n`: the
product of `n` factors that are all equal to `b`.

`b` is any number, and `n` is a non-negative integer. A product of no factors
is 1, so `power(b, 0)` is 1 for every `b`.

**Restrictions**

- Do not use the `**` operator.
- Do not use `pow`.
- Do not use recursion; no function may call itself.
- Do not import anything.

```python
def power(b, n):
    """Return b raised to the power n, for a non-negative integer n.

    >>> power(2, 10)
    1024
    >>> power(-2, 3)
    -8
    >>> power(3, 0)
    1
    """
    "*** YOUR CODE HERE ***"
```

---

## P05. Fix the Loop

*Fundamental · about 8 minutes · [`p05_fix_the_loop.py`](p05_fix_the_loop.py)*

The function `count_multiples(n, d)` is meant to return how many of the
integers 1, 2, ..., `n` are multiples of `d`. Both arguments are positive
integers.

The first example in its docstring passes, but the second one fails. Find the
bug in the loop and repair it. Trace the failing call with a state table
before you change anything.

**Restrictions**

- Use a `while` loop.
- Do not use recursion; no function may call itself.

```python
def count_multiples(n, d):
    """Return how many of the integers 1, 2, ..., n are multiples of d.

    >>> count_multiples(10, 3)
    3
    >>> count_multiples(12, 3)
    4
    """
    count = 0
    k = 1
    while k < n:
        if k % d == 0:
            count = count + 1
        k = k + 1
    return count
```

---

## P06. Sum of Digits

*Standard · about 12 minutes · [`p06_sum_of_digits.py`](p06_sum_of_digits.py)*

The digit sum of a non-negative integer is the sum of its decimal digits.
Define two functions.

- `sum_digits(n)` returns the digit sum of `n`.
- `digital_root(n)` replaces `n` by its digit sum, again and again, until a
  single digit is left, and returns that digit. It must use `sum_digits`.

For example, the digit sum of 9875 is 29, the digit sum of 29 is 11, and the
digit sum of 11 is 2. So `digital_root(9875)` is 2.

`n` is a non-negative integer of any size.

**Restrictions**

- Do not use `str`.
- Your solution must use `sum_digits`.
- Do not use recursion; no function may call itself.

```python
def sum_digits(n):
    """Return the sum of the decimal digits of the non-negative integer n.

    >>> sum_digits(2027)
    11
    >>> sum_digits(0)
    0
    """
    "*** YOUR CODE HERE ***"


def digital_root(n):
    """Return the single digit reached by taking digit sums repeatedly.

    >>> digital_root(9875)
    2
    >>> digital_root(7)
    7
    """
    "*** YOUR CODE HERE ***"
```

---

## P07. Reverse a Number

*Standard · about 12 minutes · [`p07_reverse_a_number.py`](p07_reverse_a_number.py)*

Write a function `reverse_number(n)` that returns the number whose decimal
digits are the digits of `n` in reverse order.

`n` is a non-negative integer with any number of digits. The result is an
ordinary number, so zeros that would come first disappear: reversing 1200
gives 21.

**Restrictions**

- Do not use `str`.
- Do not use recursion; no function may call itself.

```python
def reverse_number(n):
    """Return the number formed by the digits of n in reverse order.

    >>> reverse_number(2027)
    7202
    >>> reverse_number(1200)
    21
    >>> reverse_number(7)
    7
    """
    "*** YOUR CODE HERE ***"
```

---

## P08. Greatest Common Divisor

*Standard · about 12 minutes · [`p08_greatest_common_divisor.py`](p08_greatest_common_divisor.py)*

The greatest common divisor of two integers is the largest integer that
divides both of them. Write a function `gcd(a, b)` that computes it with
Euclid's algorithm: as long as `b` is not zero, replace the pair `a`, `b` by
the pair `b`, `a % b`. When `b` is zero, `a` is the answer.

`a` and `b` are non-negative integers of any size. By this rule `gcd(a, 0)`
is `a`, and `gcd(0, 0)` is 0.

**Restrictions**

- Do not use recursion; no function may call itself.
- Do not import anything.

```python
def gcd(a, b):
    """Return the greatest common divisor of the non-negative integers a and b.

    >>> gcd(206, 40)
    2
    >>> gcd(12, 18)
    6
    >>> gcd(17, 5)
    1
    >>> gcd(9, 0)
    9
    """
    "*** YOUR CODE HERE ***"
```

---

## P09. Fibonacci

*Standard · about 12 minutes · [`p09_fibonacci.py`](p09_fibonacci.py)*

The Fibonacci numbers are 0, 1, 1, 2, 3, 5, 8, 13, 21, and so on. The first
two are 0 and 1, and each later number is the sum of the two numbers before
it.

Write a function `fib(n)` that returns the Fibonacci number at position `n`,
counting from zero: `fib(0)` is 0, `fib(1)` is 1, and `fib(7)` is 13.

`n` is a non-negative integer.

**Restrictions**

- Do not use recursion; no function may call itself.

```python
def fib(n):
    """Return the Fibonacci number at position n, counting from zero.

    >>> fib(0)
    0
    >>> fib(1)
    1
    >>> fib(7)
    13
    >>> fib(10)
    55
    """
    "*** YOUR CODE HERE ***"
```

---

## P10. Find and Fix: Primality Test

*Standard · about 12 minutes · [`p10_find_and_fix_primality_test.py`](p10_find_and_fix_primality_test.py)*

This function is supposed to return whether `n` is a prime number, but it has
a bug:

```python
def is_prime(n):
    if n < 2:
        return False
    d = 2
    while d * d < n:
        if n % d == 0:
            return False
        d = d + 1
    return True
```

Do two things.

1. Bind the name `counterexample` to an integer from 0 to 1000 for which
   `is_prime` returns the wrong answer. For most arguments the buggy function
   is right, so choose with care.
2. Write `fixed_is_prime(n)`, which returns the correct answer for every
   non-negative integer `n`. Keep the idea of the loop. A prime with twelve
   digits must still be recognised well within the time limit, so the repaired
   loop must also stop at the square root of `n`.

**Restrictions**

- Do not use recursion; no function may call itself.
- Do not import anything.

```python
counterexample = 0


def fixed_is_prime(n):
    """Return whether the non-negative integer n is a prime number.

    >>> fixed_is_prime(2)
    True
    >>> fixed_is_prime(15)
    False
    >>> fixed_is_prime(97)
    True
    >>> fixed_is_prime(1)
    False
    """
    "*** YOUR CODE HERE ***"
```

---

## P11. Palindromic Number

*Intermediate · about 20 minutes · [`p11_palindromic_number.py`](p11_palindromic_number.py)*

A palindromic number reads the same from left to right and from right to
left: 7, 44, 505, and 12321 are palindromic. 120 is not, because a number
does not start with 0. Define three functions.

- `reverse_number(n)` returns the number whose decimal digits are the digits
  of `n` in reverse order. Zeros that would come first disappear: the reverse
  of 120 is 21.
- `is_palindrome(n)` returns whether `n` is palindromic. It must use
  `reverse_number`.
- `next_palindrome(n)` returns the smallest palindromic number that is
  greater than `n`. It must use `is_palindrome`.

`n` is a non-negative integer. For `next_palindrome` it has at most nine
digits.

**Restrictions**

- Do not use `str`.
- Your solution must use `reverse_number`.
- Your solution must use `is_palindrome`.
- Do not use recursion; no function may call itself.

```python
def reverse_number(n):
    """Return the number formed by the digits of n in reverse order.

    >>> reverse_number(2027)
    7202
    >>> reverse_number(120)
    21
    """
    "*** YOUR CODE HERE ***"


def is_palindrome(n):
    """Return whether n reads the same in both directions.

    >>> is_palindrome(12321)
    True
    >>> is_palindrome(120)
    False
    """
    "*** YOUR CODE HERE ***"


def next_palindrome(n):
    """Return the smallest palindromic number that is greater than n.

    >>> next_palindrome(120)
    121
    >>> next_palindrome(99)
    101
    """
    "*** YOUR CODE HERE ***"
```

---

## P12. Square Root by Newton's Method

*Intermediate · about 25 minutes · [`p12_newton_square_root.py`](p12_newton_square_root.py)*

Newton's method computes the square root of a positive number `x` by
improving a guess again and again. If `guess` is an approximation of the
square root, the average of `guess` and `x / guess` is a better one.

Define three functions.

- `improve(guess, x)` returns the better guess: the average of `guess` and
  `x / guess`.
- `good_enough(guess, x)` returns whether `guess` is accurate enough: the
  difference between `guess * guess` and `x`, taken without its sign, is at
  most one millionth of `x`.
- `sqrt_newton(x)` starts with the guess 1.0 and improves it until it is good
  enough. It returns the first guess that is good enough. It must use the
  other two functions.

`x` and `guess` are positive numbers. The result of `sqrt_newton` is accepted
if it differs from the exact square root by at most one millionth of the
exact square root.

**Restrictions**

- Do not use the `**` operator.
- Your solution must use `improve`.
- Your solution must use `good_enough`.
- Do not use recursion; no function may call itself.
- Do not import anything.

```python
def improve(guess, x):
    """Return a better approximation of the square root of x than guess.

    >>> improve(1.0, 2)
    1.5
    >>> improve(2.0, 9)
    3.25
    """
    "*** YOUR CODE HERE ***"


def good_enough(guess, x):
    """Return whether guess * guess differs from x by at most a millionth of x.

    >>> good_enough(1.5, 2)
    False
    >>> good_enough(1.4142136, 2)
    True
    """
    "*** YOUR CODE HERE ***"


def sqrt_newton(x):
    """Return an approximation of the square root of the positive number x.

    >>> round(sqrt_newton(2), 5)
    1.41421
    >>> round(sqrt_newton(144), 5)
    12.0
    """
    "*** YOUR CODE HERE ***"
```

---

## P13. The N-th Prime

*Intermediate · about 20 minutes · [`p13_nth_prime.py`](p13_nth_prime.py)*

A prime number is an integer greater than 1 that has no divisors other than 1
and itself. In increasing order, the prime numbers are 2, 3, 5, 7, 11, 13,
and so on. Define two functions.

- `is_prime(n)` returns whether the integer `n` is prime. `n` is a
  non-negative integer.
- `nth_prime(n)` returns the prime at position `n` of this list, counting
  from 1: `nth_prime(1)` is 2 and `nth_prime(6)` is 13. It must use
  `is_prime`. `n` is a positive integer, at most 10000.

The 10000th prime must be found within the time limit, so `is_prime` cannot
afford to try every smaller number as a divisor. A divisor whose square is
larger than `n` need not be tried.

**Restrictions**

- Your solution must use `is_prime`.
- Do not use recursion; no function may call itself.
- Do not import anything.

```python
def is_prime(n):
    """Return whether the non-negative integer n is a prime number.

    >>> is_prime(13)
    True
    >>> is_prime(15)
    False
    """
    "*** YOUR CODE HERE ***"


def nth_prime(n):
    """Return the n-th prime number, where the first prime is 2.

    >>> nth_prime(1)
    2
    >>> nth_prime(6)
    13
    """
    "*** YOUR CODE HERE ***"
```

---

## P14. Largest Prime Factor

*Intermediate · about 25 minutes · [`p14_largest_prime_factor.py`](p14_largest_prime_factor.py)*

Every integer greater than 1 is a product of prime numbers, its prime
factors. For example, 360 = 2 * 2 * 2 * 3 * 3 * 5, so the prime factors of
360 are 2, 3, and 5.

Write a function `largest_prime_factor(n)` that returns the largest prime
factor of `n`. A prime number is its own largest prime factor.

`n` is an integer with 2 <= n <= 999999999999, so it has at most twelve
digits. Trying every number up to `n` as a divisor is far too slow for a
prime with twelve digits. Divide each factor out of `n` as soon as you find
it, and think about when the search can stop.

**Restrictions**

- Do not use recursion; no function may call itself.
- Do not import anything.

```python
def largest_prime_factor(n):
    """Return the largest prime factor of the integer n, for n >= 2.

    >>> largest_prime_factor(360)
    5
    >>> largest_prime_factor(91)
    13
    >>> largest_prime_factor(13)
    13
    """
    "*** YOUR CODE HERE ***"
```

---

## P15. Fast Modular Exponentiation

*Challenging · about 30 minutes · [`p15_fast_modular_exponentiation.py`](p15_fast_modular_exponentiation.py)*

Write a function `mod_power(b, n, m)` that returns the remainder of `b` to the
power `n` when it is divided by `m`.

`b` and `n` are non-negative integers, and `m` is a positive integer. The
exponent `n` may have twenty digits. Multiplying `n` times is then far too
slow, and the power itself is far too large to compute. Use successive
squaring instead:

- if `n` is even, `b` to the power `n` is the square of `b`, raised to the
  power `n // 2`;
- if `n` is odd, `b` to the power `n` is `b` times `b` to the power `n - 1`.

Keep three state variables `a`, `b`, and `n`. Update them so that the value
of `a` times `b` to the power `n`, taken modulo `m`, is the same after every
pass as before it. When `n` is 0, this value is `a` modulo `m`, and it is the
answer. Take the remainder modulo `m` after every multiplication, so that no
number becomes larger than `m * m`.

**Restrictions**

- Do not use the `**` operator.
- Do not use `pow`.
- Do not use recursion; no function may call itself.
- Do not import anything.

```python
def mod_power(b, n, m):
    """Return the remainder of b to the power n when divided by m.

    >>> mod_power(2, 10, 1000)
    24
    >>> mod_power(3, 4, 5)
    1
    >>> mod_power(7, 0, 13)
    1
    >>> mod_power(2, 100, 1000000007)
    976371285
    """
    "*** YOUR CODE HERE ***"
```

---

## P16. Integer Square Root

*Challenging · about 30 minutes · [`p16_integer_square_root.py`](p16_integer_square_root.py)*

The integer square root of a non-negative integer `n` is the largest integer
`r` whose square is not larger than `n`. For example, the integer square root
of 17 is 4, because 4 * 4 = 16 is not larger than 17, and 5 * 5 = 25 is.

Write a function `integer_sqrt(n)` that returns the integer square root of
`n`. The argument may have seventy digits. Trying r = 0, 1, 2, ... in turn is
then far too slow, and floats are not exact enough. Use integers only, and
search by bisection:

- keep two integers `low` and `high` such that `low * low <= n` and
  `n < high * high`;
- in every pass, take the integer in the middle of the two, and move either
  `low` or `high` to it, so that both conditions stay true;
- stop when `high` is `low + 1`. Then `low` is the answer.

**Restrictions**

- Do not use the `/` operator.
- Do not use the `**` operator.
- Do not use `pow`.
- Do not use recursion; no function may call itself.
- Do not import anything.

```python
def integer_sqrt(n):
    """Return the largest integer whose square is not larger than n.

    >>> integer_sqrt(17)
    4
    >>> integer_sqrt(16)
    4
    >>> integer_sqrt(0)
    0
    >>> integer_sqrt(1000000)
    1000
    """
    "*** YOUR CODE HERE ***"
```

---

## P17. Write the Tests: Counting a Digit

*Standard · about 12 minutes · [`p17_write_the_tests_counting_a_digit.py`](p17_write_the_tests_counting_a_digit.py)*

Somebody has written a function `count_digit(n, d)`. It takes a
non-negative integer `n` and a digit `d`, which is an integer from 0 to 9.
It should return how often the digit `d` occurs among the decimal digits
of `n`. A digit may occur several times, also side by side, and it may not
occur at all. The number 0 has one digit, the digit 0.

You do not see this function, and you do not write it. You write the tests
that decide whether it is right.

One test is one call of the given function `expect`. The call
`expect(1234, 3, 1)` says: "for the number 1234 and the digit 3, the right
result is 1". Write your tests in the body of `my_tests`, at most 6 of
them.

The hidden tests try your tests on several versions of `count_digit`. All
of them are wrong: each returns a wrong result for at least one number and
one digit. Your tests *catch* a wrong version if one of them asks for a
number and a digit for which the version is wrong. You earn points for
every wrong version that your tests catch.

So do not ask which numbers are typical. Ask where somebody who writes
this function with a loop could make a mistake. Think of the place where
the digit stands in the number, of how often it occurs, and of the
smallest numbers. Then put your tests there.

- The first argument of `expect` is an integer from 0 to 999999, the
  second is an integer from 0 to 9, and the third is the right result for
  the two. A test that expects a wrong result catches nothing and costs
  points: it would reject a function that is right.
- Only your first 6 tests count. Of two tests for the same number and the
  same digit, only the first counts.

```python
def expect(n, d, result):
    """Say that count_digit(n, d) should return result. (Given.)

    Here the function only displays the test. The hidden tests replace it
    by a function that collects your tests.

    >>> expect(1234, 3, 1)
    the digit 3 in 1234 should give 1
    >>> expect(5068, 6, 1)
    the digit 6 in 5068 should give 1
    """
    print("the digit", d, "in", n, "should give", result)


def my_tests():
    """Test count_digit: call expect once for each test, at most 6 times."""
    "*** YOUR CODE HERE ***"
```

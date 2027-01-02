# Week 3 Lecture Notes — Iteration

> Part I · Elements of Programming · Reading: *Composing Programs* 1.5
> (Iteration); *SICP* 1.1.7, 1.2.1, 1.2.5, and 1.2.6

---

## Student route

- **Core:** trace a `while` loop with a state table; write loops that count,
  accumulate, process digits, and search; design a loop from its state
  variables, its update rule, and its stopping condition.
- **Practice:** work through the [Week 3 practice problems](../practice/README.md).
  Their four levels are those of an examination: problems 1–5 are
  Fundamental, like its Problem 1; problems 6–10 are Standard, like
  Problem 2; problems 11–14 are Intermediate, like Problem 3; and
  problems 15–16 are Challenging, like Problem 4. The minimum is
  problems 1–10. But Problems 3 and 4 of an examination carry 6 of its 10
  points, so go on to problems 11–16 when you can. Problem 17 asks for
  tests, not for a function: you write the tests that tell a right function
  from wrong ones (Standard). The [examples](../examples/) are complete
  programs that you can run and change.
- **Review:** solve two earlier problems again, without looking at your old
  solutions:
  [Swap Two Digits](../../week01/practice/README.md#p09-swap-two-digits)
  (Week 1, problem 9: taking a number apart into digits and building a new
  one) and [Leap Year](../../week02/practice/README.md#p06-leap-year)
  (Week 2, problem 6: a rule with exceptions as one boolean expression). On
  the website, **Start over** gives the empty starter back.
- **Supporting ideas:** the exact wording of a loop invariant, the mathematics
  behind Newton's method, and the unsolved Collatz problem matter
  less this week than tracing and designing loops.
- **Lisp connection:** boxes marked *Lisp connection* show how SICP writes the
  same processes in Scheme, a language without a `while` statement. They are
  not examined.

**Examinations.** Exam 1 takes place this week. It covers Weeks 1 and 2 only.
The material of this lecture is examined in Exam 2, next week.

---

## Learning objectives

By the end of this lecture, you should be able to:

1. Trace a `while` loop with a state table and predict what it computes.
2. Write loops that count and accumulate, using rebinding, augmented
   assignment, and multiple assignment correctly.
3. Design a loop from its state variables, their initial values, the update
   rule, and the stopping condition.
4. State a loop invariant, use it to explain why a loop is correct, and argue
   that the loop terminates.
5. Recognise and repair the classic loop mistakes: off-by-one errors, missing
   updates, and wrong initial values.
6. Describe an iterative process in the sense of SICP, and write one for
   factorials, square roots, greatest common divisors, and primality.
7. Count the passes of a loop, and compare two loops for the same problem.

---

## Three-hour plan

| Hour | Main question | In-class production |
|------|---------------|---------------------|
| 1 | How does a program repeat a step? | Trace loops with state tables; write counting and accumulating loops |
| 2 | How do we design a loop, and how do we know that it is right? | Design a digit loop from a recipe; find the bugs in broken loops |
| 3 | What does a loop look like as a process? | Trace Newton's method and Euclid's algorithm; count their steps |

As before, each hour has short **Try it now** exercises. Predict on paper
first, then run the code. Open **Reveal solution** only after an attempt.

---

## Hour 1 — Repetition and state

### 1. Why repetition?

Every function we have written so far does a fixed amount of work.
`square(x)` performs one multiplication, whatever `x` is. A conditional
chooses a branch, but no statement is executed more than once in a call.

Many computations are not like that. Adding the integers from 1 to `n` takes
`n` additions. Deciding whether `n` is prime may take many trial divisions.
The amount of work depends on the argument, so no expression with a fixed
number of operators can describe it. We need a way to say *do this step
again and again, until the work is finished*. Repeating a step is called
**iteration**, and this week's tool for it is the `while` statement.

Iteration is also where the reading skill of Week 1 is tested hardest. A loop
of five lines can perform a million steps, and you cannot check a million
steps one by one. You have to understand what *every* step does. This lecture
gives you three tools: the state table, the loop invariant, and the step count.

### 2. Rebinding a name

An assignment evaluates its right side and then binds the name on its left
(Week 1). Nothing says that the name must be new:

```python
>>> total = 0
>>> total = total + 5
>>> total
5
>>> total = total + 7
>>> total
12
```

Read `total = total + 5` as an instruction, not as an equation. As an
equation it would be false for every number. As an instruction it is clear:
evaluate `total + 5` with the current value of `total`, then bind `total` to
the result. We say that `total` is **rebound**.

A name whose value changes while a computation goes on is a **state
variable**. The values of all the state variables at one moment are the
**state** of the computation. A loop makes progress by rebinding them.

### 3. The `while` statement

```python
>>> k = 1
>>> while k <= 3:
...     print(k)
...     k = k + 1
...
1
2
3
>>> k
4
```

The prompt changes to `...` while Python waits for the rest of a statement
that takes several lines. An empty line ends it. The first line holds the
**condition**, `k <= 3`. The indented lines are the **body**.

> **Execution rule for `while` statements**
>
> 1. Evaluate the condition.
> 2. If it is true, execute the whole body, then go back to step 1.
>    If it is false, skip the body. The statement is finished.

One execution of the body is called a **pass** (another word is
*iteration*). The rule has three consequences.

- **The condition is tested only between passes.** Once a pass starts, the
  whole body is executed, even if the condition becomes false in the middle.
  That is why `k` is 4 after the loop above, not 3.
- **There may be no pass at all.** If the condition is false at the start,
  the body is never executed.
- **The body must change something that the condition depends on.**
  Otherwise the condition stays true and the loop never ends. Above,
  `k = k + 1` does that job.

<!-- figure: trace
view: frames
program:
    k = 1
    while k <= 3:
        print(k)
        k = k + 1
    print(k)
-->

Loops usually live inside functions. Here is the sum of the integers from 1
to `n`:

```python
def sum_to(n):
    """Return the sum 1 + 2 + ... + n."""
    total = 0
    k = 1
    while k <= n:
        total = total + k
        k = k + 1
    return total
```

```python
>>> sum_to(4)
10
>>> sum_to(100)
5050
>>> sum_to(0)
0
```

`sum_to` has two state variables. `k` is the next number to add, and `total`
is the sum of the numbers added so far. The `return` statement is not
indented under the `while`, so it is not part of the body. It is executed
once, after the loop has finished.

> **Lisp connection.** Scheme, as SICP uses it in its first two chapters, has
> no `while` statement and no way to rebind a name. Repetition is written as
> a procedure that calls itself with new arguments. The two notations
> describe the same computations; section 12 puts them side by side.

### 4. Tracing a loop: the state table

To understand a loop, write down the state after every pass. For `sum_to(4)`:

```text
                   total    k    k <= 4 ?
before the loop      0      1    True
after pass 1         1      2    True
after pass 2         3      3    True
after pass 3         6      4    True
after pass 4        10      5    False   → the loop ends; return 10
```

Each row shows the state at a moment when the condition is evaluated. To get
from one row to the next, execute the body once with the values of that row.

This is a **state table**. It does for loops what the expression tree did for
nested calls: it puts the whole computation on paper. Whenever a loop
surprises you, draw its state table for a small argument.

All of this happens in one frame. The call `sum_to(4)` creates one local
frame with the names `n`, `total`, and `k`. The loop creates no new frames.
It rebinds `total` and `k` in that one frame, again and again. A state table
is a film of a frame.

<!-- figure: trace
view: table
function: sum_to
run: print(sum_to(4))
run: print(sum_to(6))
run: print(sum_to(0))
-->

#### Try it now [Core live] — trace a loop (5 minutes)

Draw the state table for the call `mystery(4)`. What does `mystery(n)` compute
in general? What is `mystery(0)`?

```python
def mystery(n):
    result = 1
    k = 0
    while k < n:
        result = result * 2
        k = k + 1
    return result
```

<details>
<summary>Reveal solution</summary>

```text
                   result   k    k < 4 ?
before the loop       1     0    True
after pass 1          2     1    True
after pass 2          4     2    True
after pass 3          8     3    True
after pass 4         16     4    False   → return 16
```

```python
>>> mystery(4)
16
>>> mystery(0)
1
```

In every row, `result` is 2 to the power `k`. The loop ends when `k` equals
`n`, so `mystery(n)` returns 2 to the power `n`. For `mystery(0)` the
condition `0 < 0` is false at once, and the initial value 1 is returned. That
is the right answer: 2 to the power 0 is 1.

</details>

### 5. Two patterns: counting and accumulating

Most loops are built from two patterns, and `sum_to` contains both.

A **counting loop** makes a name run through consecutive integers. In
`sum_to`, the counter `k` starts at 1, the loop continues `while k <= n`, and
every pass ends with `k = k + 1`. The body is executed exactly `n` times,
with `k` equal to 1, 2, ..., `n`. Another common form starts with `k = 0` and
continues `while k < n`. It also makes `n` passes, with `k` equal to
0, 1, ..., `n - 1`. Choose one form on purpose, and check it with `n` equal
to 0 and to 1.

An **accumulating loop** builds a result step by step in a name that starts
at a neutral value: 0 for a sum, 1 for a product.

```python
def factorial(n):
    """Return n!, the product 1 * 2 * ... * n.

    >>> factorial(5)
    120
    >>> factorial(0)
    1
    """
    product = 1
    k = 1
    while k <= n:
        product = product * k
        k = k + 1
    return product
```

`factorial(0)` is 1, as mathematics requires. The loop makes no pass, and the
initial value is returned. This gives a useful test for any initial value:
*if the loop makes no pass at all, is the initial value the right answer?*

The two patterns combine with the conditionals of Week 2. This function
counts only the numbers that pass a test:

```python
def count_divisors(n):
    """Return the number of positive divisors of the positive integer n.

    >>> count_divisors(12)
    6
    >>> count_divisors(7)
    2
    """
    count = 0
    d = 1
    while d <= n:
        if n % d == 0:
            count = count + 1
        d = d + 1
    return count
```

Look at the indentation. `count = count + 1` belongs to the `if`: it is
executed only when `d` divides `n`. `d = d + 1` belongs to the `while` but not
to the `if`: it is executed in every pass. Indenting it one level deeper
would be a serious bug, and section 11 shows what happens.

> **Supporting.** Python has a second loop statement, `for`, which runs
> through the elements of a sequence. It arrives in Week 7, together with
> sequences. Everything that a `for` loop does can be written with `while`,
> and `while` shows the state of a computation more plainly. This week, use
> `while` only.

#### Try it now [Core live] — two small loops (8 minutes)

1. Define `sum_odd(n)`, which returns the sum of the odd numbers from 1 to
   `n`. For example, `sum_odd(7)` is 1 + 3 + 5 + 7 = 16, and `sum_odd(8)` is
   also 16.
2. Define `largest_power_of_two(n)`, which returns the largest power of 2
   that is not larger than the positive integer `n`. For example,
   `largest_power_of_two(100)` is 64.

<details>
<summary>Reveal solution</summary>

```python
def sum_odd(n):
    total = 0
    k = 1
    while k <= n:
        total = total + k
        k = k + 2
    return total

def largest_power_of_two(n):
    power = 1
    while power * 2 <= n:
        power = power * 2
    return power
```

```python
>>> sum_odd(7)
16
>>> sum_odd(8)
16
>>> largest_power_of_two(100)
64
>>> largest_power_of_two(64)
64
```

In `sum_odd` the counter goes up in steps of 2, so it visits only odd
numbers. The second function is not a counting loop: nobody knows in advance
how many passes it will make. Its condition looks one step *ahead*. With
`while power <= n` the loop would make one pass too many and return 128 for
the argument 100.

</details>

### 6. Shorter ways to rebind

**Augmented assignment.** Updating a name with its own value is so common
that Python has a short form for it:

```python
>>> total = 10
>>> total += 5
>>> total *= 2
>>> total
30
```

`total += 5` means `total = total + 5`. There is such a form for every
arithmetic operator: `-=`, `*=`, `//=`, `%=`, and so on. From here on we
write `k += 1` in our loops.

**Multiple assignment.** One statement can bind several names:

```python
>>> a, b = 1, 2
>>> a, b = b, a
>>> print(a, b)
2 1
```

> **Execution rule for multiple assignment**
>
> 1. Evaluate *all* the expressions to the right of `=`, from left to right.
> 2. Then bind the names on the left to these values, in the same order.

Every right side is evaluated before any name is rebound. That is why
`a, b = b, a` exchanges two values. The two statements `a = b` and `b = a`
cannot do it: after `a = b`, the old value of `a` is gone.

Multiple assignment is the natural way to update state variables that depend
on each other. The **Fibonacci numbers** are 0, 1, 1, 2, 3, 5, 8, 13, ...:
after the first two, each number is the sum of the two before it. To walk
along the sequence, a loop remembers two neighbouring numbers:

```python
def fib(n):
    """Return the Fibonacci number at position n, where fib(0) is 0.

    >>> fib(5)
    5
    >>> fib(7)
    13
    """
    a, b = 0, 1
    k = 0
    while k < n:
        a, b = b, a + b
        k += 1
    return a
```

```text
                   a    b    k    k < 5 ?
before the loop    0    1    0    True
after pass 1       1    1    1    True
after pass 2       1    2    2    True
after pass 3       2    3    3    True
after pass 4       3    5    4    True
after pass 5       5    8    5    False   → return 5
```

In each pass the new `a` is the old `b`, and the new `b` is the old `a` plus
the old `b`. Both right sides use the *old* values. In every row, `a` is the
Fibonacci number at position `k`, and `b` is the one after it.

Written as two statements, `a = b` and then `b = a + b`, the update would be
wrong. The second statement would see the new `a` and double `b`, and `a`
would run through 1, 2, 4, 8, 16: powers of 2 instead of Fibonacci numbers.
The multiple assignment cannot be written in the wrong order.

---

## Hour 2 — Designing loops

### 7. A recipe for loops

Tracing tells you what a given loop does. Writing a loop is the opposite
task, and it is harder to start. Answer five questions, in this order.

1. **State.** What must be remembered from one pass to the next? Give each
   quantity a name, and say in words what it means.
2. **Start.** What are the values before the first pass, when no work has
   been done?
3. **Update.** How does one pass change each state variable?
4. **Stop.** When is the work finished? The condition of the `while` is the
   opposite: it says when to *continue*.
5. **Result.** Which state variable, or which expression, is the answer?

Let us design a function that adds the digits of a number. Recall from Week 1
that `n % 10` is the last digit of `n`, and that `n // 10` is `n` without it.

| Question | Answer for the digit sum |
|----------|--------------------------|
| State | `n`: the digits that are not yet handled; `total`: the sum of the digits handled so far |
| Start | `n` is the argument; `total` is 0 |
| Update | add the last digit, `n % 10`, to `total`; remove it from `n` with `n // 10` |
| Stop | no digit is left: `n == 0`. So continue while `n > 0` |
| Result | `total` |

```python
def sum_digits(n):
    """Return the sum of the decimal digits of the non-negative integer n.

    >>> sum_digits(2027)
    11
    >>> sum_digits(0)
    0
    """
    total = 0
    while n > 0:
        total += n % 10
        n //= 10
    return total
```

```text
                   n       total   n > 0 ?
before the loop    2027      0     True
after pass 1        202      7     True
after pass 2         20      9     True
after pass 3          2      9     True
after pass 4          0     11     False   → return 11
```

Two things are new here. There is no counter: the data decides the number
of passes, and the loop ends because `n` loses a digit in every pass. And the
parameter `n` is rebound. That is safe, because `n` is a name in the local
frame of this call. After `year = 2027` and `sum_digits(year)`, the name
`year` is still bound to 2027.

#### Try it now [Core live] — design a loop with the recipe (7 minutes)

The digits of the number 1101, read as a *binary* numeral, stand for
1 × 8 + 1 × 4 + 0 × 2 + 1 × 1 = 13. Define `from_binary(n)`, which takes a
non-negative integer written with the digits 0 and 1 only and returns its
value as a binary numeral: `from_binary(1101)` is 13. Answer the five
questions before you write any code.

<details>
<summary>Reveal solution</summary>

- **State:** `n`, the digits not yet handled; `value`, the value of the
  digits handled so far; `weight`, the place value of the next digit.
- **Start:** `n` is the argument, `value` is 0, and `weight` is 1.
- **Update:** add the last digit times `weight` to `value`; double `weight`;
  remove the last digit from `n`.
- **Stop:** when `n == 0`. Continue while `n > 0`.
- **Result:** `value`.

```python
def from_binary(n):
    """Return the value of n read as a binary numeral.

    >>> from_binary(1101)
    13
    >>> from_binary(10000)
    16
    >>> from_binary(0)
    0
    """
    value = 0
    weight = 1
    while n > 0:
        value += n % 10 * weight
        weight *= 2
        n //= 10
    return value
```

Three state variables change in every pass. The digits are handled from the
right, so the place values are 1, 2, 4, 8, ...: `weight` doubles in each
pass. Naming `weight` is the key step of the design. Once the state is
chosen, the body almost writes itself.

</details>

### 8. Searching: stopping early

Some loops look for something, and can stop as soon as they have found it.
Inside a function, a `return` statement ends the call at once, even in the
middle of a loop.

```python
def has_digit(n, d):
    """Return whether the digit d occurs in the positive integer n.

    >>> has_digit(2027, 0)
    True
    >>> has_digit(2027, 5)
    False
    """
    while n > 0:
        if n % 10 == d:
            return True
        n //= 10
    return False
```

There are two ways out of this function. If a digit equals `d`, the answer
is known, and the function returns `True` at once. If the loop runs out of
digits, no digit was equal to `d`, and only then may the function return
`False`.

<!-- figure: trace
view: frames
function: has_digit
run: print(has_digit(2027, 0))
run: print(has_digit(2027, 5))
-->

The classic mistake is to answer "no" too early:

```python
def has_digit_wrong(n, d):
    while n > 0:
        if n % 10 == d:
            return True
        else:
            return False
        n //= 10
    return False
```

```python
>>> has_digit_wrong(2027, 7)
True
>>> has_digit_wrong(2027, 0)
False
```

This function looks at the last digit and nothing else, because both
branches of the `if` end the call. One digit that matches is enough to answer
"yes". *Every* digit must fail before the answer is "no". In a search, the
`return False` belongs after the loop.

### 9. Loops inside loops

The body of a loop may contain any statement, including another loop.

```python
def print_products(n):
    """Print every product i x j with i and j from 1 to n."""
    i = 1
    while i <= n:
        j = 1
        while j <= n:
            print(i, "x", j, "=", i * j)
            j += 1
        i += 1
```

```python
>>> print_products(2)
1 x 1 = 1
1 x 2 = 2
2 x 1 = 2
2 x 2 = 4
```

For each value of `i`, the inner loop runs from start to finish. The
statement `j = 1` is inside the outer loop, so `j` starts again at 1 for
every `i`. The `print` is executed `n` × `n` times.

<!-- figure: trace
view: table
function: print_products
run: print_products(2)
run: print_products(3)
-->

A loop inside a loop is easier to write, to read, and to test when the inner
loop is a function of its own. To count the integers from 1 to 100 whose
digit sum is 10, write a counting loop whose body calls `sum_digits(k)`.
There are then two loops, one inside the other, but you read only one at a
time, and the inner loop has a name, a docstring, and tests of its own. This
is the lesson of Week 1 again: build programs in layers of small functions.

### 10. Why is the loop right? Invariants and termination

A state table shows that a loop works for one argument. To trust it for
*every* argument, say what the state variables mean. For `sum_to`:

> `total` is the sum of the integers from 1 to `k - 1`.

Look back at the state table in section 4. The sentence is true in every
row. A statement about the state variables that is true before the first
pass and after every pass is called a **loop invariant**. An invariant
explains a loop in three steps.

1. **It is true at the start.** `total` is 0 and `k` is 1. The sum of the
   integers from 1 to 0 is a sum of nothing, which is 0.
2. **Every pass keeps it true.** A pass adds `k` to `total` and then adds 1
   to `k`. If `total` was the sum up to `k - 1` before the pass, it is the
   sum up to the new `k - 1` after it.
3. **At the end it gives the result.** The loop ends when `k` is `n + 1`.
   The invariant then says that `total` is the sum from 1 to `n`.

An invariant is a precise statement, so a program can even check it. The sum
of the integers from 1 to `m` is `m * (m + 1) // 2`. With
`assert total == (k - 1) * k // 2` as the first statement of its body, the
loop of `sum_to` would verify its own invariant in every pass.

You will not put assertions into most loops. But before you trust a loop,
you should be able to *say* its invariant: one sentence for each state
variable that tells what it means. If you cannot say it, you do not yet
understand the loop. When you read a loop that someone else wrote, or that
was generated for you, the invariant is the first thing to ask for.

**Termination.** A loop with a correct invariant is still useless if it
never ends. To argue that a loop terminates, find a quantity that

- is a non-negative integer, and
- becomes smaller in every pass.

Such a quantity cannot go on decreasing forever, so the loop must stop. For
`sum_to` and `factorial` it is `n - k + 1`, the number of passes still to
make. For `sum_digits` and `has_digit` it is `n` itself, which loses a digit
in every pass.

> **Supporting.** For some loops nobody knows such a quantity. Take a
> positive integer. While it is not 1, halve it if it is even, and otherwise
> multiply it by 3 and add 1. Starting from 27, this loop makes 111 passes
> and climbs as high as 9232 before it comes down to 1. Every starting value
> that anyone has tried reaches 1, but nobody has proved that all of them
> do. This is the *Collatz problem*, open since 1937. The numbers of such a
> sequence are nicknamed *hailstone numbers*, because they rise and fall many
> times before they come down. The example file `while_loops.py` contains the
> loop as `hailstone_steps`.

### 11. Classic mistakes

Loops go wrong in a small number of ways. Learn to recognise them.

**Off by one.** The loop makes one pass too many or one too few.

```python
def sum_to_wrong(n):
    total = 0
    k = 1
    while k < n:
        total += k
        k += 1
    return total
```

```python
>>> sum_to_wrong(4)
6
>>> sum_to_wrong(1)
0
```

The condition should be `k <= n`. To catch this kind of mistake, test a loop
with the smallest arguments. The state table for `sum_to_wrong(1)` has a
single row, and the error has nowhere to hide.

**Missing update.** Nothing in the body changes what the condition depends
on, so the condition stays true. The simplest case is a counting loop
without its `k += 1`. The same bug can hide in the indentation:

```python skip
def count_divisors_forever(n):
    count = 0
    d = 1
    while d <= n:
        if n % d == 0:
            count += 1
            d += 1
    return count
```

Here `d` is updated only when it divides `n`. The call
`count_divisors_forever(4)` never returns. This is an **infinite loop**.
In a terminal, press Ctrl-C to interrupt it; Python stops with the message
`KeyboardInterrupt` and shows the line that it was executing. The website
stops such a program by itself. It says only that the program ran for too
long, and it shows nothing of what the program printed.

To see why a loop does not end, look at the state in every pass. In a
terminal, print the state variables as the first statement of the body. The
program then draws its own state table. With
`print("d =", d, "count =", count)`, the call above displays:

```text
d = 1 count = 0
d = 2 count = 1
d = 3 count = 2
d = 3 count = 2
...
```

The state stops changing. That is the mark of a missing update. On the
website, a live figure draws the same table:

<!-- figure: trace
view: table
program:
    def count_divisors_forever(n):
        count = 0
        d = 1
        while d <= n:
            if n % d == 0:
                count += 1
                d += 1
        return count
run: print(count_divisors_forever(2))
-->

The recorded run, for 2, ends, and its result is right: a bug does not show
for every argument. Press **Edit the program**, change the 2 in the last line
to 4, and press **Trace this program**. Then press **Forward** about twenty
times: after pass 2 the rows stay the same. The figure stops after 1500
steps. You can trace a loop of your own in the same way. Put your function
in place of this one, with a small call in the last line.

A correct loop that makes too many passes is stopped with the same words
(section 16). In a figure, the state of such a loop changes in every pass.

**Wrong initial value.** A product that starts at 0 stays 0, whatever it is
multiplied by. A count that starts at 1 is one too large. Apply the test of
section 5: with no pass at all, is the initial value the right answer?

**Answering too early.** A search returns "no" inside the loop, before every
candidate has been examined (section 8).

| Symptom | Likely cause | How to check |
|---------|--------------|--------------|
| The result is off by one step | `<` instead of `<=`, or a start at 0 instead of 1 | state table for the arguments 0, 1, and 2 |
| The call never returns | an update is missing, or is indented under an `if` | trace a small call in a live figure, or print the state in every pass |
| The result is always 0, or far too large | wrong initial value | with no pass at all, is the initial value right? |
| A search says "no" when the answer is "yes" | a `return` inside the loop that comes too early | which paths through the body end the call? |

#### Try it now [Core live] — find the bug (8 minutes)

Each of these functions has exactly one bug. Find it by tracing a small
call, and repair it. Do not call the second function before you have
repaired it.

```python
def sum_of_squares_to(n):
    """Return 1 * 1 + 2 * 2 + ... + n * n."""
    total = 0
    k = 0
    while k < n:
        total += k * k
        k += 1
    return total

def is_power_of_two(n):
    """Return whether the positive integer n is a power of 2."""
    while n > 1:
        if n % 2 == 1:
            return False
    return True
```

<details>
<summary>Reveal solution</summary>

1. **Off by one.** `k` runs through 0, 1, ..., `n - 1`, so the last square
   is missing: `sum_of_squares_to(3)` returns 0 + 1 + 4 = 5 instead of 14.
   Start at 1 and continue while `k <= n`.
2. **Missing update.** `n` never changes, so for an even `n` greater than 1
   the loop never ends. Halve `n` at the end of every pass.

```python
def sum_of_squares_to(n):
    total = 0
    k = 1
    while k <= n:
        total += k * k
        k += 1
    return total

def is_power_of_two(n):
    while n > 1:
        if n % 2 == 1:
            return False
        n //= 2
    return True
```

```python
>>> sum_of_squares_to(3)
14
>>> is_power_of_two(64)
True
>>> is_power_of_two(48)
False
```

The starting value, the condition, and the body of a loop must agree about
which values of the counter are handled. In the first function they did not.

</details>

---

## Hour 3 — Iterative processes

The first two hours were about writing loops. This hour uses the vocabulary
of SICP to look at what a loop *does* when it runs, in three famous examples.

### 12. Processes and their state

A function is a piece of text. When it is called, it gives rise to a
**process**: the sequence of steps that the computer performs. SICP asks us
to look at the shape of processes, because two functions that return the
same values can give rise to very different processes.

Every loop in this lecture produces a process of one kind. SICP defines it
as follows: an **iterative process** is one whose state can be summarised by
a fixed number of state variables, together with a fixed rule that describes
how the state variables are updated as the process moves from state to
state, and an end test that says when the process should stop.

Here is the factorial once more, with its state made as visible as possible:

```python
def fact_iter(product, counter, max_count):
    while counter <= max_count:
        product, counter = counter * product, counter + 1
    return product

def factorial(n):
    return fact_iter(1, 1, n)
```

```python
>>> factorial(6)
720
```

The process of `factorial(6)` goes through these states:

```text
product   counter   max_count
      1         1           6
      1         2           6
      2         3           6
      6         4           6
     24         5           6
    120         6           6
    720         7           6      → counter > max_count: return 720
```

Each row is a complete description of where the computation stands. Suppose
we stopped the process after any row and gave the three numbers to someone
else. That person could finish the computation without knowing anything
about the earlier rows. This is the mark of an iterative process: **the
state variables are all there is.**

<!-- figure: trace
view: table
function: fact_iter
function: factorial
run: print(factorial(6))
run: print(factorial(4))
-->

> **Lisp connection.** This is the factorial of SICP section 1.2.1. In
> Scheme:
>
> ```scheme
> (define (factorial n)
>   (fact-iter 1 1 n))
>
> (define (fact-iter product counter max-count)
>   (if (> counter max-count)
>       product
>       (fact-iter (* counter product)
>                  (+ counter 1)
>                  max-count)))
> ```
>
> There is no `while`. The procedure `fact-iter` calls itself with the new
> values of the three state variables. The call is the last thing that the
> procedure does: it is in *tail position*, and nothing remains to be done
> when it returns. A Scheme interpreter therefore keeps only the current
> three values, exactly as the loop does. SICP draws the process as a column
> of calls, `(fact-iter 1 1 6)`, `(fact-iter 1 2 6)`, `(fact-iter 2 3 6)`,
> and so on. That column is our state table.
>
> The two notations match part by part. The parameters of the Scheme
> procedure are the state variables of the Python loop. The operands of the
> tail call are the right sides of the multiple assignment. The test of the
> `if` is the opposite of the condition of the `while`. Next week we write
> Python functions that call themselves, and we meet processes that are
> *not* iterative.

### 13. Square roots by Newton's method

What is the square root of `x`? Mathematics answers: the number `y`, not
negative, whose square is `x`. This definition lets us *recognise* a square
root. It does not tell us how to *find* one. SICP uses this example to
separate two kinds of knowledge: knowing *what is* true, and knowing *how
to* compute. A program is knowledge of the second kind.

A method for square roots has been known since antiquity. Start with a guess
for the root. As long as the guess is not good enough, replace it by a
better one: the average of the guess and `x` divided by the guess. For `x`
equal to 2 and a first guess of 1:

| Guess | `x` / guess | Average, the next guess |
|-------|-------------|-------------------------|
| 1 | 2 / 1 = 2 | (1 + 2) / 2 = 1.5 |
| 1.5 | 2 / 1.5 = 1.3333 | (1.5 + 1.3333) / 2 = 1.4167 |
| 1.4167 | 2 / 1.4167 = 1.4118 | (1.4167 + 1.4118) / 2 = 1.4142 |

If the guess is too small, `x` divided by the guess is too large, and the
other way round. The root lies between the two, so their average is a better
guess.

Now apply the recipe of section 7. State: `guess`. Start: 1.0. Update:
improve the guess. Stop: the guess is good enough. Result: `guess`. Each idea
of the method gets a function of its own:

```python
def average(x, y):
    return (x + y) / 2

def improve(guess, x):
    return average(guess, x / guess)

def good_enough(guess, x):
    return abs(guess * guess - x) < 0.001

def sqrt(x):
    """Return an approximation of the square root of the positive number x."""
    guess = 1.0
    while not good_enough(guess, x):
        guess = improve(guess, x)
    return guess
```

```python
>>> sqrt(9)
3.00009155413138
>>> sqrt(2)
1.4142156862745097
>>> sqrt(100 + 37)
11.704699917758145
>>> improve(1.0, 2)
1.5
>>> good_enough(1.5, 2)
False
```

Read the loop aloud: *while the guess is not good enough, improve the
guess.* The function `sqrt` says what the method is. How to improve a guess
and how to judge one are separate questions, answered in functions that can
be tested alone, as the last two lines of the session show.

This is a third pattern, after counting and accumulating: a **converging
loop**. It has no counter, and nothing tells us in advance how many passes
it will make. It ends when the state is close enough to the answer.

<!-- figure: trace
view: table
function: average
function: improve
function: good_enough
function: sqrt
run: print(sqrt(2))
run: print(sqrt(9))
-->

> **Lisp connection.** This is the square-root program of SICP section
> 1.1.7:
>
> ```scheme
> (define (sqrt-iter guess x)
>   (if (good-enough? guess x)
>       guess
>       (sqrt-iter (improve guess x)
>                  x)))
>
> (define (improve guess x)
>   (average guess (/ x guess)))
>
> (define (average x y)
>   (/ (+ x y) 2))
>
> (define (good-enough? guess x)
>   (< (abs (- (square guess) x)) 0.001))
>
> (define (sqrt x)
>   (sqrt-iter 1.0 x))
> ```
>
> `sqrt-iter` is our loop: one state variable, `guess`, and a tail call with
> the improved guess. In Scheme a name may end with `?`, and by convention
> such a name belongs to a predicate. SICP points out that `sqrt-iter` shows
> how iteration can be expressed with nothing more than the ability to call
> a procedure.

**How good is good enough?** Our test accepts a guess whose square is within
0.001 of `x`. For numbers near 1 this works well. For small numbers it is
useless:

```python
>>> sqrt(0.0001)
0.03230844833048122
```

The true square root of 0.0001 is 0.01. The result is three times too
large, yet it passes the test, because its square, 0.00104, is within 0.001
of 0.0001. For very large numbers the opposite happens: floats of that size
are more than 0.001 apart, so the test may never succeed, and then the loop
never ends. The repair is a tolerance that is *relative* to `x`. This is
Exercise 1.7 of SICP, and problem 12 of the practice set asks you to carry
it out. The stopping condition of a converging loop deserves as much thought
as the update.

#### Try it now [Core live] — watch it converge (6 minutes)

Define `sqrt_steps(x)`, which returns the number of times that `sqrt`
improves its guess for the argument `x`. Before you run it: how many
improvements do you expect for 2, and how many for 1000000?

<details>
<summary>Reveal solution</summary>

```python
def sqrt_steps(x):
    guess = 1.0
    steps = 0
    while not good_enough(guess, x):
        guess = improve(guess, x)
        steps += 1
    return steps
```

```python
>>> sqrt_steps(2)
3
>>> sqrt_steps(1000000)
14
```

A counter added as one more state variable is the standard way to measure a
loop. The numbers are small: an argument that is half a million times larger
needs only 11 more passes. While the guess is far from the root, each
improvement brings it about twice as close. Once the guess is near the root,
each improvement doubles the number of correct digits.

</details>

### 14. Greatest common divisors: Euclid's algorithm

The **greatest common divisor** (GCD) of two integers is the largest integer
that divides both. The GCD of 16 and 28 is 4. We will need it in Week 6, to
reduce a fraction such as 16/28 to 4/7.

The obvious method tries the candidates one by one, from the smaller of the
two numbers downward, until one divides both. It is correct, but it may need
as many passes as the smaller number.

Euclid's algorithm, which is about 2300 years old, rests on one observation.
If `r` is the remainder of `a` divided by `b`, then the common divisors of
`a` and `b` are exactly the common divisors of `b` and `r`. So the pair
`a`, `b` may be replaced by the smaller pair `b`, `r`, again and again,
until the remainder is 0. The GCD of `a` and 0 is `a`.

```text
gcd(206, 40) = gcd(40, 6)
             = gcd(6, 4)
             = gcd(4, 2)
             = gcd(2, 0)
             = 2
```

```python
def gcd(a, b):
    """Return the greatest common divisor of the non-negative integers a and b.

    >>> gcd(206, 40)
    2
    >>> gcd(16, 28)
    4
    """
    while b != 0:
        a, b = b, a % b
    return a
```

The body is one multiple assignment. It must be one: the new `b` is computed
from the old `a`.

- **Invariant.** The GCD of `a` and `b` is the same in every row of the
  state table. It is the answer that we are looking for.
- **Termination.** `a % b` is smaller than `b` and not negative. So `b`
  decreases in every pass until it is 0.
- **Order of the arguments.** If `a` is smaller than `b`, the first pass
  exchanges them: `gcd(40, 206)` continues with the pair 206, 40.

<!-- figure: trace
view: table
function: gcd
run: print(gcd(206, 40))
run: print(gcd(40, 206))
run: print(gcd(16, 28))
-->

> **Lisp connection.** SICP section 1.2.5 gives the same algorithm:
>
> ```scheme
> (define (gcd a b)
>   (if (= b 0)
>       a
>       (gcd b (remainder a b))))
> ```
>
> Again the procedure calls itself in tail position with the new state, so
> the process is iterative. SICP adds a result of the mathematician Lamé: if
> Euclid's algorithm needs `k` steps, the smaller of the two numbers is at
> least the `k`-th Fibonacci number. The number of steps therefore grows
> like the number of *digits* of the smaller number, not like the number
> itself.

#### Try it now [Core live] — Euclid by hand (6 minutes)

Draw the state tables for `gcd(1071, 462)` and for `gcd(21, 13)`. How many
passes does each call make? What is special about the second pair?

<details>
<summary>Reveal solution</summary>

```text
gcd(1071, 462)                      gcd(21, 13)

                   a      b                            a     b
before the loop    1071   462       before the loop    21    13
after pass 1        462   147       after pass 1       13     8
after pass 2        147    21       after pass 2        8     5
after pass 3         21     0       after pass 3        5     3
                                    after pass 4        3     2
                                    after pass 5        2     1
                                    after pass 6        1     0
```

The results are 21 and 1. The first call makes 3 passes and the second
makes 6, although its numbers are much smaller. 21 and 13 are neighbouring
Fibonacci numbers. Every remainder is the next smaller Fibonacci number, so
the values shrink as slowly as they can. Neighbouring Fibonacci numbers are
the hardest inputs for Euclid's algorithm, which is Lamé's result seen from
the other side.

</details>

### 15. Testing for primality

An integer greater than 1 is **prime** if it has no divisors other than 1
and itself. To test `n`, search for a divisor. This is a search with two
exits, as in section 8.

```python
def is_prime(n):
    """Return whether the integer n is a prime number.

    >>> is_prime(97)
    True
    >>> is_prime(91)
    False
    >>> is_prime(1)
    False
    """
    if n < 2:
        return False
    d = 2
    while d * d <= n:
        if n % d == 0:
            return False
        d += 1
    return True
```

Why may the loop stop when `d * d` is larger than `n`, instead of going on
to `n - 1`? Divisors come in pairs. If `n` is `d` times `e`, the smaller of
`d` and `e` is at most the square root of `n`. So if `n` has any divisor
other than 1 and itself, it has one whose square is not larger than `n`. If
the loop finds none, there is none.

<!-- figure: trace
view: table
function: is_prime
run: print(is_prime(97))
run: print(is_prime(91))
-->

Two details of the condition matter.

- It is written with integers, as `d * d <= n`, not with a square root.
  Integer arithmetic is exact, and floats are not (Week 1).
- It uses `<=`, not `<`. Problem 10 of the practice set asks you to find out
  what goes wrong with `<`.

SICP section 1.2.6 tests for primality in the same way: its procedure
`find-divisor` gives up when the square of the test divisor exceeds `n`.

### 16. Counting steps

Two loops can be equally correct and very different in cost. To compare
them, count their passes. These two functions count the passes of a
primality test that tries every divisor below `n`, and of one that stops at
the square root:

```python
def steps_to_n(n):
    """Return the number of passes when every d from 2 to n - 1 is tried."""
    steps = 0
    d = 2
    while d < n and n % d != 0:
        d += 1
        steps += 1
    return steps

def steps_to_root(n):
    """Return the number of passes when the search stops at the square root."""
    steps = 0
    d = 2
    while d * d <= n and n % d != 0:
        d += 1
        steps += 1
    return steps
```

```python
>>> steps_to_n(1000003)
1000001
>>> steps_to_root(1000003)
999
```

| `n`, a prime | Passes up to `n` | Passes up to the square root |
|--------------|------------------|------------------------------|
| 101 | 99 | 9 |
| 10007 | 10005 | 99 |
| 1000003 | 1000001 | 999 |
| 1000000007 | 1000000005 | 31621 |

A laptop executes roughly ten million passes of such a loop in a second. For
the last row, the first loop needs about two minutes, and the second needs a
few thousandths of a second. For a prime with 18 digits, the first loop
would run for thousands of years, and the second for about two minutes. The
idea "divisors come in pairs" is worth more than any faster computer.

For the GCD the difference is even larger. Trying every candidate from
999999 downward takes 999998 passes to find the GCD of 1000000 and 999999.
Euclid's algorithm takes 2.

How the number of steps grows with the size of the input is called the
**order of growth** of a process. Week 4 makes this idea precise. For now,
keep one habit: after "is it correct?", ask "how many steps?". The hidden
tests of the practice problems have an advanced group with large arguments.
A loop that needs a billion passes does not finish within the time limit.

---

## Summary

- A **`while` statement** executes its body again and again as long as its
  condition is true. The condition is evaluated before every pass, and only
  then.
- A loop makes progress by **rebinding** names. The names that change are
  the **state variables**. A **state table** records their values after
  every pass.
- Loop patterns: **counting**; **accumulating** (start at 0 for a sum, at 1
  for a product); **processing digits** with `% 10` and `// 10`;
  **searching** with an early `return`; **converging** until a result is
  good enough.
- `x += 1` rebinds `x`. `a, b = b, a + b` evaluates every right side first
  and then rebinds the names.
- Design a loop by answering five questions: state, start, update, stop,
  result.
- A **loop invariant** says what the state variables mean. It is true
  before the first pass and after every pass. A loop **terminates** if a
  non-negative integer quantity becomes smaller in every pass.
- Classic mistakes: off by one, a missing update (an infinite loop), a wrong
  initial value, and answering "no" too early in a search.
- An **iterative process** is described completely by its state variables
  and the rule that updates them. Scheme writes it as a procedure that
  calls itself in tail position; Python writes it as a `while` loop.
- Newton's method, Euclid's algorithm, and trial division up to the square
  root are iterative processes. Counting passes shows how much a good idea
  saves.

---

## Self-check: what would Python display?

Predict the display of each numbered item, then open the answers. Each item
starts in a fresh interpreter.

**1.**

```python
n = 10
count = 0
while n > 1:
    n = n // 2
    count += 1
print(n, count)
```

**2.**

```python
total = 0
k = 5
while k < 5:
    total += k
    k += 1
print(total, k)
```

**3.**

```python
x, y = 3, 4
x, y = y, x + y
x, y = y, x + y
print(x, y)
```

**4.**

```python
def f(n):
    k = 1
    while k * k < n:
        k += 1
    return k

print(f(10), f(16), f(17))
```

**5.**

```python
def g(n):
    while n > 0:
        if n % 10 == 7:
            return True
        n //= 10
    return False

print(g(1720), g(2027 // 10))
```

**6.**

```python
a, b = 48, 18
while b != 0:
    a, b = b, a % b
    print(a, b)
```

<details>
<summary>Reveal answers</summary>

The last line of each of the first five items displays:

```python
>>> print(n, count)
1 3
>>> print(total, k)
0 5
>>> print(x, y)
7 11
>>> print(f(10), f(16), f(17))
4 4 5
>>> print(g(1720), g(2027 // 10))
True False
```

- Item 1: `n` goes through 10, 5, 2, 1, which takes three passes.
- Item 2: the condition is false at the start, so there is no pass.
- Item 3: the first statement gives 4 and 7, the second gives 7 and 11. Each
  right side is evaluated with the old values.
- Item 4: `f(n)` returns the smallest `k` whose square is at least `n`. For
  16 the loop stops at 4, because `16 < 16` is false.
- Item 5: `g` looks for the digit 7, and the second argument, 202, has none.

```python
>>> a, b = 48, 18
>>> while b != 0:
...     a, b = b, a % b
...     print(a, b)
...
18 12
12 6
6 0
```

Item 6: the state table of Euclid's algorithm for 48 and 18. The last value
of `a` is the GCD, 6.

</details>

---

## Looking ahead

Exam 1, this week, covers Weeks 1 and 2: expressions, functions, and
conditionals. Loops are examined in Exam 2, next week. Next week's lecture is
about **recursion**: functions that call themselves, as the Scheme procedures
in today's Lisp connection boxes do. You will see that such a function can
describe an iterative process like today's, or a process of a different
shape, in which the state variables are no longer the whole story.

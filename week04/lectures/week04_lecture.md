# Week 4 Lecture Notes — Recursion

> Part II · Abstraction with Functions · Reading: *Composing Programs* 1.7
> (The Anatomy of Recursive Functions; Mutual Recursion; Printing in Recursive
> Functions) and the appendix Orders of Growth; *SICP* 1.2.1 and 1.2.3–1.2.5

---

## Student route

- **Core:** read a recursive function as a base case and a recursive case;
  write recursive functions on integers and on their digits; trace a
  recursive call with frames and with the substitution model; tell a
  recursive process from an iterative process.
- **Practice:** work through the [Week 4 practice problems](../practice/README.md).
  Their four levels are those of an examination: problems 1–5 are
  Fundamental, like its Problem 1; problems 6–10 are Standard, like
  Problem 2; problems 11–14 are Intermediate, like Problem 3; and
  problems 15–16 are Challenging, like Problem 4. The minimum is
  problems 1–10. But Problems 3 and 4 of an examination carry 6 of its 10
  points, so go on to problems 11–16 when you can. Problems 17–19 ask
  you to read, not to write: you trace two given functions by hand
  (Fundamental), judge five given functions (Standard), and write a given
  recursive process again as an iterative process (Intermediate). Problem 20
  asks for tests: you write the tests that tell a right function from wrong
  ones (Standard). The [examples](../examples/) are complete programs that
  you can run and change.
- **Review:** solve two earlier problems again, without looking at your old
  solutions: [Clock Parts](../../week01/practice/README.md#p08-clock-parts)
  (Week 1, problem 8: floor division and remainder together) and
  [Triangle Type](../../week02/practice/README.md#p07-triangle-type)
  (Week 2, problem 7: a case analysis whose clauses are in the right order).
  On the website, **Start over** gives the empty starter back.
- **Supporting ideas:** the exact definition of the Θ notation, the theorem
  behind the step count of Euclid's algorithm, and mutual recursion matter
  less this week than writing and tracing recursive functions.
- **Lisp connection:** boxes marked *Lisp connection* show the Scheme
  procedures of SICP section 1.2, from which this lecture is taken. They are
  not examined.

**Examinations.** Exam 2 takes place this week. It covers Week 3: loops.
Recursion is not part of it. The material of this lecture is examined in
Exam 3, next week.

---

## Learning objectives

By the end of this lecture, you should be able to:

1. Identify the base case and the recursive case of a recursive function, and
   explain why every recursive call works on a smaller problem.
2. Write recursive functions on integers: functions that count down, and
   functions that take a number apart digit by digit.
3. Trace a recursive call with frames and with the substitution model, and
   predict the output of a recursive function that prints.
4. Argue that a recursive function is correct without tracing every call.
5. Tell a recursive process from an iterative process, and write an
   iterative process as a recursive function with an accumulator.
6. Explain why deep recursion fails in Python, and choose between recursion
   and a `while` loop.
7. Describe how the steps and the space of a process grow with its argument,
   and use successive squaring to turn linear growth into logarithmic growth.

---

## Three-hour plan

| Hour | Main question | In-class production |
|------|---------------|---------------------|
| 1 | How can a function call itself? | Write recursive functions on numbers and digits; find the bug in a broken one |
| 2 | What happens when a recursive function runs? | Compare the shapes of two processes; rewrite a loop as a recursion |
| 3 | How fast does the work grow? | Count the steps of linear and logarithmic processes |

As before, each hour has short **Try it now** exercises. Predict on paper
first, then run the code. Open **Reveal solution** only after an attempt.

---

## Hour 1 — Functions that call themselves

### 1. A definition that uses itself

Last week every repetition was a `while` loop. The Lisp connection boxes
showed another way: a Scheme procedure repeats a step by calling *itself*.
This week we do the same in Python. Nothing has to be added to the language.
The body of a function may call any function, and that includes the function
that is being defined.

The factorial of `n`, written `n!`, is the product of the integers from 1 to
`n`. There is a second way to say what it is:

```text
n! = n × (n − 1)!     for n > 0
0! = 1
```

The first line defines the factorial of `n` by the factorial of a smaller
number. The second line says where this stops. Python lets us write the
definition down almost word for word:

```python
def factorial(n):
    """Return n!, the product of the integers from 1 to n.

    >>> factorial(4)
    24
    >>> factorial(0)
    1
    """
    if n == 0:
        return 1
    return n * factorial(n - 1)
```

```python
>>> factorial(4)
24
>>> factorial(1)
1
>>> factorial(20)
2432902008176640000
```

A function whose body calls the function itself is a **recursive function**.
The call inside the body is a **recursive call**.

At first sight the definition looks circular: it explains `factorial` with
`factorial`. It is not circular, for two reasons.

- The recursive call has a **smaller argument**. To compute `factorial(4)`,
  Python needs `factorial(3)`. For that it needs `factorial(2)`, then
  `factorial(1)`, then `factorial(0)`.
- One argument is answered **without a recursive call**: `factorial(0)` is 1.
  The chain of calls ends there.

There is no loop in this function, and no name is rebound. Compare it with
last week's version, which needed two state variables and an update rule.
The recursive version says *what* a factorial is, and the description is
enough to compute it.

> **Lisp connection.** This is the first procedure of SICP section 1.2.1:
>
> ```scheme
> (define (factorial n)
>   (if (= n 1)
>       1
>       (* n (factorial (- n 1)))))
> ```
>
> SICP stops at 1. We stop at 0, so that `factorial(0)` also has a value.
> Apart from that, the Python is a translation of the Scheme, part by part.

### 2. Why it works: one frame for every call

No new rule is needed to understand the recursive call. The rule of Week 1 is
enough: *a call creates a new local frame, binds the parameters to the
arguments in it, and executes the body in that frame.* The rule does not care
which function makes the call.

So the call `factorial(3)` creates a frame in which `n` is 3. Its body calls
`factorial(2)`, which creates a second frame, in which `n` is 2. The first
frame does not disappear. It waits, because its multiplication cannot be done
before `factorial(2)` has returned. At the deepest point there are four
frames of the same function:

```text
factorial(3)     n: 3     waits for factorial(2)
factorial(2)     n: 2     waits for factorial(1)
factorial(1)     n: 1     waits for factorial(0)
factorial(0)     n: 0     base case: returns 1 at once
```

Then the calls return, in the opposite order:

```text
factorial(0) returns 1
factorial(1) returns 1 * 1, which is 1
factorial(2) returns 2 * 1, which is 2
factorial(3) returns 3 * 2, which is 6
```

<!-- figure: trace
view: frames
program:
    def factorial(n):
        if n == 0:
            return 1
        smaller = factorial(n - 1)
        return n * smaller
run: print(factorial(3))
run: print(factorial(4))
-->

The figure writes the recursive case in two lines,
`smaller = factorial(n - 1)` and `return n * smaller`. It is the same
function, but the value of the recursive call now has a name, so that you
can see it arrive. Every frame above the last one is waiting, and it has no
`smaller` yet. At step 15 of the first run, `factorial(0)` returns 1 and
three frames wait. At step 16 the 1 has arrived in the frame of
`factorial(1)`, which goes on with its last line.

Four things in this picture are worth remembering.

- **Every call has its own `n`.** The four frames hold four different values
  under the same name. A name in one frame has nothing to do with the same
  name in another frame. This is the reason why local names matter.
- **A call that has made a recursive call waits.** It continues only after
  the recursive call has returned.
- **The work is done on the way back.** No multiplication is performed while
  the frames are created. All of them are performed while the calls return.
- **The last call to start is the first to finish.**

### 3. The anatomy of a recursive function

Every recursive function has the same three parts.

1. A **base case**: one or more arguments for which the answer is known at
   once, without a recursive call.
2. A **recursive call** on a **smaller problem**: an argument that is closer
   to the base case.
3. A **combination**: the step that turns the answer to the smaller problem
   into the answer to the original problem.

Here is a second example with a different kind of "smaller". Recall from
Week 1 that `n % 10` is the last digit of `n` and that `n // 10` is `n`
without its last digit. The sum of the digits of 2027 is the sum of the
digits of 202, plus 7.

```python
def sum_digits(n):
    """Return the sum of the decimal digits of the non-negative integer n.

    >>> sum_digits(2027)
    11
    >>> sum_digits(7)
    7
    """
    if n < 10:
        return n
    return sum_digits(n // 10) + n % 10
```

```python
>>> sum_digits(2027)
11
>>> sum_digits(9999)
36
```

| | `factorial(n)` | `sum_digits(n)` |
|---|---|---|
| Base case | `n == 0`: the answer is 1 | `n < 10`: one digit, the answer is `n` |
| Smaller problem | `n - 1` | `n // 10`, a number with one digit less |
| Combination | multiply by `n` | add the last digit, `n % 10` |

<!-- figure: trace
view: frames
function: sum_digits
run: print(sum_digits(2027))
run: print(sum_digits(7))
-->

Last week a loop was designed by answering five questions. A recursive
function is designed by answering four.

1. **Base case.** For which arguments is the answer known at once? What is it?
2. **Smaller problem.** Which smaller argument brings me closer to the base
   case?
3. **Trust.** Suppose that the function already works for the smaller
   argument. What does it return there?
4. **Combination.** How do I get the answer for the original argument from
   that value?

Question 3 is the unusual one. You use the function while you are still
writing it. Section 4 explains why this is allowed.

#### Try it now [Core live] — two recursive functions (8 minutes)

Answer the four questions, then define both functions without a loop.

- `sum_to(n)` returns the sum 1 + 2 + ... + `n` for a non-negative integer
  `n`. The sum of no numbers, `sum_to(0)`, is 0.
- `power(b, n)` returns `b` to the power `n` for a non-negative integer `n`,
  without using `**`. Any number to the power 0 is 1.

<details>
<summary>Reveal solution</summary>

| | `sum_to(n)` | `power(b, n)` |
|---|---|---|
| Base case | `n == 0`: the answer is 0 | `n == 0`: the answer is 1 |
| Smaller problem | `n - 1` | the same `b`, and `n - 1` |
| Trust | `sum_to(n - 1)` is 1 + ... + (`n` − 1) | `power(b, n - 1)` is `b` to the power `n` − 1 |
| Combination | add `n` | multiply by `b` |

```python
def sum_to(n):
    """Return the sum 1 + 2 + ... + n.

    >>> sum_to(4)
    10
    >>> sum_to(100)
    5050
    >>> sum_to(0)
    0
    """
    if n == 0:
        return 0
    return n + sum_to(n - 1)

def power(b, n):
    """Return b to the power n, for a non-negative integer n.

    >>> power(2, 10)
    1024
    >>> power(5, 1)
    5
    >>> power(7, 0)
    1
    """
    if n == 0:
        return 1
    return b * power(b, n - 1)
```

The two functions have the same shape as `factorial`. Only the value of the
base case and the combination differ. A base case usually returns the value
that does not change the combination: 0 for a sum, 1 for a product. That is
the same rule as for the initial value of an accumulating loop.

</details>

### 4. The leap of faith

How can you be sure that `sum_digits` is right? Tracing every call is not the
answer. It works for 2027, but nobody can trace a number with fifty digits.
The answer is to trust the recursive call. Check three things, and trace
nothing.

1. **The base case is right.** A number below 10 has one digit, and the sum
   of its digits is the number itself.
2. **If the recursive call is right, the result is right.** Do not ask how
   `sum_digits(202)` works. Assume that it returns the right value, 4. Then
   `sum_digits(2027)` returns 4 + 7, which is 11. In general: the digits of
   `n` are the digits of `n // 10` followed by the digit `n % 10`, so the
   combination is right for every `n`.
3. **Every recursive call is closer to a base case.** `n // 10` has one digit
   less than `n`, so after some calls the number is below 10.

If the three checks pass, the function is right for every argument. The
reason is simple. It is right for one digit, by check 1. So it is right for
two digits, by check 2. So it is right for three digits, and so on.

Composing Programs calls this trust the **recursive leap of faith**. It is
the same attitude that you have had since Week 1. To use `sqrt` or
`square`, you need its specification, not its body: a function is a black
box. In a recursive function, one of the black boxes that you use is the
function that you are writing. Read the docstring, believe it for smaller
arguments, and check only the step in front of you.

> **Supporting.** If you know proof by mathematical induction, you have seen
> this argument before. Check 1 is the base step. Check 2 is the induction
> step: *if* the statement holds for smaller numbers, *then* it holds for
> `n`. A recursive function is an induction that computes.

### 5. Recursion on digits

Taking the last digit off a number is the most useful "smaller problem" of
the next weeks. Here is a predicate. It answers whether the digit `d` occurs
in `n`.

```python
def has_digit(n, d):
    """Return whether the digit d occurs in the non-negative integer n.

    >>> has_digit(2027, 7)
    True
    >>> has_digit(2027, 5)
    False
    """
    if n % 10 == d:
        return True
    if n < 10:
        return False
    return has_digit(n // 10, d)
```

```python
>>> has_digit(2027, 0)
True
>>> has_digit(0, 0)
True
>>> has_digit(5, 0)
False
```

This function has **two base cases**. The search succeeds when the last digit
is `d`. It fails when the last digit is not `d` and no other digit is left.
The order matters: a number with one digit must be compared with `d` before
it is given up.

Look at the recursive case as well. It returns the value of the recursive
call *unchanged*. There is no combination. In `factorial`, something is still
to be done after the recursive call returns: a multiplication. In
`has_digit`, nothing is. Hour 2 shows that this difference decides the shape
of the whole process.

#### Try it now [Core live] — count the digits (6 minutes)

Define `count_digits(n)`, which returns the number of decimal digits of a
non-negative integer `n`. The number 0 has one digit. Use recursion, not a
loop.

<details>
<summary>Reveal solution</summary>

```python
def count_digits(n):
    """Return the number of decimal digits of the non-negative integer n.

    >>> count_digits(2027)
    4
    >>> count_digits(7)
    1
    >>> count_digits(0)
    1
    >>> count_digits(1000000)
    7
    """
    if n < 10:
        return 1
    return 1 + count_digits(n // 10)
```

- **Base case:** a number below 10 has one digit.
- **Smaller problem:** `n // 10`, the number without its last digit.
- **Combination:** the removed digit counts as one more.

The base case `n == 0` with the answer 0 looks natural, but it gives
`count_digits(0)` the value 0. Choose the base case by asking which
arguments are the *simplest allowed ones*. Here they are the numbers with
one digit, and 0 is one of them.

</details>

### 6. When recursion goes wrong

**No base case.** Suppose that the test for `n == 0` is forgotten:

```python
def bad_factorial(n):
    return n * bad_factorial(n - 1)
```

```python
>>> bad_factorial(3)
Traceback (most recent call last):
  ...
RecursionError: maximum recursion depth exceeded
```

The arguments are 3, 2, 1, 0, −1, −2, and so on. No call ever returns, so
every call waits, and every waiting call keeps its frame. Python stops when
about a thousand frames are waiting, and reports a `RecursionError`. The
limit protects the memory of your computer. An endless loop runs until you
stop it. An endless recursion stops by itself, with this error. Older
versions of Python add a few words to the message.

**A base case that is never reached.** Our `factorial` has a base case, and
still:

```python
>>> factorial(-1)
Traceback (most recent call last):
  ...
RecursionError: maximum recursion depth exceeded
```

From −1 the arguments are −2, −3, and so on. They move *away* from 0. The
same happens for `factorial(2.5)`, which jumps over 0. The function is
correct for the arguments that its docstring allows: non-negative integers.
A recursive function needs that sentence about its arguments even more than
other functions do.

**No progress.** A recursive call must work on a smaller problem. If
`sum_digits` called `sum_digits(n)` in place of `sum_digits(n // 10)`, every
call would ask the same question again, and the result would be the same
error.

**A forgotten `return`.** This one is the mistake of Week 1 in a new place:

```python
def forgetful_factorial(n):
    if n == 0:
        return 1
    n * forgetful_factorial(n - 1)
```

```python
>>> forgetful_factorial(1)
>>> forgetful_factorial(3)
Traceback (most recent call last):
  ...
TypeError: unsupported operand type(s) for *: 'int' and 'NoneType'
```

The recursive case computes the product and then throws it away. A function
that ends without `return` returns `None`, so `forgetful_factorial(1)` is
`None`. The call for 2 then tries to compute `2 * None`. Every case of a
recursive function must return a value, the recursive case included. Here
are the four calls of `forgetful_factorial(3)`:

```text
call for 3   waits at line 4
call for 2   waits at line 4, gets None
call for 1   line 4: 1 * 1, returns None
call for 0   returns 1
```

<!-- figure: trace
view: frames
function: forgetful_factorial
error: print(forgetful_factorial(3))
start: 17
-->

The figure opens at the step of the error, in the call for 2. Go back one
step: `forgetful_factorial(1)` returns `None`. The message names the line at
which Python stopped. The value that it could not use came from the call
below (Week 1, section 13).

**Too deep, although correct.** The limit of about a thousand frames also
stops functions that have no mistake at all:

```python
>>> factorial(500) > 0
True
>>> factorial(2000)
Traceback (most recent call last):
  ...
RecursionError: maximum recursion depth exceeded
```

`factorial(2000)` would need 2001 frames at the same time. Hour 2 explains
what to do about this.

#### Try it now [Core live] — find the bug (7 minutes)

This function should count the odd digits of `n`. Before you run it, decide
which of the calls `count_odd_digits(0)`, `count_odd_digits(135)`, and
`count_odd_digits(12)` work, and what happens in the others. Then repair the
function.

```python
def count_odd_digits(n):
    """Return how many digits of the non-negative integer n are odd."""
    if n == 0:
        return 0
    if n % 2 == 1:
        return 1 + count_odd_digits(n // 10)
    return count_odd_digits(n)
```

<details>
<summary>Reveal solution</summary>

The calls with 0 and with 135 work: every digit of 135 is odd, so the last
line is never reached. The call with 12 fails with a `RecursionError`. The
last digit of 12 is even, and the last line then calls
`count_odd_digits(12)` again: the same question, with no progress. The
repair is to remove the last digit in both recursive cases.

```python
def count_odd_digits(n):
    """Return how many digits of the non-negative integer n are odd.

    >>> count_odd_digits(135)
    3
    >>> count_odd_digits(12)
    1
    >>> count_odd_digits(2468)
    0
    >>> count_odd_digits(0)
    0
    """
    if n == 0:
        return 0
    if n % 2 == 1:
        return 1 + count_odd_digits(n // 10)
    return count_odd_digits(n // 10)
```

A number is odd exactly when its last digit is odd, so `n % 2 == 1` tests
the last digit. Here the base case `n == 0` is the right one, unlike in
`count_digits`: the number 0 has no odd digit, and neither has "no digits
left".

</details>

---

## Hour 2 — Recursive and iterative processes

Hour 1 was about the text of a recursive function. This hour is about what
happens when it runs. Recall the distinction of Week 3: a function is a piece
of text, and a call gives rise to a **process**, the sequence of steps that
the computer performs.

### 7. The shape of a process

The substitution model of Week 1 replaces a call by the body of the function,
with the arguments in place of the parameters. Apply it to `factorial(4)`,
and write only the lines on which something is waiting or finished:

```text
factorial(4)
4 * factorial(3)
4 * (3 * factorial(2))
4 * (3 * (2 * factorial(1)))
4 * (3 * (2 * (1 * factorial(0))))
4 * (3 * (2 * (1 * 1)))
4 * (3 * (2 * 1))
4 * (3 * 2)
4 * 6
24
```

The process first **expands** and then **contracts**. During the expansion
it builds a chain of multiplications that cannot be performed yet, because
their right operands are not known. SICP calls them **deferred operations**.
The contraction begins when the base case returns, and then the deferred
multiplications are performed one after another.

A process that builds a chain of deferred operations is a **recursive
process**. Here the chain has one multiplication for every unit of `n`, so
its length grows in proportion to `n`. SICP calls this a **linear recursive
process**.

<!-- figure: eval
function: factorial
expand: yes
expr: factorial(4)
expr: factorial(6)
-->

This is the picture of section 2 again, drawn in another way. The widest
line has four multiplications that wait, and at that moment four frames wait.
A deferred operation is what a waiting frame still has to do.

### 8. The same value from an iterative process

Last week's `fact_iter` kept three state variables and updated them in a
loop. SICP writes the same computation without a loop, as a procedure that
calls itself. We can now write that version in Python:

```python
def fact_iter(product, counter, max_count):
    """Return product times counter times (counter + 1) ... times max_count."""
    if counter > max_count:
        return product
    return fact_iter(counter * product, counter + 1, max_count)
```

```python
>>> fact_iter(1, 1, 4)
24
>>> fact_iter(1, 1, 6)
720
```

Apply the substitution model to it, and write a line whenever the arguments
have been evaluated:

```text
fact_iter(1, 1, 4)
fact_iter(1, 2, 4)
fact_iter(2, 3, 4)
fact_iter(6, 4, 4)
fact_iter(24, 5, 4)
24
```

This process does not expand and does not contract. Nothing is deferred.
Every line is a complete description of the computation: three numbers. The
lines are the rows of last week's state table. This is an **iterative
process**, produced without any loop.

<!-- figure: eval
function: fact_iter
expand: yes
expr: fact_iter(1, 1, 4)
expr: fact_iter(1, 1, 6)
-->

Where does the difference come from? Look at what a call does after its
recursive call has returned.

- In `factorial`, the call still has to multiply by `n`.
- In `fact_iter`, the call has nothing left to do. It returns the value of
  the recursive call at once.

A call whose value is returned at once, as the value of the calling function,
is a **tail call**. Such a call is said to be in *tail position*. A function
in which every recursive call is a tail call describes an iterative process.
`has_digit` in section 5 was of this kind.

| | `factorial(n)` | `fact_iter(1, 1, n)` |
|---|---|---|
| After the recursive call returns | multiply by `n` | nothing |
| Shape of the process | expands, then contracts | stays the same |
| What must be remembered | `n` deferred multiplications | three numbers |
| Kind of process | linear recursive | linear iterative |

Keep two ideas apart. Both functions are **recursive functions**: that is a
fact about the text, in which the body calls the function itself. Only the
first gives rise to a **recursive process**: that is a fact about the
computation. A recursive function can describe an iterative process.

> **Lisp connection.** SICP section 1.2.1 makes exactly this distinction
> between a recursive *procedure* and a recursive *process*. In Scheme it has
> a practical side. A Scheme interpreter must execute a tail call without
> keeping the frame of the caller, so `fact-iter` runs in the space of three
> numbers however large `n` is. SICP calls such an interpreter
> *tail-recursive*. That is why Scheme needs no loop statement: a tail call
> *is* its loop.

### 9. From a loop to a recursion, and back

A `while` loop and a function with a tail call say the same thing in two
notations. The parts correspond:

| `while` loop | Recursive function with a tail call |
|--------------|-------------------------------------|
| state variables | parameters |
| values before the loop | arguments of the first call |
| the condition is false | the base case |
| the update in the body | the arguments of the recursive call |
| the result after the loop | the value that the base case returns |

Take last week's loop for the sum of the digits:

```python
def sum_digits_loop(n):
    total = 0
    while n > 0:
        total += n % 10
        n //= 10
    return total
```

Its state variables are `n` and `total`, so the recursive function gets two
parameters. The loop stops when `n > 0` is false, so the base case is
`n == 0`. The body turns `n` into `n // 10` and `total` into
`total + n % 10`, and these become the arguments of the recursive call.

```python
def sum_digits_iter(n, total):
    """Return total plus the sum of the digits of n."""
    if n == 0:
        return total
    return sum_digits_iter(n // 10, total + n % 10)
```

```python
>>> sum_digits_iter(2027, 0)
11
>>> sum_digits_loop(2027)
11
```

The parameter `total` is an **accumulator**: a parameter that carries the
result so far from one call to the next. Compare this function with
`sum_digits` in section 3. There the addition was deferred and performed on
the way back. Here it is performed before the recursive call, and nothing is
done on the way back.

Read the docstring of `sum_digits_iter` once more. It says what the function
returns for *any* value of `total`, not only for 0. That sentence is the
loop invariant of Week 3 in a new role: it is the specification that makes
the leap of faith possible.

The translation also works in the other direction. This is Euclid's
algorithm as SICP writes it, and you can read last week's loop out of it:

```python
def gcd(a, b):
    """Return the greatest common divisor of the non-negative integers a and b.

    >>> gcd(206, 40)
    2
    >>> gcd(16, 28)
    4
    """
    if b == 0:
        return a
    return gcd(b, a % b)
```

<!-- figure: eval
function: gcd
expand: yes
expr: gcd(206, 40)
expr: gcd(40, 206)
expr: gcd(16, 28)
-->

#### Try it now [Core live] — a loop as a recursion (8 minutes)

This loop computes `b` to the power `n`:

```python
def power_loop(b, n):
    result = 1
    while n > 0:
        result = result * b
        n = n - 1
    return result
```

Define `power_iter(b, n, result)` with the same state variables, so that
`power_iter(b, n, 1)` is `b` to the power `n`. Use no loop, and make the
recursive call a tail call. Then write one sentence that says what
`power_iter(b, n, result)` returns for any `result`.

<details>
<summary>Reveal solution</summary>

```python
def power_iter(b, n, result):
    """Return result times b to the power n.

    >>> power_iter(2, 10, 1)
    1024
    >>> power_iter(3, 0, 1)
    1
    >>> power_iter(5, 2, 4)
    100
    """
    if n == 0:
        return result
    return power_iter(b, n - 1, result * b)
```

The state variables `n` and `result` became parameters. `b` never changes,
but the recursive call must pass it on. The condition `n > 0` became the
base case `n == 0`, and the two assignments of the body became the arguments
`n - 1` and `result * b`.

The sentence is the first line of the docstring. Compare this function with
`power` in Hour 1, which computes `b * power(b, n - 1)`: that multiplication
is deferred, and this one is not.

</details>

### 10. Python keeps every frame

An iterative process needs to remember only its state variables. Python does
not take advantage of that. It creates a frame for every call, and it keeps
the frame until the call returns, even when the call has nothing left to do.
So the limit of about a thousand frames stops `fact_iter` just as it stops
`factorial`:

```python
>>> fact_iter(1, 1, 2000)
Traceback (most recent call last):
  ...
RecursionError: maximum recursion depth exceeded
```

Section 8 said that `fact_iter` defers nothing. This section says that every
call waits. Both are true. Here are the calls of `fact_iter(1, 1, 4)` and of
`factorial(4)`, with what each one returns to the call above it:

```text
fact_iter(1, 1, 4)    returns 24
fact_iter(1, 2, 4)    returns 24
fact_iter(2, 3, 4)    returns 24
fact_iter(6, 4, 4)    returns 24
fact_iter(24, 5, 4)   returns 24

factorial(4)          returns 4 * 6
factorial(3)          returns 3 * 2
factorial(2)          returns 2 * 1
factorial(1)          returns 1 * 1
factorial(0)          returns 1
```

<!-- figure: trace
view: tree
function: fact_iter
function: factorial
run: print(fact_iter(1, 1, 4))
run: print(factorial(4))
start: 5
-->

The figure opens at step 5 of the first run: five calls have started and
none has returned, so five frames exist. Step forward and read the second
line of each box. A call of `fact_iter` returns the value that it received,
because it has nothing left to do. A call of `factorial` still has a
multiplication to do. That is the difference between the two kinds of
process. The number of waiting calls is the same.

The loop of Week 3 runs in one frame and has no such limit:

```python
def fact_loop(n):
    product, counter = 1, 1
    while counter <= n:
        product, counter = counter * product, counter + 1
    return product
```

```python
>>> fact_loop(2000) > 0
True
```

So in Python the two notations of section 9 are not equally good for long
computations. Use this rule in the course.

- **Many steps, nothing deferred:** write a `while` loop. A process that
  takes a million steps needs a loop in Python.
- **Few levels:** recursion is fine. Taking off one digit per call never goes
  deeper than the number of digits. Hour 3 shows processes that halve their
  argument in each call, and they stay shallow even for huge arguments.
- **Problems that are recursive by nature:** from Week 7 on, the data
  themselves are built from smaller data of the same kind. Recursion is then
  the natural way to write the function, and often the only simple one.

In the practice problems of this week the arguments are small enough for
recursion, and loops are not allowed.

> **Supporting.** Python has a function that raises the limit. It does not
> change the fact behind the limit: every waiting call occupies memory. The
> limit only decides how much memory a runaway recursion may use before
> Python stops it.

### 11. Printing in a recursive function

A function that prints makes the order of events visible. This example is
from *Composing Programs*:

```python
def cascade(n):
    """Print n with fewer and fewer digits, and then with more and more."""
    if n < 10:
        print(n)
    else:
        print(n)
        cascade(n // 10)
        print(n)
```

```python
>>> cascade(2027)
2027
202
20
2
20
202
2027
```

The statement before the recursive call is executed **on the way down**,
while the frames are created. The statement after it is executed **on the
way back**, while the calls return. The second `2027` is printed last: its
frame is the first to be created and the last to finish, and it has kept its
own `n` all the time.

<!-- figure: trace
view: frames
function: cascade
run: cascade(2027)
run: cascade(31)
-->

#### Try it now [Core live] — predict the output (5 minutes)

What does the call `down_up(2)` print? Write the lines down in order before
you run it.

```python
def down_up(n):
    if n == 0:
        print("turn")
    else:
        print("down", n)
        down_up(n - 1)
        print("up", n)
```

<details>
<summary>Reveal solution</summary>

```python
>>> down_up(2)
down 2
down 1
turn
up 1
up 2
```

The lines with `down` are printed while the frames for 2 and 1 are created.
The base case prints `turn`. The lines with `up` are printed while the calls
return, so the frame for 1 finishes before the frame for 2.

</details>

### 12. Mutual recursion

A recursion can go through more than one function. A non-negative integer is
even if it is 0, or if the number before it is odd. It is odd if it is not 0
and the number before it is even.

```python
def is_even(n):
    """Return whether the non-negative integer n is even."""
    if n == 0:
        return True
    return is_odd(n - 1)

def is_odd(n):
    """Return whether the non-negative integer n is odd."""
    if n == 0:
        return False
    return is_even(n - 1)
```

```python
>>> is_even(4)
True
>>> is_odd(4)
False
>>> is_odd(7)
True
```

Neither function calls itself, but each calls the other. This is **mutual
recursion**. The rules are the same: there are base cases, and every call
works on a smaller problem.

<!-- figure: trace
view: tree
function: is_even
function: is_odd
run: print(is_even(3))
run: print(is_odd(3))
-->

When Python executes the `def` statement of `is_even`, the name `is_odd` is
not bound yet. That is not an error. A `def` statement does not execute the
body (Week 1). The name `is_odd` is looked up only when `is_even` is called,
and by then both functions exist.

Nobody tests for even numbers in this way: `n % 2 == 0` needs one step. The
example is worth knowing for its shape. In Weeks 14 and 15 the heart of an
interpreter is a pair of functions that call each other.

---

## Hour 3 — Orders of growth

Last week ended with a habit: after "is it correct?", ask "how many steps?".
This hour makes the question precise and answers it for recursive functions.

### 13. Two resources: steps and space

A process uses two resources.

- **Time:** the number of steps that it performs. We count one kind of step,
  such as multiplications or calls. We do not measure seconds, because
  seconds depend on the computer.
- **Space:** how much it has to remember at one moment. For a recursive
  function, that is the number of frames that exist at the same time.

For `factorial(n)` the two counts are easy.

| | Multiplications | Frames at the same time |
|---|---|---|
| `factorial(n)`, a recursive process | `n` | `n + 1` |
| `fact_loop(n)`, a loop | `n` | 1 |

The exact counts matter less than the way they **grow**. If `n` doubles, the
number of multiplications doubles. We say that the time of `factorial` grows
*in proportion to* `n`, or that it is **linear** in `n`, and we write Θ(`n`),
read "theta of n". The space of `factorial` is also Θ(`n`). The space of the
loop does not grow at all: it is **constant**, written Θ(1). How a resource
grows with the size of the problem is its **order of growth**.

| Order of growth | Name | When `n` doubles, the count | Where we have seen it |
|---|---|---|---|
| Θ(1) | constant | stays the same | the space of a loop |
| Θ(log `n`) | logarithmic | grows by a fixed amount | this hour |
| Θ(`n`) | linear | doubles | the steps and the space of `factorial` |
| Θ(`n`²) | quadratic | becomes four times as large | a loop inside a loop (Week 3) |
| Θ(2ⁿ) | exponential | is squared | section 16 |

> **Supporting.** The exact definition, from SICP: a count R(`n`) has order
> of growth Θ(f(`n`)) if there are two positive constants such that R(`n`)
> lies between the first constant times f(`n`) and the second constant times
> f(`n`), for every `n` that is large enough. So constant factors and small
> additions do not matter: `3 * n + 5` steps and `n` steps are both Θ(`n`).

To count the steps of a recursive function, write the function once more and
compute a count in place of the value. The base case costs nothing. The
recursive case costs one step more than the smaller problem.

```python
def factorial_steps(n):
    """Return the number of multiplications that factorial(n) performs."""
    if n == 0:
        return 0
    return 1 + factorial_steps(n - 1)
```

```python
>>> factorial_steps(4)
4
>>> factorial_steps(500)
500
```

For `factorial` nobody needs a program to see that the answer is `n`. The
same method will count a process below whose answer is not obvious.

### 14. Exponentiation in fewer steps

Here is `power` from Hour 1 again, under the name that SICP gives it:

```python
def expt(b, n):
    """Return b to the power n, for a non-negative integer n."""
    if n == 0:
        return 1
    return b * expt(b, n - 1)
```

```python
>>> expt(2, 10)
1024
```

It is a linear recursive process: `n` multiplications and `n + 1` frames,
so Θ(`n`) time and Θ(`n`) space. The iterative version, `power_iter` or a
loop, also needs `n` multiplications.

Fewer multiplications are enough. To compute `b` to the power 8, do not
multiply by `b` seven times. Square three times:

```text
b²  = b  × b
b⁴  = b² × b²
b⁸  = b⁴ × b⁴
```

This works for every exponent, with one more rule for odd exponents:

```text
bⁿ = (b^(n/2))²      if n is even
bⁿ = b × b^(n−1)     if n is odd
b⁰ = 1
```

```python
def square(x):
    return x * x

def fast_expt(b, n):
    """Return b to the power n, for a non-negative integer n.

    >>> fast_expt(2, 10)
    1024
    >>> fast_expt(3, 13)
    1594323
    """
    if n == 0:
        return 1
    if n % 2 == 0:
        return square(fast_expt(b, n // 2))
    return b * fast_expt(b, n - 1)
```

```python
>>> fast_expt(2, 10)
1024
>>> expt(2, 500) == fast_expt(2, 500)
True
>>> fast_expt(2, 100000) % 1000000
109376
```

The method is called **successive squaring**. The last line computes a
number with more than thirty thousand digits and displays its last six.
`expt(2, 100000)` cannot do that: it would need 100001 frames.

<!-- figure: eval
function: square
function: expt
function: fast_expt
expand: yes
expr: fast_expt(2, 10)
expr: expt(2, 5)
expr: fast_expt(3, 5)
-->

How many multiplications does `fast_expt` perform? Count them with the
method of section 13. Each call that is not the base case performs one
multiplication, in `square` or by `b`:

```python
def fast_expt_steps(n):
    """Return the number of multiplications that fast_expt(b, n) performs."""
    if n == 0:
        return 0
    if n % 2 == 0:
        return 1 + fast_expt_steps(n // 2)
    return 1 + fast_expt_steps(n - 1)
```

```python
>>> fast_expt_steps(10)
5
>>> fast_expt_steps(1000)
15
>>> fast_expt_steps(1000000)
26
```

| `n` | Multiplications of `expt` | Multiplications of `fast_expt` |
|-----|---------------------------|--------------------------------|
| 10 | 10 | 5 |
| 100 | 100 | 9 |
| 1000 | 1000 | 15 |
| 1000000 | 1000000 | 26 |
| 1000000000 | 1000000000 | 42 |

When `n` becomes a thousand times as large, `fast_expt` needs about ten more
multiplications, not a thousand times as many. The reason is the halving.
An odd exponent is followed by an even one, so the exponent is halved at
least in every second call. A number can be halved only a few times before
it reaches 1: one thousand about 10 times, one million about 20 times, one
billion about 30 times. The number of halvings is the **logarithm** of `n`
to the base 2, written log₂ `n`. So the time of `fast_expt` is Θ(log `n`).
Doubling `n` costs one more squaring.

The space is Θ(log `n`) as well, because every call waits for the next one.
That is good news in Python: `fast_expt(2, 100000)` is only 23 frames
deep. Recursion that halves its argument never comes near the limit of
section 10.

> **Lisp connection.** This is `fast-expt` of SICP section 1.2.4:
>
> ```scheme
> (define (fast-expt b n)
>   (cond ((= n 0) 1)
>         ((even? n) (square (fast-expt b (/ n 2))))
>         (else (* b (fast-expt b (- n 1))))))
> ```
>
> SICP then asks for the same idea as an iterative process (Exercise 1.16).
> Problem 15 of last week's practice set, Fast Modular Exponentiation, was
> that exercise with a modulus added.

#### Try it now [Core live] — count the halvings (6 minutes)

Define `count_halvings(n)`, which returns how many times a positive integer
`n` can be halved with `//` before it reaches 1. For example, 8 becomes 4,
then 2, then 1: three halvings. Use recursion.

<details>
<summary>Reveal solution</summary>

```python
def count_halvings(n):
    """Return how many times the positive integer n can be halved to reach 1.

    >>> count_halvings(8)
    3
    >>> count_halvings(1)
    0
    >>> count_halvings(1000)
    9
    >>> count_halvings(1000000)
    19
    """
    if n == 1:
        return 0
    return 1 + count_halvings(n // 2)
```

This function *is* the logarithm to the base 2, rounded down. Its values
are small even for large arguments: a million gives 19, and a number with a
hundred digits gives at most 332. Whenever a process halves its problem in
each step, the number of steps is a logarithm.

</details>

#### Try it now [Core live] — count by hand (5 minutes)

How many multiplications does `fast_expt(b, 100)` perform? Do not run
anything. Write down the chain of exponents, starting with 100, and count.

<details>
<summary>Reveal solution</summary>

The exponents are 100, 50, 25, 24, 12, 6, 3, 2, 1, 0. Each arrow in this
chain is one call that multiplies once, and there are nine arrows.

```python
>>> fast_expt_steps(100)
9
```

`expt(b, 100)` performs 100 multiplications.

</details>

### 15. Euclid's algorithm, counted

Section 9 wrote Euclid's algorithm as a recursive function with a tail call.
Count its steps in the same way:

```python
def gcd_steps(a, b):
    """Return the number of remainders that gcd(a, b) computes."""
    if b == 0:
        return 0
    return 1 + gcd_steps(b, a % b)
```

```python
>>> gcd_steps(206, 40)
4
>>> gcd_steps(1000000, 999999)
2
>>> gcd_steps(832040, 514229)
28
```

Even the slowest of these, a pair of neighbouring Fibonacci numbers, needs
only 28 steps for six-digit arguments. The number of steps of Euclid's
algorithm grows as the logarithm of its arguments. So the recursive `gcd`
is safe in Python for numbers of any size that you will meet.

> **Supporting.** The reason is *Lamé's theorem*, which last week's notes
> quoted from SICP section 1.2.5: if Euclid's algorithm needs `k` steps,
> then the smaller argument is at least the `k`-th Fibonacci number.
> Fibonacci numbers grow exponentially, so `k` grows logarithmically. A
> consequence is easy to remember: the number of steps is at most five
> times the number of decimal digits of the smaller argument.

### 16. One call or two?

This function returns the largest digit of a number. It is correct.

```python
def slow_max_digit(n):
    """Return the largest digit of the non-negative integer n."""
    if n < 10:
        return n
    if n % 10 > slow_max_digit(n // 10):
        return n % 10
    return slow_max_digit(n // 10)
```

```python
>>> slow_max_digit(2027)
7
>>> slow_max_digit(9081)
9
```

Look at what happens when the last digit is *not* larger than the largest
digit of the rest. The condition calls `slow_max_digit(n // 10)`, and then
the last line calls it again, for the same argument. Each of these two
calls may do the same to the next smaller number. For a number that
consists of `d` nines, the number of calls is

```python
def slow_calls(d):
    """Return the number of calls that slow_max_digit makes for d nines."""
    if d == 1:
        return 1
    return 1 + 2 * slow_calls(d - 1)
```

```python
>>> slow_calls(3)
7
>>> slow_calls(10)
1023
>>> slow_calls(20)
1048575
>>> slow_calls(40)
1099511627775
```

One more digit doubles the work. This is **exponential** growth, Θ(2ᵈ) for
`d` digits. At ten million calls a second, forty nines take about thirty
hours.

The repair is to make the recursive call once and to bind its value to a
name:

```python
def max_digit(n):
    """Return the largest digit of the non-negative integer n.

    >>> max_digit(2027)
    7
    >>> max_digit(9081)
    9
    """
    if n < 10:
        return n
    rest = max_digit(n // 10)
    if n % 10 > rest:
        return n % 10
    return rest
```

```python
>>> max_digit(10 ** 40 - 1)
9
```

Forty calls, and the answer is there at once. Keep this as a rule: **when a
function needs the value of a recursive call twice, call once and name the
value.** A process in which one call leads to two or more recursive calls is
called *tree-recursive*. Some problems need such processes, and Week 8
studies them. Here the second call was only an accident.

The figure draws the calls. Three nines take 7 calls and four nines take
15, and a box with a dashed border is a call that was made before with
the same argument. The third run is `max_digit` for four nines: 4 calls,
one below the other.

<!-- figure: trace
view: tree
function: slow_max_digit
function: max_digit
run: print(slow_max_digit(999))
run: print(slow_max_digit(9999))
run: print(max_digit(9999))
-->

---

## Summary

- A **recursive function** calls itself. It has a **base case**, which is
  answered at once, and a **recursive case**, which calls the function for a
  **smaller problem** and combines the result.
- Every call has its own frame and its own local names. A call that has made
  a recursive call waits until that call returns.
- To check a recursive function, take the **leap of faith**: check the base
  case, assume that the recursive call is right, and check the combination.
  Also check that every call comes closer to a base case.
- Mistakes: no base case, a base case that is not reached, a call that makes
  no progress, a missing `return`. Python stops an endless recursion with a
  `RecursionError`.
- The substitution model shows the **shape of a process**. A **recursive
  process** expands into a chain of **deferred operations** and then
  contracts. An **iterative process** keeps the same shape: its state
  variables are all there is.
- A **tail call** is a recursive call whose value is returned at once. A
  recursive function with tail calls describes an iterative process, and its
  extra parameters are **accumulators**. It corresponds to a `while` loop,
  part by part.
- Python keeps a frame for every call, tail call or not, and allows about a
  thousand frames. Long iterative processes need a `while` loop in Python.
- Statements before a recursive call run on the way down. Statements after
  it run on the way back.
- The **order of growth** says how the steps and the space of a process grow
  with its argument: constant, logarithmic, linear, quadratic, exponential.
- **Successive squaring** computes a power in Θ(log `n`) steps. A process
  that halves its problem in each step is logarithmic.
- Do not make the same recursive call twice. Call once and name the value.

---

## Self-check: what would Python display?

Predict the display of each numbered item, then open the answers. Each item
starts in a fresh interpreter.

**1.**

```python
def f(n):
    if n == 0:
        return 0
    return n + f(n - 1)

print(f(4))
```

**2.**

```python
def g(n):
    if n < 10:
        return 1
    return 1 + g(n // 100)

print(g(2027), g(5), g(123456))
```

**3.**

```python
def k(n, acc):
    if n == 0:
        return acc
    return k(n // 10, acc * 10 + n % 10)

print(k(123, 0), k(40, 7))
```

**4.**

```python
def m(n):
    if n == 0:
        return 0
    m(n - 1)

print(m(0), m(3))
```

**5.**

```python
def p(b, n):
    if n == 0:
        return 1
    if n % 2 == 0:
        return p(b * b, n // 2)
    return b * p(b, n - 1)

print(p(2, 5), p(3, 4))
```

**6.**

```python
def h(n):
    if n > 0:
        h(n - 1)
        print(n)

h(3)
```

**7.**

```python
def q(a, b):
    if b == 0:
        return a
    print(a, b)
    return q(b, a % b)

print(q(48, 18))
```

<details>
<summary>Reveal answers</summary>

The last line of each of the first five items displays:

```python
>>> print(f(4))
10
>>> print(g(2027), g(5), g(123456))
3 1 4
>>> print(k(123, 0), k(40, 7))
321 704
>>> print(m(0), m(3))
0 None
>>> print(p(2, 5), p(3, 4))
32 81
```

- Item 1: `f(4)` is 4 + 3 + 2 + 1 + 0.
- Item 2: `g` removes *two* digits in each call, so it counts pairs of
  digits: 2027 gives 20 and then 0, which is three calls.
- Item 3: the accumulator collects the digits of `n` from the right, so
  `k(n, 0)` reverses `n`. In `k(40, 7)` the digits 0 and 4 are appended to 7.
- Item 4: the recursive case has no `return`, so every call except `m(0)`
  returns `None`. No error occurs, because nothing is done with the `None`.
- Item 5: `p` is successive squaring written with an accumulating base:
  2⁵ = 2 × 4², and 3⁴ = 9² = 81¹.

```python
>>> h(3)
1
2
3
```

Item 6: `print(n)` comes after the recursive call, so the numbers are
printed on the way back, the smallest first. The base case is `n == 0`,
where the function does nothing.

```python
>>> print(q(48, 18))
48 18
18 12
12 6
6
```

Item 7: `q` is Euclid's algorithm, and it prints its arguments on the way
down. The outer `print` displays the value 6 last, after every call has
returned.

</details>

---

## Looking ahead

Exam 2, this week, covers the loops of Week 3. Recursion is examined in
Exam 3, next week. Look once more at `sum_to`, `factorial`, and `power`:
they have the same shape, and only the base value and the combination
differ. Next week's lecture is about **higher-order functions**: functions
that take other functions as arguments or return them. With them, a shape
like this is written once and used for all three.

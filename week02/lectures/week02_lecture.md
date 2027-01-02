# Week 2 Lecture Notes — Conditional Computation

> Part I · Elements of Programming · Reading: *Composing Programs* 1.5
> (Statements; Compound Statements; Local Assignment; Conditional Statements;
> Testing); *SICP* 1.1.6 and Exercises 1.5–1.6

---

## Student route

- **Core:** write a predicate that returns a boolean expression; combine
  conditions with `and`, `or`, and `not`; write a case analysis with `if`,
  `elif`, and `else` that covers every case in a correct order; explain why
  `if` cannot be an ordinary function.
- **Practice:** work through the [Week 2 practice problems](../practice/README.md).
  Their four levels are those of an examination: problems 1–5 are
  Fundamental, like its Problem 1; problems 6–10 are Standard, like
  Problem 2; problems 11–14 are Intermediate, like Problem 3; and
  problems 15–16 are Challenging, like Problem 4. The minimum is
  problems 1–10. But Problems 3 and 4 of an examination carry 6 of its 10
  points, so go on to problems 11–16 when you can. Problem 21 asks for
  tests, not for a function: you write the tests that tell a right function
  from wrong ones (Standard). The [examples](../examples/) are complete
  programs that you can run and change.
- **Lab:** the [Week 2 lab](../lab/week02_lab.md) is a mock examination on
  the online judge: four new problems in 90 minutes, under the rules of an
  examination and without a grade. The same problems are problems 17–20 of
  the practice problems. Do not open them before the lab.
- **Review:** solve two earlier problems again, without looking at your old
  solutions:
  [Ones and Tens](../../week01/practice/README.md#p04-ones-and-tens)
  (Week 1, problem 4: the last digits of a number, with `//` and `%`) and
  [Area of a Ring](../../week01/practice/README.md#p06-area-of-a-ring)
  (Week 1, problem 6: a function that calls a helper function). On the
  website, **Start over** gives the empty starter back. Solving an old
  problem again after a week or more is what keeps it in your memory. The
  notes of Weeks 2 to 15 name two each.
- **Supporting ideas:** true and false values that are not booleans,
  De Morgan's laws, and the comparison of floats matter less this week than
  the evaluation rules and the design of a case analysis.
- **Lisp connection:** boxes marked *Lisp connection* show the same idea in
  Scheme, the language of SICP. They explain where the ideas come from. They
  are not examined.

**Examinations.** There is no examination this week. Exam 1, in Week 3, covers
Week 1 and this week. The lab of this week is a rehearsal of it.

---

## Learning objectives

By the end of this lecture, you should be able to:

1. Evaluate expressions built from comparison operators and from `and`, `or`,
   and `not`, and say which parts of them are evaluated.
2. Write a predicate whose body returns a boolean expression directly.
3. Use short-circuit evaluation to guard a computation that is not always
   safe.
4. Trace a conditional statement: say which conditions are evaluated and
   which suite is executed.
5. Design a case analysis that covers every allowed input and tests its
   conditions in a correct order, and write it as a conditional statement or
   as a conditional expression.
6. Explain, with the evaluation rule for call expressions, why `if`, `and`,
   and `or` cannot be ordinary functions.
7. Choose tests that reach every case and both sides of every boundary, and
   write them as doctests and `assert` statements.

---

## Three-hour plan

| Hour | Main question | In-class production |
|------|---------------|---------------------|
| 1 | How does a program ask a yes-or-no question? | Write predicates; predict which operands of `and` and `or` are evaluated |
| 2 | How does a program choose what to compute? | Design a case analysis with its examples first; simplify predicates |
| 3 | Why is `if` not a function, and how do we know that every case is right? | Run an experiment on the order of evaluation; find inputs that expose bugs |

Each hour has about 15 minutes of **Try it now** exercises. As in Week 1,
predict on paper, run the code, and explain the result with a rule from these
notes. Open **Reveal solution** only after you have made an attempt.

---

## Hour 1 — Asking questions: booleans and predicates

### 1. Functions that decide

Every function of Week 1 applies one formula to all of its arguments:
`square`, `circle_area`, `to_celsius`. Many computations are not like that.
The absolute value of a number is defined by cases:

```text
            x     if x > 0
   |x|  =   0     if x = 0
           -x     if x < 0
```

A definition of this kind is a **case analysis**. To write it as a program we
need two new things:

- a way to ask a question whose answer is yes or no, such as "is `x` greater
  than zero?" (Hour 1);
- a way to choose what to compute, depending on the answer (Hour 2).

Hour 3 explains why choosing needs a rule of its own, and how to test a
function that has cases.

There is a second reason to take cases seriously. [Week 1](../../week01/lectures/week01_lecture.md)
named three things that remain your job when an AI system writes the code.
The first was saying exactly what you want. That means saying what happens in
*every* case, including the ones at the edges. Most wrong programs, whoever
wrote them, are right in the typical case and wrong in a case that nobody
thought about.

### 2. Comparisons and boolean values

A comparison is an expression. Its value is not a number:

```python
>>> 3 < 5
True
>>> 3 > 5
False
>>> 2 + 2 == 4
True
>>> 2 + 2 != 4
False
```

`True` and `False` are the two **boolean values**, named after the
mathematician George Boole. Their type is called `bool`. Python has six
**comparison operators**:

| Operator | Meaning | Example | Value |
|----------|---------|---------|-------|
| `<` | less than | `3 < 5` | `True` |
| `<=` | less than or equal to | `5 <= 5` | `True` |
| `>` | greater than | `3 > 5` | `False` |
| `>=` | greater than or equal to | `3 >= 5` | `False` |
| `==` | equal to | `2 + 2 == 4` | `True` |
| `!=` | not equal to | `2 + 2 != 4` | `False` |

Arithmetic operators are applied before comparison operators, so
`1 + 2 < 2 * 2` compares `3` with `4`.

**`=` binds, `==` asks.** The two are easy to confuse and completely
different:

```python
>>> x = 5
>>> x == 5
True
>>> x == 6
False
>>> x
5
```

`x = 5` is an assignment statement. It binds a name and has no value.
`x == 5` is an expression. It has a value, and it changes nothing. That value
is a value like any other: it can be bound to a name, passed as an argument,
and returned by a function.

> **Supporting.** An integer and a float are equal when they stand for the
> same number: `7 == 7.0` is `True`. But a float is an approximation
> (Week 1), so `0.1 + 0.2 == 0.3` is `False`. To compare two floats, ask
> whether they are close, for example `abs(a - b) < 0.000001`. Integers
> never have this problem.

### 3. Predicates

A function that returns `True` or `False` is called a **predicate**.

```python
def is_odd(n):
    return n % 2 == 1
```

```python
>>> is_odd(7)
True
>>> is_odd(10)
False
```

The body returns the value of the comparison: `is_odd(7)` is the value of
`7 % 2 == 1`, which is `True`. By convention, the name of a predicate reads
like a question with a yes-or-no answer: `is_odd`, `is_leap_year`, `divides`.

```python
def divides(d, n):
    """Return whether d divides n without a remainder. d is not zero.

    >>> divides(3, 12)
    True
    >>> divides(5, 12)
    False
    """
    return n % d == 0
```

A predicate is a function, so everything from Week 1 applies to it. It can be
documented and tested, it can be used to define other functions, and a call
to it can stand wherever a boolean value is needed. From Hour 2 on, that is
its main use.

### 4. Combining conditions: `and`, `or`, `not`

Questions can be combined: "is `n` at least 0 *and* at most 9?" Python has
three **boolean operators** for this. A **truth table** gives their complete
meaning:

| `a` | `b` | `a and b` | `a or b` | `not a` |
|-----|-----|-----------|----------|---------|
| `True` | `True` | `True` | `True` | `False` |
| `True` | `False` | `False` | `True` | `False` |
| `False` | `True` | `False` | `True` | `True` |
| `False` | `False` | `False` | `False` | `True` |

Look at the first row: `a or b` is true when at least one of the two is true,
and so also when both are. In everyday speech "or" often means "one or the
other, but not both". In Python it never means that.

A digit is a whole number from 0 to 9:

```python
def is_digit(n):
    return 0 <= n and n <= 9
```

```python
>>> is_digit(7)
True
>>> is_digit(10)
False
>>> not is_digit(10)
True
```

Python also accepts the notation of mathematics. The **chained comparison**
`0 <= n <= 9` means `0 <= n and n <= 9`.

**Precedence.** In an expression without parentheses, arithmetic operators
are applied first, then comparison operators, then `not`, then `and`, and
`or` last.

```python
>>> not 1 == 2
True
>>> True or False and False
True
>>> (True or False) and False
False
```

`not 1 == 2` means `not (1 == 2)`. The second line means
`True or (False and False)`, because `and` is applied before `or`. When an
expression mixes `and` and `or`, write the parentheses even where Python does
not need them. A reader should not have to remember the table.

<!-- figure: eval
expr: not 1 == 2
expr: True or False and False
expr: (True or False) and False
-->

**Building a condition in steps.** The rule for leap years in the Gregorian
calendar has three parts:

1. A year that is divisible by 4 is a leap year,
2. except that a year divisible by 100 is not,
3. except that a year divisible by 400 is.

Translate one part at a time:

```text
part 1               year % 4 == 0
parts 1 and 2        year % 4 == 0 and year % 100 != 0
parts 1, 2, and 3    (year % 4 == 0 and year % 100 != 0) or year % 400 == 0
```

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
    return (year % 4 == 0 and year % 100 != 0) or year % 400 == 0
```

The four examples were not picked at random. They are an ordinary leap year,
an ordinary year, a century that is not a leap year, and a century that is.
Hour 3 returns to this way of choosing examples.

<!-- figure: eval
expand: yes
function: is_leap_year
expr: is_leap_year(2028)
expr: is_leap_year(2027)
expr: is_leap_year(1900)
expr: is_leap_year(2000)
-->

> **Supporting.** Two rules, called *De Morgan's laws*, say how to negate a
> compound condition: `not (a and b)` is the same as `(not a) or (not b)`,
> and `not (a or b)` is the same as `(not a) and (not b)`. For example,
> "`n` is not a digit" is `not (0 <= n and n <= 9)`, which is the same as
> `n < 0 or n > 9`. Negating a comparison turns `<=` into `>` and `<` into
> `>=`.

#### Try it now [Core live] — three predicates (7 minutes)

Define each predicate with a body that is a single `return` statement.

1. `is_two_digit(n)`: the integer `n` is at least 10 and at most 99.
2. `is_outside(x, low, high)`: `x` is smaller than `low` or larger than
   `high`.
3. `same_sign(a, b)`: `a` and `b` are both positive or both negative.

<details>
<summary>Reveal solution</summary>

```python
def is_two_digit(n):
    return 10 <= n <= 99

def is_outside(x, low, high):
    return x < low or x > high

def same_sign(a, b):
    return (a > 0 and b > 0) or (a < 0 and b < 0)
```

```python
>>> is_two_digit(10)
True
>>> is_two_digit(100)
False
>>> is_outside(11, 1, 10)
True
>>> same_sign(-2, -7)
True
>>> same_sign(0, 3)
False
```

`is_outside` could also be written `not (low <= x <= high)`. By De Morgan's
laws the two say the same. Zero is neither positive nor negative, so
`same_sign(0, 3)` is `False`. The wording of the task decided that, not the
code: when you write a predicate, read the task again for the cases at the
edge.

</details>

### 5. Short-circuit evaluation

The operators `and` and `or` do something that no function of Week 1 can do.
Look at this expression, with `x` bound to zero:

```python
>>> x = 0
>>> x != 0 and 1 / x > 2
False
```

Dividing by zero is an error, and yet there is no error message. The reason:
`1 / x` was never evaluated.

> **Evaluation rules for `and` and `or`**
>
> - `<left> and <right>`: evaluate `<left>`. If its value is false, that
>   value is the value of the whole expression, and `<right>` is not
>   evaluated. Otherwise, the value of `<right>` is the value of the whole
>   expression.
> - `<left> or <right>`: evaluate `<left>`. If its value is true, that value
>   is the value of the whole expression, and `<right>` is not evaluated.
>   Otherwise, the value of `<right>` is the value of the whole expression.

This is called **short-circuit evaluation**. Python stops as soon as the
answer is known. If the left side of an `and` is false, the result is false
whatever the right side is. If the left side of an `or` is true, the result is
true.

**Making evaluation visible.** How can we be sure that the right side is
skipped? Give the operands a side effect. This function returns its argument
unchanged, and prints a line while doing so:

```python
def loud(value):
    print("evaluating", value)
    return value
```

```python
>>> loud(False) and loud(True)
evaluating False
False
>>> loud(False) or loud(True)
evaluating False
evaluating True
True
```

In the first line only one operand is evaluated. `loud` is a non-pure
function, used on purpose: its output is a record of what was evaluated and
in which order. Keep this trick. We use it again in Hour 3.

<!-- figure: eval
function: loud
expr: loud(False) and loud(True)
expr: loud(False) or loud(True)
expr: loud(True) and loud(False)
expr: loud(True) or loud(False)
-->

**Guards.** Short-circuit evaluation lets the left operand protect the right
one. A condition that makes the rest of an expression safe is called a
**guard**. The guard must come first:

```python
>>> x = 0.25
>>> x != 0 and 1 / x > 2
True
>>> x = 0
>>> x != 0 and 1 / x > 2
False
>>> 1 / x > 2 and x != 0
Traceback (most recent call last):
  ...
ZeroDivisionError: division by zero
```

In logic, "A and B" and "B and A" mean the same. In Python they have the same
truth table, but they are not evaluated in the same way.

<!-- figure: eval
setup: x = 0
expr: x != 0 and 1 / x > 2
error: 1 / x > 2 and x != 0
-->

> **Supporting.** *True values and false values.* The boolean operators also
> accept values that are not booleans. Python treats `0`, `0.0`, and `None`
> as **false values** and every other number as a **true value**. That is why
> the rules above say "false" and "true", not `False` and `True`. Because
> the value of the whole expression is the value of one operand, `3 and 5`
> is `5`, and `0 or 7` is `7`. Only `not` always gives `True` or `False`. In
> this course, give `and` and `or` real booleans, and make every predicate
> return `True` or `False`. The tests of the practice problems and of the
> examinations treat `1` and `True` as different results.

> **Lisp connection.** SICP introduces predicates and the same three
> operations in section 1.1.6:
>
> ```scheme
> (and (> x 5) (< x 10))
>
> (define (>= x y)
>   (or (> x y) (= x y)))
>
> (define (>= x y)
>   (not (< x y)))
> ```
>
> Scheme writes `=` where Python writes `==`. The first expression is
> Python's `x > 5 and x < 10`. SICP evaluates `and` and `or` from left to
> right and stops early, exactly as Python does, and it adds a remark that
> Hour 3 will explain: "`and` and `or` are special forms, not procedures,
> because the subexpressions are not necessarily all evaluated. `Not` is an
> ordinary procedure."

#### Try it now [Core live] — which operands are evaluated? (8 minutes)

With `loud` defined as above, predict everything that the interpreter
displays after each line.

```python
loud(3 > 2) or loud(1 > 2)
loud(1 > 2) and loud(3 > 2)
not loud(False) and loud(True)
```

Then repair a predicate. `divides(d, n)` from section 3 stops with a
`ZeroDivisionError` when `d` is zero. Define `divides_safely(d, n)`, which
returns `False` in that case and otherwise does what `divides` does.

<details>
<summary>Reveal solution</summary>

```python
>>> loud(3 > 2) or loud(1 > 2)
evaluating True
True
>>> loud(1 > 2) and loud(3 > 2)
evaluating False
False
>>> not loud(False) and loud(True)
evaluating False
evaluating True
True
```

The operand `3 > 2` is evaluated to `True` before `loud` is applied, so the
printed line shows `True`. In the last line `not` is applied before `and`:
the expression is `(not loud(False)) and loud(True)`. Its left side is true,
so the right side has to be evaluated.

```python
def divides_safely(d, n):
    return d != 0 and n % d == 0
```

```python
>>> divides_safely(3, 12)
True
>>> divides_safely(0, 12)
False
```

The guard `d != 0` comes first. When it is false, `n % d` is never evaluated.

</details>

---

## Hour 2 — Choosing: conditional statements and expressions

### 6. The conditional statement

Now the choice itself. Here is the case analysis from section 1 as a
function:

```python
def absolute_value(x):
    """Return the absolute value of x."""
    if x > 0:
        return x
    elif x == 0:
        return 0
    else:
        return -x
```

```python
>>> absolute_value(-3)
3
>>> absolute_value(0)
0
>>> absolute_value(2.5)
2.5
```

The body is one **conditional statement**. It consists of **clauses**:

```text
    if x > 0:           if clause:    a header with a condition
        return x                      and its suite
    elif x == 0:        elif clause:  a header with a condition
        return 0                      and its suite
    else:               else clause:  a header without a condition
        return -x                     and its suite
```

Each clause has a **header**, which ends with a colon, and a **suite**: the
statements indented below the header. A conditional statement has exactly one
`if` clause, then any number of `elif` clauses (`elif` is short for "else
if"), and then at most one `else` clause. A suite can hold any statements,
including further conditional statements.

> **Execution rule for conditional statements**
>
> Consider the clauses in order, from top to bottom.
>
> 1. Evaluate the condition in the header of the clause. An `else` clause has
>    no condition and always counts as true.
> 2. If the value is true, execute the suite of this clause and skip all the
>    clauses that follow.
> 3. If the value is false, go on to the next clause. If there is none, the
>    statement is finished and no suite was executed.

Three things follow from the rule. **At most one suite is executed.** A
condition is evaluated only if all the conditions above it were false. And
the order of the clauses can matter. Here is the rule at work for the call
`absolute_value(-3)`:

```text
absolute_value(-3)            local frame:  x → -3

    if x > 0:                 -3 > 0   is False    go to the next clause
        return x
    elif x == 0:              -3 == 0  is False    go to the next clause
        return 0
    else:                     no condition         execute this suite
        return -x             the call returns 3
```

<!-- figure: trace
view: frames
function: absolute_value
run: print(absolute_value(-3))
run: print(absolute_value(0))
run: print(absolute_value(2.5))
-->

> **Lisp connection.** The absolute value is the first case analysis in SICP
> (section 1.1.6). Scheme has a special form for case analysis, `cond`:
>
> ```scheme
> (define (abs x)
>   (cond ((> x 0) x)
>         ((= x 0) 0)
>         ((< x 0) (- x))))
> ```
>
> Each clause `(<p> <e>)` pairs a predicate with an expression. The
> predicates are evaluated in order until one is true, and the value of its
> expression is the value of the whole `cond`. That is the rule in the box
> above. Python's `if`, `elif`, `else` is `cond` written line by line.

### 7. One function, three ways

The three clauses follow the mathematical definition word for word. Two
clauses are enough, because `x` and `-x` are the same number when `x` is
zero:

```python
def absolute_value(x):
    if x < 0:
        return -x
    else:
        return x
```

The `else` clause means "in every other case". Here those are zero and all
positive numbers. Because a `return` statement ends the call, the same
function is often written without `else`:

```python
def absolute_value(x):
    if x < 0:
        return -x
    return x
```

The last line is reached only when the condition was false.

The third way uses no statement at all for the choice. A **conditional
expression** chooses between two values:

```python
def absolute_value(x):
    return -x if x < 0 else x
```

> **Evaluation rule for `<consequent> if <condition> else <alternative>`**
>
> 1. Evaluate `<condition>`.
> 2. If its value is true, the value of the whole expression is the value of
>    `<consequent>`, and `<alternative>` is not evaluated.
> 3. Otherwise, the value of the whole expression is the value of
>    `<alternative>`, and `<consequent>` is not evaluated.

Read it aloud from left to right: "minus `x` if `x` is negative, else `x`".
A conditional expression is an expression, so it can appear wherever a value
is needed, for example in `10 + (1 if x > 0 else 0)`.

All three definitions describe the same function, and a caller cannot tell
which one is in use. Which form should you write?

- Use a **conditional expression** to choose between two simple values.
- Use a **conditional statement** when there are more than two cases, or when
  a case needs more than one statement.
- Do not put a conditional expression inside another one. It is legal, and
  nobody can read it.

Python has the absolute value built in, as `abs`.

> **Lisp connection.** SICP gives the same shorter versions. The two-way
> choice can be written with `cond` and `else`, or with the special form
> `if`:
>
> ```scheme
> (define (abs x)
>   (cond ((< x 0) (- x))
>         (else x)))
>
> (define (abs x)
>   (if (< x 0)
>       (- x)
>       x))
> ```
>
> The general form is `(if <predicate> <consequent> <alternative>)`. In
> Scheme, `if` is an expression: it has a value. So it corresponds to
> Python's conditional expression `-x if x < 0 else x`, with the three parts
> in a different order. Scheme has no statements at all. Python separates
> statements, which are executed, from expressions, which have values.

**Strings as results.** A function can return a piece of text instead of a
number. A piece of text in quotation marks is a **string**:

```python
def parity(n):
    return "even" if n % 2 == 0 else "odd"
```

```python
>>> parity(10)
'even'
>>> print(parity(7))
odd
>>> parity(10) == "even"
True
>>> "even" == "Even"
False
```

The interpreter displays a string value in quotation marks, and it usually
chooses single ones. `"even"` and `'even'` are two ways to write the same string:
the quotation marks are not part of the text. `print` displays the text
alone, as the fourth line of the session shows. Two strings are equal when
they consist of exactly the same characters. For now we use a string only as
a whole: we return it, print it, and compare it with `==`.

### 8. Designing a case analysis

Writing `if` and `elif` is the easy part. The work is in choosing the cases.
Take this task:

> A museum sells tickets by age. Children under 6 enter free. Visitors from
> 6 to 17 pay 150. Visitors from 18 to 64 pay 300. Visitors of 65 or more pay
> 150. The age is a whole number of years, 0 or more.

**Step 1: draw the cases.**

```text
age       0 ......... 5 | 6 ........ 17 | 18 ....... 64 | 65 ........
price           0       |      150      |      300      |     150
```

Check two properties before you write any code. The cases must be
**exhaustive**: every allowed input belongs to some case. And they should be
**mutually exclusive**: no input belongs to two cases.

**Step 2: write one clause per case, in order.** The second case could be
written in full, as `elif 6 <= age <= 17`. The execution rule makes that
unnecessary: when the second clause is reached, we already know that
`age < 6` is false.

```python
def ticket_price(age):
    """Return the price of a museum ticket for a visitor of the given age.

    >>> ticket_price(5)
    0
    >>> ticket_price(6)
    150
    >>> ticket_price(40)
    300
    >>> ticket_price(65)
    150
    """
    if age < 6:
        return 0
    elif age < 18:
        return 150
    elif age < 65:
        return 300
    else:
        return 150
```

This is the usual style. It walks along the number line in one direction, and
each number of the task (6, 18, 65) appears exactly once.

**The price of the short form: the order now matters.** Here are the same
four clauses in a different order:

```python
def ticket_price_wrong(age):
    if age < 65:
        return 300
    elif age < 18:
        return 150
    elif age < 6:
        return 0
    else:
        return 150
```

```python
>>> ticket_price_wrong(40)
300
>>> ticket_price_wrong(3)
300
```

The first condition is true for every age below 65, so the second and third
clauses can never be chosen. Python reports no error. The function is right
for adults and wrong for children. A mistake of this kind survives a quick
test with one typical value. When conditions overlap, the narrowest one must
be tested first.

**Every path must return.** Suppose the last clause is forgotten:

```python
def ticket_price_incomplete(age):
    if age < 6:
        return 0
    elif age < 18:
        return 150
    elif age < 65:
        return 300
```

```python
>>> print(ticket_price_incomplete(70))
None
```

For an age of 70 no clause is chosen. The body ends without a `return`, and
the call returns `None` (Week 1). The cases of this function are not
exhaustive. A final `else` clause guarantees that they are.

**Separate `if` statements are separate decisions.** A chain of `elif`
clauses is *one* statement, and at most one of its suites runs. Two `if`
statements, one after the other, are two statements: both conditions are
evaluated, and both suites may run. Use `elif` for cases that exclude each
other, and separate `if` statements for independent questions. Self-check
item 4 shows the difference.

#### Try it now [Core live] — write a case analysis (8 minutes)

Water is ice at 0 degrees Celsius and below, steam at 100 degrees and above,
and liquid in between. Define `water_state(celsius)`, which returns one of
the strings `"ice"`, `"liquid"`, and `"steam"`.

Write the docstring with five well-chosen examples *before* you write the
body.

<details>
<summary>Reveal solution</summary>

```python
def water_state(celsius):
    """Return the state of water at a temperature in degrees Celsius.

    >>> water_state(-5)
    'ice'
    >>> water_state(0)
    'ice'
    >>> water_state(20)
    'liquid'
    >>> water_state(100)
    'steam'
    >>> water_state(250)
    'steam'
    """
    if celsius <= 0:
        return "ice"
    elif celsius < 100:
        return "liquid"
    else:
        return "steam"
```

There is one example inside each case and one at each of the two
temperatures where the state changes. There the wording of the task decides
the answer, and `<` in place of `<=` is the easiest mistake to make: 0
belongs to "ice", and 100 does not belong to "liquid".

</details>

### 9. Saying it once

A condition already has a value. Two habits follow from taking that
seriously.

**Return the condition itself.** Beginners often write a predicate like
this:

```python
def is_child(age):
    if age < 18:
        return True
    else:
        return False
```

It works, but it says the same thing twice. When `age < 18` is true the
function returns `True`, and when it is false the function returns `False`.
So the function returns the value of `age < 18`, and its body should be the
one line `return age < 18`. In the same way, write `if is_child(age):` and
never `if is_child(age) == True:`. The call is already a condition.

**Clauses or one expression?** A case analysis whose results are booleans
can usually be written both ways. Here is the leap-year rule of section 4 as
a conditional statement:

```python
def is_leap_year(year):
    if year % 400 == 0:
        return True
    elif year % 100 == 0:
        return False
    else:
        return year % 4 == 0
```

```python
>>> is_leap_year(1900)
False
>>> is_leap_year(2000)
True
```

Notice the order. A year divisible by 400 is also divisible by 100 and by 4.
It is the narrowest case, so it comes first. The statement follows the rule
of the calendar clause by clause; the expression in section 4 states the
whole condition at once. Both are correct. You should be able to read either
form and to turn one into the other.

#### Try it now [Core live] — say it once (7 minutes)

Each function below works, but says too much. Rewrite each body as a single
`return` statement. `day` is a number from 1 (Monday) to 7 (Sunday).

```python
def is_valid_month(m):
    if m >= 1:
        if m <= 12:
            return True
        else:
            return False
    else:
        return False

def is_weekend(day):
    if day == 6 or day == 7:
        return True
    return False
```

<details>
<summary>Reveal solution</summary>

```python
def is_valid_month(m):
    return 1 <= m <= 12

def is_weekend(day):
    return day == 6 or day == 7
```

```python
>>> is_valid_month(12)
True
>>> is_valid_month(13)
False
>>> is_weekend(5)
False
>>> is_weekend(7)
True
```

The first function contains a conditional statement inside a suite. Such
*nesting* is sometimes needed, but two nested conditions can often be
combined with `and`. One warning about `is_weekend`: the condition cannot be
shortened to `day == 6 or 7`. That expression means `(day == 6) or 7`, and
`7` is a true value, so it would be true for every day.

</details>

---

## Hour 3 — Special forms, and testing every case

### 10. Why `if` is not a function

Week 1 ended with a promise: the rule "operands are evaluated before a
function is applied" would matter this week. Here is why.

Python has many built-in functions. Could `if` be one of them? Let us try to
define it:

```python
def if_function(condition, true_result, false_result):
    """Return true_result if condition is true, and false_result otherwise."""
    if condition:
        return true_result
    else:
        return false_result
```

```python
>>> if_function(3 > 2, 10, 20)
10
>>> if_function(3 < 2, 10, 20)
20
```

It seems to work. Now use it where the condition is a guard. Both functions
below are meant to return `1 / x`, or `0` when `x` is zero:

```python
def reciprocal(x):
    if x != 0:
        return 1 / x
    else:
        return 0

def reciprocal_with_function(x):
    return if_function(x != 0, 1 / x, 0)
```

```python
>>> reciprocal(0)
0
>>> reciprocal_with_function(4)
0.25
>>> reciprocal_with_function(0)
Traceback (most recent call last):
  ...
ZeroDivisionError: division by zero
```

Apply the evaluation rule for call expressions ([Week 1, section 4](../../week01/lectures/week01_lecture.md#4-call-expressions))
to `if_function(x != 0, 1 / x, 0)` with `x` bound to `0`:

1. Evaluate the operator and the operands. The first operand, `x != 0`, has
   the value `False`. The second operand is `1 / x`, and evaluating it is an
   error.
2. Apply the function to the arguments. This step is never reached.

<!-- figure: eval
expand: yes
function: if_function
function: reciprocal_with_function
expr: reciprocal_with_function(4)
error: reciprocal_with_function(0)
-->

The body of `if_function` contains a perfectly good `if` statement, but it
gets control too late. By the time the body runs, *both* results have already
been computed. The function can only choose which one to hand back. The trick
from section 5 shows the difference directly:

```python
>>> if_function(True, loud(1), loud(2))
evaluating 1
evaluating 2
1
>>> loud(1) if True else loud(2)
evaluating 1
1
```

<!-- figure: eval
function: loud
function: if_function
expr: if_function(True, loud(1), loud(2))
expr: loud(1) if True else loud(2)
expr: loud(1) if False else loud(2)
-->

A construct that has an evaluation rule of its own, which decides whether
and when its parts are evaluated, is called a **special form**. The name
comes from Lisp. A call expression is not a special form: its rule is always
the same.

| Construct | What is evaluated |
|-----------|-------------------|
| call expression `f(a, b)` | the operator and every operand, always |
| `a and b` | `a`; then `b` only if `a` is true |
| `a or b` | `a`; then `b` only if `a` is false |
| `x if c else y` | `c`; then exactly one of `x` and `y` |
| `if c:` ... `else:` ... | `c`; then exactly one of the two suites |

`and` and `or` cannot be functions for the same reason. A function
`and_function(left, right)` would be handed the value of `1 / x > 2` before
it could look at the value of `x != 0`. Only `not` could be an ordinary
function: it has one operand and always needs its value.

The rule "evaluate the operands, then apply the function" has a name from
Week 1: **applicative order**. Python uses it for every call. So a function
cannot prevent the evaluation of its own arguments. Whenever part of a
computation must *not* happen in some case, because it would fail, or take
very long, or never finish, the decision has to be made by a special form.

> **Lisp connection.** `if_function` is a famous exercise. In SICP
> Exercise 1.6, Alyssa P. Hacker asks why `if` has to be a special form, and
> her friend Eva Lu Ator defines an ordinary procedure `new-if` in terms of
> `cond`:
>
> ```scheme
> (define (new-if predicate then-clause else-clause)
>   (cond (predicate then-clause)
>         (else else-clause)))
>
> (new-if (= 2 3) 0 5)             ; 5
> (new-if (= 1 1) 0 5)             ; 0
> ```
>
> It seems to work, like our first two tests of `if_function`. Alyssa then
> uses `new-if` in a program that computes a square root by improving a
> guess again and again:
>
> ```scheme
> (define (sqrt-iter guess x)
>   (new-if (good-enough? guess x)
>           guess
>           (sqrt-iter (improve guess x) x)))
> ```
>
> The exercise asks what happens. The program never finishes. `new-if` is a
> procedure, so all three of its operands are evaluated before it is
> applied. The third operand calls `sqrt-iter` again, which again evaluates
> all three operands, and so on without end. With the special form `if`, the
> third operand is evaluated only while the guess is not yet good enough.
> You will meet this square-root computation next week, written as a loop.

> **Lisp connection.** Applicative order is a choice. A language could also
> hand the operand *expressions* to a function unevaluated, and evaluate one
> only when its value is needed. SICP calls that **normal order**. In
> Exercise 1.5, Ben Bitdiddle tests which order his interpreter uses:
>
> ```scheme
> (define (p) (p))
>
> (define (test x y)
>   (if (= x 0)
>       0
>       y))
>
> (test 0 (p))
> ```
>
> The procedure `p` calls itself and so never returns a value. With
> applicative order, the evaluation of `(test 0 (p))` begins with the operand
> `(p)` and never ends. With normal order, `(p)` is never evaluated, and the
> value is 0. Scheme uses applicative order, as Python does. Our `1 / x`
> played the part of `(p)`. In Week 13 you will delay an evaluation on
> purpose, to build sequences that have no end.

#### Try it now [Core live] — function or special form? (6 minutes)

With `loud` and `if_function` defined as above, predict everything that the
interpreter displays after each line.

```python
if_function(loud(1) > 0, loud(2), loud(3))
loud(2) if loud(1) > 0 else loud(3)
loud(1) > 0 and loud(2) > 5 and loud(3) > 0
```

<details>
<summary>Reveal solution</summary>

```python
>>> if_function(loud(1) > 0, loud(2), loud(3))
evaluating 1
evaluating 2
evaluating 3
2
>>> loud(2) if loud(1) > 0 else loud(3)
evaluating 1
evaluating 2
2
>>> loud(1) > 0 and loud(2) > 5 and loud(3) > 0
evaluating 1
evaluating 2
False
```

Line 1 is a call expression. All three operands are evaluated, from left to
right, and then `if_function` returns its second argument. Line 2 is a
conditional expression. Its condition is evaluated first, although it is
written in the middle, and then only the consequent. In line 3, `loud(2) > 5`
is false, so the chain of `and` stops there and `loud(3)` is never
evaluated.

</details>

### 11. Testing a function that has cases

A function with one formula can be checked with a few values. A function
with cases needs more thought, because a test tells you something only about
the clause that it reaches.

**Reach every case.** `ticket_price_wrong` in section 8 gave the right price
for an age of 40. If that were the only test, three of its four clauses would
never have been tried. Each case needs at least one test.

**Test both sides of every boundary.** A **boundary** is a place where the
result changes: between 5 and 6, between 17 and 18, between 64 and 65. The
classic mistake, `<` where `<=` was meant, changes the result for exactly one
input, and that input is next to a boundary.

```text
age       0 ......... 5 | 6 ........ 17 | 18 ....... 64 | 65 ........
price           0       |      150      |      300      |     150
tests     ^           ^   ^           ^   ^           ^   ^         ^
          0           5   6          17   18         64   65        90
```

**The `assert` statement.** A doctest is one way to write a test down. The
**`assert` statement** is another:

```python
>>> assert ticket_price(5) == 0
>>> assert ticket_price(6) == 150, "visitors from 6 to 17 pay 150"
>>> assert ticket_price(6) == 0
Traceback (most recent call last):
  ...
AssertionError
```

An `assert` statement evaluates its expression. If the value is true, nothing
happens. If it is false, the program stops with an `AssertionError`. A
message can be added after a comma, to say what was expected. Many assertions
fit into one test function:

```python
def test_ticket_price():
    assert ticket_price(0) == 0
    assert ticket_price(5) == 0
    assert ticket_price(6) == 150
    assert ticket_price(17) == 150
    assert ticket_price(18) == 300
    assert ticket_price(64) == 300
    assert ticket_price(65) == 150
    assert ticket_price(90) == 150
```

```python
>>> test_ticket_price()
```

No output means that all eight assertions hold. Doctests are part of the
documentation, so keep them few and typical. A test function can hold many
more cases without making the docstring hard to read.

**A checklist for choosing tests.**

1. One typical value inside each case.
2. Both sides of every boundary.
3. The special values that the task allows: zero, negative numbers, equal
   arguments, the smallest and the largest allowed value.
4. For a predicate: at least one `True` and one `False`, and for a compound
   condition one test that depends on each of its parts.

Item 4 explains the four years in the docstring of `is_leap_year`. Each one
is the only example that catches a particular wrong program:

| A wrong version of the condition | Caught only by |
|----------------------------------|----------------|
| `year % 400 == 0` | 2028 |
| `year % 100 != 0 or year % 400 == 0` | 2027 |
| `year % 4 == 0` | 1900 |
| `year % 4 == 0 and year % 100 != 0` | 2000 |

A good test is one that some plausible wrong program fails.

**Finding the input that exposes a bug.** Testing is not only for code that
you wrote. When you read code written by a classmate, a library author, or an
AI system, the question is the same: *for which input is this wrong?* That is
the second ability from Week 1, judging whether the result is right. The
checklist tells you where to look. The practice problems of the kinds *debug*
and *find-and-fix* train exactly this, and so does the next exercise.

#### Try it now [Core live] — break it (9 minutes)

Each function has a bug. For each one, give a call that returns a wrong
value, and say what the right value is. Then repair the function.

1. `shipping_cost(weight)` should return 60 for a parcel of at most 1
   kilogram, 100 for a parcel of more than 1 and at most 5 kilograms, and
   200 for a heavier parcel.
2. `largest(a, b, c)` should return the largest of three numbers.

```python
def shipping_cost(weight):
    if weight > 1:
        return 100
    elif weight > 5:
        return 200
    else:
        return 60

def largest(a, b, c):
    if a > b and a > c:
        return a
    elif b > a and b > c:
        return b
    else:
        return c
```

<details>
<summary>Reveal solution</summary>

`shipping_cost(8)` returns `100` and should return `200`. This is an error
of order: `weight > 1` is true for every parcel that `weight > 5` is meant to
catch. The repair is to test the narrower condition, `weight > 5`, first.

`largest(5, 5, 1)` returns `1` and should return `5`. This is a missing case:
when the two largest arguments are equal, neither `a > b` nor `b > a` is
true, and the function falls through to `c`.

```python
def largest(a, b, c):
    if a >= b and a >= c:
        return a
    elif b >= c:
        return b
    else:
        return c
```

```python
>>> largest(5, 5, 1)
5
>>> largest(1, 5, 5)
5
```

Equal arguments are worth a test in every function that compares its
arguments with each other.

</details>

### 12. Mistakes without messages

Last week every mistake produced an error message. This week some of the
most common ones do not.

| Mistake | What happens |
|---------|--------------|
| `if x = 0:` | `SyntaxError`: `=` binds a name; the comparison is `==` |
| a header without its colon | `SyntaxError` |
| a suite that is not indented | `IndentationError` |
| a case without a `return` | no message; the call returns `None`, and a later computation may fail with a `TypeError` |
| clauses in the wrong order | no message; a wrong value for some inputs |
| `<` where `<=` was meant | no message; a wrong value for one input |
| `day == 6 or 7` | no message; the condition is always true |

Python finds the first three before the program runs. The last four are
different. The program runs and returns a wrong value, and nothing tells you
so. Only a test can find such a mistake. That is why this week's functions
come with more examples than last week's, and why you should write the
examples before the body.

---

## Summary

- A **comparison** (`<`, `<=`, `>`, `>=`, `==`, `!=`) is an expression whose
  value is one of the **boolean values** `True` and `False`. `=` binds a
  name; `==` compares.
- A **predicate** is a function that returns a boolean. Its body returns the
  boolean expression itself.
- `and`, `or`, and `not` combine conditions. Comparisons are applied first,
  then `not`, then `and`, then `or`. Use parentheses when you mix them.
- `and` and `or` evaluate their left operand first and stop as soon as the
  result is known: **short-circuit evaluation**. A **guard** on the left
  protects the expression on the right.
- A **conditional statement** considers its clauses in order and executes
  the suite of the first clause whose condition is true. At most one suite is
  executed.
- A **case analysis** must be exhaustive, and its clauses must be in a
  correct order: the narrowest condition first. An `else` clause covers every
  remaining case. A path without `return` returns `None`.
- A **conditional expression**, `a if c else b`, chooses between two values.
- `if`, `and`, `or`, and the conditional expression are **special forms**
  with evaluation rules of their own. No function can replace them, because
  Python evaluates every operand of a call before it applies the function
  (**applicative order**).
- Test every case and **both sides of every boundary**, with doctests or
  `assert` statements. The typical mistakes of this week produce no error
  message; only a test finds them.

---

## Self-check: what would Python display?

Predict the display of each numbered item, then open the answers. Each item
starts in a fresh interpreter.

**1.**

```python
x = 7
not x > 3
x % 2 == 1 and x > 10 or x == 7
```

**2.**

```python
def check(x):
    print("checking", x)
    return x > 0

check(-1) and check(2)
check(3) or check(-4)
```

**3.**

```python
def size(n):
    if n > 10:
        return "big"
    elif n > 100:
        return "huge"
    else:
        return "small"

size(500)
print(size(10))
```

**4.**

```python
def report(n):
    if n % 2 == 0:
        print("even")
    if n % 3 == 0:
        print("multiple of three")
    else:
        print("not a multiple of three")

report(6)
report(4)
```

**5.**

```python
def loud(x):
    print("evaluating", x)
    return x

def choose(condition, a, b):
    if condition:
        return a
    else:
        return b

choose(False, loud(1), loud(2))
loud(1) if False else loud(2)
```

**6.**

```python skip
x = 0
x == 0 or 10 / x > 1
10 / x > 1 or x == 0
```

<details>
<summary>Reveal answers</summary>

```python
>>> x = 7
>>> not x > 3
False
>>> x % 2 == 1 and x > 10 or x == 7
True
```

Item 1: `not x > 3` means `not (x > 3)`. In the last line `and` is applied
before `or`, so the expression is `(x % 2 == 1 and x > 10) or x == 7`. The
left part is false, because `x > 10` is false. The right part is true.

```python
>>> check(-1) and check(2)
checking -1
False
>>> check(3) or check(-4)
checking 3
True
```

Item 2: in both lines the left operand decides the result, so the right
operand is never evaluated and prints nothing.

```python
>>> size(500)
'big'
>>> print(size(10))
small
```

Item 3: the clauses are considered in order, and `500 > 10` is true, so the
clause for `"huge"` can never be chosen. `10 > 10` is false. The interpreter
displays a string value in quotation marks; `print` displays the text alone.

```python
>>> report(6)
even
multiple of three
>>> report(4)
even
not a multiple of three
```

Item 4: the body contains two conditional statements, and both are executed.
The `else` clause belongs to the second one only.

```python
>>> choose(False, loud(1), loud(2))
evaluating 1
evaluating 2
2
>>> loud(1) if False else loud(2)
evaluating 2
2
```

Item 5: `choose` is a function, so both `loud(1)` and `loud(2)` are evaluated
before it is applied. The conditional expression evaluates only its
alternative.

```python
>>> x = 0
>>> x == 0 or 10 / x > 1
True
>>> 10 / x > 1 or x == 0
Traceback (most recent call last):
  ...
ZeroDivisionError: division by zero
```

Item 6: in the first expression the left operand decides the result, and the
division is skipped. In the second the division comes first.

</details>

---

## Looking ahead

A conditional statement makes one choice and moves on. Next week's programs
repeat: a `while` statement executes its suite again and again, for as long
as a condition is true. The conditions that you learned to write this week
are what start and stop such a loop.

Exam 1 takes place next week. It covers Weeks 1 and 2: expressions, names,
functions, and everything in these notes.

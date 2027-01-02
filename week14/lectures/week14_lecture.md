# Week 14 Lecture Notes — Interpretation of Programs I

> Part V · Programs as Data · Reading: *Composing Programs*, second
> edition, 3.3 and 3.4; the introduction of *SICP* 4.1

---

## Student route

- **Core:** stop a function with `raise`; handle an exception with `try`
  and `except`, and say which statements run when one is raised; define a
  class of exceptions; split a text into tokens; read an expression from
  its tokens with a recursive function; evaluate an expression with
  `calc_eval` and `calc_apply`; write a read-eval-print loop that reports
  an error and goes on.
- **Practice:** work through the [Week 14 practice problems](../practice/README.md).
  Their four levels are those of an examination: problems 1–5 are
  Fundamental, like its Problem 1; problems 6–10 are Standard, like
  Problem 2; problems 11–14 are Intermediate, like Problem 3; and
  problems 15–16 are Challenging, like Problem 4. The minimum is
  problems 1–10. But Problems 3 and 4 of an examination carry 6 of its 10
  points, so go on to problems 11–16 when you can. Problems 17 and 18 do not
  ask for a function from a specification. In problem 17 you write the tests
  that tell a right function from wrong ones (Standard). In problem 18 you
  read several functions that were written from one specification, and you
  find the wrong ones (Standard). The [examples](../examples/) are complete
  programs that you can run and change.
- **Review:** solve two earlier problems again, without looking at your old
  solutions:
  [Trees of Arithmetic](../../week08/practice/README.md#p08-trees-of-arithmetic)
  (Week 8, problem 8: the value of an expression stored as a tree) and
  [Measuring an Expression](../../week09/practice/README.md#p02-measuring-an-expression)
  (Week 9, problem 2: a recursive function on an expression). On the
  website, **Start over** gives the empty starter back.
- **Supporting ideas:** the tree of Python's classes of exceptions, what
  `float` accepts as a number, a loop that reads from the keyboard, and
  a table of operators are good to have seen. The idea behind them
  matters more: a program is data, and a program that reads this data
  and does what it says is an interpreter.
- **Lisp connection:** boxes marked *Lisp connection* show the Scheme of
  SICP section 4.1, where the evaluator of a Lisp is written in Lisp. The
  boxes are not examined.

**Examinations.** Exam 9 takes place this week. It covers Weeks 12 and 13:
iterators and generators, and lazy evaluation. The material of this
lecture is examined in Exam 10, in Week 16, together with Week 15.

**The hackathon** is on the weekend of this week. Its subject is a
language of your own, and the calculator of this lecture is a place to
start from: section 12 says how.

---

## Learning objectives

By the end of this lecture, you should be able to:

1. Stop a function with `raise`, choose a suitable class for the
   exception, and read a traceback.
2. Handle an exception with `try` and `except`, and predict which
   statements of a program run when an exception is raised.
3. Say which exceptions an `except` clause handles, and define a class of
   exceptions for a program of your own.
4. Tell the syntax of a language from its meaning, split a text into
   tokens, and turn a token into a number or a symbol.
5. Write and trace a recursive reader that builds an expression from
   tokens, and name the errors that it finds.
6. Evaluate an expression with `calc_eval` and `calc_apply`, and give the
   calculator a new operator.
7. Write a read-eval-print loop, and decide which exceptions it handles.

---

## Three-hour plan

| Hour | Main question | In-class production |
|------|---------------|---------------------|
| 1 | What can a function do when it has no result to return? | Raise and handle exceptions, and follow an exception through the frames of a program |
| 2 | How does a text become an expression? | Split texts into tokens, read expressions by hand, and find the texts that the reader refuses |
| 3 | How does a program compute the value of an expression? | Evaluate with `calc_eval` and `calc_apply`, add an operator, and run a read-eval-print loop |

As before, each hour has short **Try it now** exercises. Predict on paper
first, then run the code. Open **Reveal solution** only after an attempt.

---

## Hour 1 — Exceptions

### 1. A program that runs programs

Since Week 1 one program has stood between us and the computer: the
Python interpreter. It reads what we type, computes a value, displays it,
and waits for the next line. This week we write such a program ourselves.
Its language is small, a calculator in the notation of Lisp, and a
session with it will look like this:

```text
calc> (+ 1 (* 2 3))
7
calc> (* (+ 1 2) (- 10 4) 2)
36
calc> (/ 1 0)
Error: division by zero
calc> (+ 1 (* 2 3
Error: unexpected end of input
calc> (* 2 5)
10
```

Each line passes three stations. The first **reads**: it turns the text
that was typed into an expression, the nested data of Week 9. The second
**evaluates**: it computes the value of the expression. The third
**prints** the value. Then the program does it again, which gives it its
name, a **read-eval-print loop**.

```text
 text                    expression                  value         text
"(+ 1 (* 2 3))"  --->  ("+", 1, ("*", 2, 3))  --->     7    --->   "7"
                 read                         eval          print
```

The middle arrow is the function `evaluate` of Week 9 with a new name,
and Hour 3 writes it in ten lines. The first arrow is new, and it is the
subject of Hour 2.

Look at the third and the fourth line of the session before we start.
The third asks for a division by zero. The fourth is no expression at
all: two parentheses are missing. Both lines get an answer, a message,
and the loop goes on with the next line. That is harder than it looks.
The function that sees the missing parenthesis works deep inside the
reader, several calls away from the loop. It has no expression to
return, and the functions that called it cannot do their work without
one. Somehow the whole reading must be given up, the loop must learn
why, and nothing else may be lost.

Until now a function had one way out for such a case: it stopped the
whole program with an error. Python has a second way, which stops as
much of the program as necessary and no more. It is the first new syntax
since Week 12 and the last of this course.

### 2. `raise`

We have seen many errors since Week 1. Here are three of them.

```python
>>> int("12a")
Traceback (most recent call last):
  ...
ValueError: invalid literal for int() with base 10: '12a'
>>> [10, 20, 30][5]
Traceback (most recent call last):
  ...
IndexError: list index out of range
>>> next(iter([]))
Traceback (most recent call last):
  ...
StopIteration
```

Each time, Python did the same thing. It made an object that describes
what went wrong, an **exception**, and it stopped the computation with
it. The last line of the display shows the class of the object and its
message. We say that Python **raises** the exception.

A program of ours can raise an exception as well, with the statement
`raise`. The mean of a list of numbers is their sum divided by their
count, and an empty list has no mean:

```python
def mean(numbers):
    """Return the mean of a list of numbers."""
    if len(numbers) == 0:
        raise ValueError("an empty list has no mean")
    return sum(numbers) / len(numbers)
```

```python
>>> mean([1, 2, 6])
3.0
>>> mean([])
Traceback (most recent call last):
  ...
ValueError: an empty list has no mean
```

> **`raise` *expression***. The value of the expression must be an
> exception. The statement ends the function at once, as `return` does.
> But the function returns nothing: the call that was being evaluated has
> no value, and so the statement of the caller that contains the call
> stops too, and then the caller of that function, and so on.

`ValueError` is a class (Week 11), and `ValueError("an empty list has no
mean")` makes an object of it, as `Account(100)` made an account. An
exception is a value like any other. It can be bound to a name, and it
can be asked for its message:

```python
>>> problem = ValueError("an empty list has no mean")
>>> str(problem)
'an empty list has no mean'
>>> isinstance(problem, ValueError)
True
>>> type(problem)
<class 'ValueError'>
```

`type(value)` returns the class of a value. Making an exception does
nothing more than making a list does. It is the statement `raise` that
stops the computation.

**Which class?** Python has some dozens of classes of exceptions. Choose
the one whose name says what went wrong. These are the ones that this
course has met.

| Class | What went wrong | An expression that raises it |
|---|---|---|
| `TypeError` | a value of the wrong type | `len(5)`, `1 + "a"` |
| `ValueError` | the type is right, the value is not | `int("12a")` |
| `ZeroDivisionError` | a division by zero | `1 / 0`, `7 % 0` |
| `IndexError` | no item at this position | `[10, 20][5]` |
| `KeyError` | no such key in a dictionary | `{"a": 1}["b"]` |
| `NameError` | a name that is not bound | `undefined_name` |
| `AttributeError` | no such attribute | `"abc".size` |
| `RecursionError` | too many calls inside each other | a recursion without a base case |
| `AssertionError` | an `assert` statement with a false condition | `assert 1 > 2` |
| `StopIteration` | no item is left in an iterator | `next(iter([]))` |

**`raise` or `assert`?** Both stop the program. An `assert` statement
states what the programmer believes to be true at one place of the
program: if the condition is false, the *program* is wrong, and its
author must repair it. A `raise` statement is for a case that a correct
program can meet: an empty list, a text that is no number, a file that
is not there. In Week 9 the function `deriv` ended with a call of a
small function `error`, which stopped the program with an `assert`. The
note promised a proper way. Here it is:

```python
def checked_root(x):
    """Return the square root of the number x, which must not be negative."""
    if not isinstance(x, (int, float)):
        raise TypeError(f"a number is needed, not {x!r}")
    if x < 0:
        raise ValueError(f"{x} has no real square root")
    return x ** 0.5
```

```python
>>> checked_root(6.25)
2.5
>>> checked_root("6.25")
Traceback (most recent call last):
  ...
TypeError: a number is needed, not '6.25'
>>> checked_root(-4)
Traceback (most recent call last):
  ...
ValueError: -4 has no real square root
```

In an f-string, `{x!r}` puts in the value as the interpreter displays
it, with the quotation marks of a string, where `{x}` puts in what
`print` shows. A message that shows the value that was refused saves its
reader a search.

**Reading a traceback.** When nobody handles an exception, Python ends
the program and prints a **traceback**. In the sessions of these notes
its middle is replaced by three dots. Here is a whole one. It comes
from a file `report.py`, in which a function `report` calls `mean`, and
whose last line is `report("b", [])`:

```text
Traceback (most recent call last):
  File "report.py", line 12, in <module>
    report("b", [])
  File "report.py", line 8, in report
    m = mean(numbers)
  File "report.py", line 4, in mean
    raise ValueError("an empty list has no mean")
ValueError: an empty list has no mean
```

Read it from the bottom. The last line names the class of the exception
and gives its message. Above it stand the calls that were open when it
was raised, the most recent call last: the line of `mean` that raised
it, the line of `report` that called `mean`, and the line of the program
that called `report`. These are the frames of an environment diagram,
printed one below the other. The mistake is not always in the line that
raised the exception. Here that line did its duty, and the line to look
at is the one that passed an empty list.

### 3. `try` and `except`

A program can also *handle* an exception: catch it on its way and go on.

```python
>>> try:
...     print(mean([]))
...     print("done")
... except ValueError:
...     print("there is no mean")
there is no mean
>>> print("the program goes on")
the program goes on
```

> **The `try` statement.**
>
> ```text
> try:
>     <try suite>
> except <class>:
>     <except suite>
> ```
>
> 1. Python runs the try suite.
> 2. If no exception is raised, the except suite is skipped, and the
>    program goes on after the `try` statement.
> 3. If an exception of the named class is raised while the try suite
>    runs, the rest of the try suite is skipped. The except suite runs,
>    and then the program goes on after the `try` statement. The
>    exception has been **handled**: it is gone.
> 4. If an exception of another class is raised, the `try` statement
>    does not handle it. The exception travels on, as if the statement
>    were not there.

In the session `mean([])` raised a `ValueError`. Its value was never
printed, and the line `print("done")` did not run at all: rule 3.

The words "while the try suite runs" carry the weight. The `raise`
statement need not stand between `try` and `except`. It may be in a
function that the try suite calls, or in a function that this function
calls, at any depth. The three functions below show it. `mean` is as
above.

```python
def report(name, numbers):
    """Print the mean of the numbers, with the name in front."""
    m = mean(numbers)
    print(name, "has the mean", m)

def report_all(table):
    """Print the mean of each row of the table, a list of pairs (name, numbers)."""
    for name, numbers in table:
        try:
            report(name, numbers)
        except ValueError:
            print(name, "has no numbers")
```

```python
>>> report_all([("a", [1, 2, 6]), ("b", []), ("c", [4])])
a has the mean 3.0
b has no numbers
c has the mean 4.0
```

Follow the row `"b"`. `report_all` calls `report`, and `report` calls
`mean`, which raises the exception. The call of `mean` ends without a
value. So the assignment to `m` in `report` cannot be finished, and
`report` ends too, before its `print`. Now the exception arrives in
`report_all`, inside a try suite, and the class fits. The except suite
prints its line, the `try` statement is over, and the `for` statement
takes the next row.

<!-- figure: trace
function: mean
function: report
function: report_all
run: report_all([("a", [1, 2, 6]), ("b", []), ("c", [4])])
run: report_all([("b", [])])
-->

The frames of `mean` and `report` leave the picture one after the other,
and neither returns a value. The exception passes through `report`
without one word about it in the code of `report`. This is the point of
the whole mechanism, and it is worth saying slowly.

- `mean` *knows* that something is wrong. It does not know what should
  happen then: print a message, use 0, ask for other numbers? That
  depends on the program that uses it.
- `report_all` knows *what to do*: leave this row and go on. But it
  cannot see the problem, which is two calls away.
- The exception connects the two places. No function between them has to
  check anything or to pass anything on.

Without exceptions `mean` would have to return a special value, such as
`None`, and every caller on the way would have to test for it and hand
it on: `report`, and in a larger program ten functions more. A test that
is forgotten somewhere is an error that shows itself much later, far
from its cause. The function `lookup` of Week 9 returned `None` for a
missing name, and the note had to warn that "the arithmetic that follows
stops with an error".

**The exception itself.** The handler can give the exception a name,
with `as`:

```python
>>> try:
...     checked_root(-4)
... except ValueError as e:
...     print("The message:", e)
...     print("The class:", type(e).__name__)
The message: -4 has no real square root
The class: ValueError
```

Inside the except suite `e` is the exception that was raised. `print`
shows its message, and so does `str(e)`. A class has an attribute
`__name__`, its name as a string. After the except suite the name `e` is
unbound again: use it inside.

**More than one class.** A `try` statement may have several `except`
clauses. Python takes the first one whose class fits, and at most one.
One clause can also name several classes, in parentheses:

```python
def describe(function, x):
    """Call function on x, and return a string that says what happened."""
    try:
        return f"the value {function(x)}"
    except ZeroDivisionError:
        return "a division by zero"
    except (TypeError, ValueError) as e:
        return f"refused: {e}"
```

```python
>>> describe(checked_root, 16)
'the value 4.0'
>>> describe(checked_root, -1)
'refused: -1 has no real square root'
>>> describe(checked_root, "nine")
"refused: a number is needed, not 'nine'"
>>> describe(lambda x: 1 // x, 0)
'a division by zero'
>>> describe(lambda x: [1, 2][x], 5)
Traceback (most recent call last):
  ...
IndexError: list index out of range
```

The last call raises an `IndexError`. No clause names that class, so the
`try` statement does not handle it (rule 4), `describe` ends, and the
exception travels on to the interpreter, which prints the traceback. A
`try` statement handles what it names, and nothing else.

#### Try it now [Core live] — which lines run? (5 minutes)

Predict everything that this program displays.

```text
def check(x):
    print("check", x)
    if x < 0:
        raise ValueError("negative")
    print("fine", x)
    return x

def total(numbers):
    result = 0
    for x in numbers:
        result = result + check(x)
    print("added", len(numbers))
    return result

def run(numbers):
    try:
        print("total", total(numbers))
    except ValueError as e:
        print("stopped:", e)
    print("end of run")

run([1, 2])
run([1, -2, 3])
```

<details>
<summary>Reveal solution</summary>

```python
def check(x):
    print("check", x)
    if x < 0:
        raise ValueError("negative")
    print("fine", x)
    return x

def total(numbers):
    result = 0
    for x in numbers:
        result = result + check(x)
    print("added", len(numbers))
    return result

def run(numbers):
    try:
        print("total", total(numbers))
    except ValueError as e:
        print("stopped:", e)
    print("end of run")
```

```python
>>> run([1, 2])
check 1
fine 1
check 2
fine 2
added 2
total 3
end of run
>>> run([1, -2, 3])
check 1
fine 1
check -2
stopped: negative
end of run
```

In the second call `check(-2)` raises the exception after its first
`print`. Its second `print` does not run. Neither does the rest of
`total`: the loop never reaches 3, and "added" is not printed. In `run`
the `print` of the try suite is skipped as well, because its argument
never got a value. The except suite runs, and after the `try` statement
`run` goes on as usual, so "end of run" appears both times.

</details>

### 4. Try first, ask later

The reader of Hour 2 must decide whether a piece of text, such as
`"42"`, `"-3.5"`, or `"abc"`, shows a number. `int` and `float` know the
answer already. They turn a string into a number, and they raise a
`ValueError` when the string shows none:

```python
>>> int("42"), float("-3.5"), float("42")
(42, -3.5, 42.0)
>>> float("abc")
Traceback (most recent call last):
  ...
ValueError: could not convert string to float: 'abc'
```

We could write a predicate that looks at the characters first: digits, at
most one point, perhaps a sign in front. That would be the knowledge of
`float`, written a second time, and the two would soon disagree. It is
simpler to let `float` try, and to handle the exception:

```python
def atom(token):
    """Return the number that token shows, or token itself if it shows none."""
    try:
        return int(token)
    except ValueError:
        try:
            return float(token)
        except ValueError:
            return token
```

```python
>>> atom("42"), atom("-3.5"), atom("abc"), atom("+")
(42, -3.5, 'abc', '+')
>>> [atom(word) for word in "3 apples and 2.5 pears".split()]
[3, 'apples', 'and', 2.5, 'pears']
```

`atom` tries `int` first, so that `"42"` becomes the integer 42 and not
42.0. If `int` refuses, it tries `float`, and if `float` refuses too, the
token is no number and stays a string. A `try` statement inside an
except suite is an ordinary statement there.

There are two styles here. *Look before you leap*: test first whether
the operation will work, then do it. *Ask forgiveness, not permission*:
do it, and handle the exception. Python programs prefer the second where
the test would repeat the work, as it would for `float`. For a simple
question the first style is clearer: write `if n == 0:` and do not wait
for the `ZeroDivisionError`.

> **Supporting.** `float` accepts more than one might expect:
>
> ```python
> >>> float("1e3"), float(" 7 "), float("inf")
> (1000.0, 7.0, inf)
> ```
>
> `1e3` is 1 × 10³, and `inf` is a `float` that is larger than every
> other number. So `atom("inf")` is a number, and `atom("info")` is a
> symbol. We did not decide this. We let `float` decide what a number of
> our language looks like, and its habits came with it. A language whose
> description says exactly which texts are numbers needs a predicate
> after all.

**Exceptions that are no mistakes.** In Week 12 the end of an iterator
was a `StopIteration`, and the note showed what a `for` statement does in
a block that could not run yet. Now it can:

```python
def show_all(iterable):
    """Print the items of iterable, as a for statement would."""
    it = iter(iterable)
    while True:
        try:
            x = next(it)
        except StopIteration:
            break
        print(x)
```

```python
>>> show_all("abc")
a
b
c
```

Here an exception is no error at all. It is the way in which the
iterator says "no more items", and the loop expects it. An exception is
a second way to leave a function, for results that are not values, and
an error is only the most common use.

#### Try it now [Core live] — the sum of what can be added (6 minutes)

Write `total_of(words)`. It takes a list of strings and returns the sum
of the numbers that they show. A string that shows no number adds
nothing. Use `float` and a `try` statement, and no `isinstance`.

```text
>>> total_of(["3", "apples", "2.5", "-1"])
4.5
>>> total_of(["a", "b"])
0
```

Then predict what your function returns for `["1e2", "1,5", "--2", ""]`.

<details>
<summary>Reveal solution</summary>

```python
def total_of(words):
    """Return the sum of the numbers that the strings of the list words show."""
    result = 0
    for word in words:
        try:
            result = result + float(word)
        except ValueError:
            continue
    return result
```

```python
>>> total_of(["3", "apples", "2.5", "-1"])
4.5
>>> total_of(["a", "b"])
0
>>> total_of(["1e2", "1,5", "--2", ""])
100.0
```

When `float(word)` raises the exception, the assignment has not happened
yet, so `result` keeps its value. The except suite must hold at least
one statement, and `continue` says what is meant: go on with the next
word. Of the last four strings only `"1e2"` shows a number. A comma is
no decimal point for `float`, two signs are one too many, and the empty
string shows nothing.

</details>

### 5. Classes of exceptions, and one of our own

An `except` clause names a class. Here a clause handles an exception
whose class it does not name:

```python
>>> try:
...     print(1 / 0)
... except ArithmeticError as e:
...     print("handled a", type(e).__name__)
handled a ZeroDivisionError
```

The classes of exceptions inherit from each other (Week 11).
`ZeroDivisionError` is a subclass of `ArithmeticError`, so every division
by zero *is an* arithmetic error, as every checking account of Week 11
was an account.

> An `except` clause handles the exceptions of its class **and of every
> subclass** of it.

Here is a part of the tree of the classes. A class stands under its base
class.

```text
BaseException
├── KeyboardInterrupt            the user pressed Ctrl-C
└── Exception
    ├── ArithmeticError
    │   └── ZeroDivisionError
    ├── LookupError
    │   ├── IndexError
    │   └── KeyError
    ├── ValueError
    ├── TypeError
    ├── NameError
    ├── AttributeError
    ├── AssertionError
    ├── StopIteration
    └── RuntimeError
        └── RecursionError
```

```python
>>> isinstance(KeyError("x"), LookupError)
True
>>> isinstance(KeyError("x"), ValueError)
False
>>> isinstance(ZeroDivisionError(), Exception)
True
```

`except LookupError:` handles a missing key and a missing position
alike. `except Exception:` handles nearly everything, and that is its
danger:

```python
def careless_mean(numbers):
    """Return the mean of the numbers, or 0 if there is none. It has a mistake."""
    try:
        return sum(numbers) / length(numbers)
    except Exception:
        return 0
```

```python
>>> careless_mean([])
0
>>> careless_mean([1, 2, 6])
0
```

The second answer is wrong, and no error is shown. The author typed
`length` for `len`. Every call raises a `NameError`, and the clause
handles that too, although it was written with a division by zero in
mind. The mistake in the program now looks like an empty list.

> **Handle the exceptions that you expect, and no others.** Name the
> narrowest class that fits. An exception that the program did not expect
> should stop it with a traceback: that is how its author learns about
> the mistake.

Python also allows a clause without any class, `except:`. It handles
everything, even the `KeyboardInterrupt` with which a user stops a
program that hangs. Do not write it.

**A class of our own.** For the calculator this rule asks for a
decision. Its loop shall handle the errors of the person who *uses* the
calculator: a missing parenthesis, an operator that does not exist. It
shall not handle the errors of the people who *write* it, which are a
`NameError` here and a `TypeError` there, as in `careless_mean`. The two
kinds must not have the same class. So the errors of the calculator's
user get a class of their own. A class of exceptions is a class that
inherits from `Exception`, and its body can be a docstring and nothing
else:

```python
class CalcError(Exception):
    """A mistake of the person who uses the calculator."""
```

```python
>>> raise CalcError("unexpected )")
Traceback (most recent call last):
  ...
CalcError: unexpected )
>>> try:
...     raise CalcError("unexpected )")
... except CalcError as e:
...     print("Error:", e)
Error: unexpected )
>>> isinstance(CalcError("x"), Exception), isinstance(CalcError("x"), ValueError)
(True, False)
```

`CalcError` inherits everything from `Exception`: the constructor that
takes a message, and the display. What it adds is its name, and a name
is what an `except` clause needs. From now on a function of the
calculator that cannot go on says `raise CalcError(...)`, and one place
in the program says `except CalcError`. (Python 3.9 and 3.10 write the
last line of such a traceback as `__main__.CalcError: unexpected )`,
with the name of the module in which the class was defined.)

#### Try it now [Core live] — which clause? (4 minutes)

`pick` is defined below. Predict what each of the five calls returns or
raises.

```text
def pick(table, key, position):
    try:
        return table[key][position] / position
    except LookupError as e:
        return "lookup: " + type(e).__name__
    except ArithmeticError:
        return "arithmetic"

table = {"a": [10, 20, 30], "b": "xyz"}
pick(table, "a", 2)
pick(table, "a", 3)
pick(table, "c", 1)
pick(table, "a", 0)
pick(table, "b", 1)
```

<details>
<summary>Reveal solution</summary>

```python
def pick(table, key, position):
    try:
        return table[key][position] / position
    except LookupError as e:
        return "lookup: " + type(e).__name__
    except ArithmeticError:
        return "arithmetic"
```

```python
>>> table = {"a": [10, 20, 30], "b": "xyz"}
>>> pick(table, "a", 2)
15.0
>>> pick(table, "a", 3)
'lookup: IndexError'
>>> pick(table, "c", 1)
'lookup: KeyError'
>>> pick(table, "a", 0)
'arithmetic'
>>> pick(table, "b", 1)
Traceback (most recent call last):
  ...
TypeError: unsupported operand type(s) for /: 'str' and 'int'
```

`IndexError` and `KeyError` are subclasses of `LookupError`, so the
first clause handles both, and `type(e)` tells which one it was. The
fourth call finds the item 10 and divides it by 0. The last call finds
the character `"y"` and divides it by 1: a `TypeError`, which no clause
names. It leaves `pick` and reaches the interpreter.

</details>

---
## Hour 2 — From text to expression

### 6. The language of the calculator

Here is one computation, written in three ways.

```text
1 + 2 * 3              Python, and the arithmetic of school
add(1, mul(2, 3))      Python, with call expressions
(+ 1 (* 2 3))          Lisp
```

All three describe the same tree.

```text
      +
     / \
    1   *
       / \
      2   3
```

The first notation hides the tree. A reader finds it only with a rule
that is written nowhere in the line: multiplication comes before
addition. In the second notation, the one of Week 1, the tree is written
down, because each pair of parentheses is one node. The third is the
second with the parenthesis moved in front of the operator and without
the commas. Python evaluates the second like this, with the rules of
Week 1:

<!-- figure: eval
setup: from operator import add, mul
expr: add(1, mul(2, 3))
-->

Our calculator will do the same for the third. First we must say exactly
what its language is. A language is described by two things: its
**syntax**, which says which texts belong to the language, and its
**meaning**, which says what each of them computes.

**Syntax.** An **expression** of the calculator is

> - a **number**, such as `7`, `-2`, or `3.5`; or
> - a **combination**: an opening parenthesis, an **operator**, zero or
>   more **operands**, and a closing parenthesis. Each operand is an
>   expression. Spaces separate the parts.
>
> The operators are the four symbols `+`, `-`, `*`, and `/`.

**Meaning.**

> - The value of a number is the number.
> - To evaluate a combination, evaluate its operands. Then apply the
>   operator to their values, the **arguments**:
>   - `+` returns the sum of its arguments, and `*` their product;
>   - `-` returns the first argument minus all the others, and the
>     negative of a single argument;
>   - `/` returns the first argument divided by all the others, and 1
>     divided by a single argument.

```text
(+ 1 2 3 4)          10        any number of arguments
(* 2 (+ 1 2) 5)      30
(- 10 1 2 3)         4
(- 5)                -5
(/ 2)                0.5
(+)                  0         the sum of no numbers
```

That is the whole language. It has no rule about which operator comes
first, because the parentheses say it every time. The description of the
syntax uses the word "expression" for the operands, the word that it
defines. Expressions are a recursive data type, as trees are (Week 8),
and every function of this lecture that works on them will be recursive.

The second rule of the meaning is the rule for call expressions of Week
1, almost word for word. There is one difference. In Python the operator
of a call is an expression as well, and it is evaluated. Here it is one
of four fixed symbols. Next week removes the difference.

**Expressions as data.** Inside our program an expression is the data of
Week 9: a number is a Python number, and a combination is a tuple with
the operator, a string, in front.

```python
>>> e = ("+", 1, ("*", 2, 3))
>>> e[0]
'+'
>>> e[1:]
(1, ('*', 2, 3))
```

A string that stands for itself, such as `"+"`, is a **symbol**. The
reader has to build such a value from a text.

> **Lisp connection.** The calculator's language is a small part of
> Scheme. Every expression of this section can be typed into a Scheme
> interpreter, and the answer is the same:
>
> ```scheme
> (+ 1 (* 2 3))          ; 7
> (- 10 1 2 3)           ; 4
> ```
>
> In Lisp this notation is used for data as well. A quotation mark keeps
> an expression from being evaluated, and what remains is a list:
>
> ```scheme
> (car '(+ 1 (* 2 3)))   ; +
> (cdr '(+ 1 (* 2 3)))   ; (1 (* 2 3))
> ```
>
> `car` and `cdr` are `first` and `rest` (Week 7). A Lisp program is
> written in the notation of Lisp's own lists, so a Lisp program can
> take another one apart with the tools that it uses for all its data.
> The notation is called **S-expressions**, for *symbolic expressions*,
> and it is as old as Lisp: John McCarthy's paper of 1960 uses it. Our
> nested tuples are S-expressions with Python's commas and quotation
> marks.

#### Try it now [Core live] — three notations (4 minutes)

1. Write `(1 + 2) * 3 - 8 / 4` in the notation of the calculator, and as
   a nested tuple.
2. Write `(* 2 (+ 3 4) (- 5))` as a Python expression with `+`, `-`, and
   `*`.
3. Give the values of both.

<details>
<summary>Reveal solution</summary>

1. The last operation that Python carries out is the subtraction, so `-`
   is the root of the tree: `(- (* (+ 1 2) 3) (/ 8 4))`, and as data
   `("-", ("*", ("+", 1, 2), 3), ("/", 8, 4))`.
2. `2 * (3 + 4) * -5`.
3. The first is `9 - 2.0`:

```python
>>> (1 + 2) * 3 - 8 / 4
7.0
>>> 2 * (3 + 4) * -5
-70
```

</details>

### 7. Tokens

A text is a string of characters, and the first step is to cut it into
the pieces that mean something.

```python
>>> "(+ 1 (* 2 3))".split()
['(+', '1', '(*', '2', '3))']
```

`split` cuts at the spaces (Week 7), which is nearly right. But a
parenthesis is a piece of its own, and here it sticks to its neighbour.
So put spaces around every parenthesis first:

```python
def tokenize(text):
    """Return the list of the tokens of the string text."""
    spaced = text.replace("(", " ( ").replace(")", " ) ")
    return spaced.split()
```

```python
>>> tokenize("(+ 1 (* 2 3))")
['(', '+', '1', '(', '*', '2', '3', ')', ')']
>>> tokenize("  (*  (+ 1 2)   -4.5)")
['(', '*', '(', '+', '1', '2', ')', '-4.5', ')']
>>> tokenize("")
[]
```

> A **token** is a smallest piece of a text that has a meaning of its
> own: here a parenthesis, a number, or a symbol.

Tokens are to a program what words are to a sentence. Cutting a text
into tokens is called **lexical analysis**. Spaces and the ends of lines
disappear in this step, because they only keep tokens apart. No later
part of the calculator looks at single characters again.

The tokens are strings. The function `atom` of section 4 turns one that
shows a number into the number, and it leaves the others as they are:

```python
>>> [atom(token) for token in tokenize("(* (+ 1 2) -4.5)")]
['(', '*', '(', '+', 1, 2, ')', -4.5, ')']
```

A number or a symbol is called an **atom**: it has no parts, as a
combination has. This two-line tokenizer is as short as it is because
of the notation. In Lisp the parentheses are the only tokens that may
touch their neighbours. In Python `1+2*x` holds five tokens and no
space, and a tokenizer for it must go through the text character by
character. Practice problems 10 and 15 do that.

### 8. Reading

The tokens are a flat list, and an expression is a tree. The step from
one to the other is **syntactic analysis**, or **parsing**, and Lisp
calls it **reading**. The question in it is which closing parenthesis
belongs to which opening one.

Use wishful thinking (Week 6). Suppose we had a function
`read_from(tokens)` that takes the tokens of *one* expression from the
front of the list, removes them from the list, and returns the
expression. What can it find at the front?

- A token that is no parenthesis. Then the expression is an atom, and
  one token is used up.
- An opening parenthesis. Then a combination begins. Its parts are
  expressions, so `read_from` itself can take them from the list, one
  after the other, until the token at the front is the closing
  parenthesis. That parenthesis is removed, and the parts are the
  combination.
- A closing parenthesis. No expression begins with one: an error.
- Nothing, because the list is empty. An expression was expected: an
  error.

```python
def read_from(tokens):
    """Take the tokens of one expression from the front of the list, and return it."""
    if len(tokens) == 0:
        raise CalcError("unexpected end of input")
    token = tokens.pop(0)
    if token == "(":
        parts = []
        while tokens[:1] != [")"]:
            parts.append(read_from(tokens))
        tokens.pop(0)
        return tuple(parts)
    if token == ")":
        raise CalcError("unexpected )")
    return atom(token)
```

```python
>>> tokens = tokenize("(+ 1 (* 2 3))")
>>> read_from(tokens)
('+', 1, ('*', 2, 3))
>>> tokens
[]
>>> tokens = tokenize("7 (- 8 2) x")
>>> read_from(tokens)
7
>>> tokens
['(', '-', '8', '2', ')', 'x']
>>> read_from(tokens)
('-', 8, 2)
>>> tokens
['x']
```

Three things in this short function deserve a second look.

**The list changes.** `tokens.pop(0)` removes the first item of the list
and returns it (Week 10). No call makes a copy, so all the calls of
`read_from` work on one list, the one that the first call was given.
When a recursive call returns, the tokens of its expression are gone,
and the caller goes on with what follows them. The list is the state of
the reading: it holds what has not been read yet.

**The test of the loop.** `tokens[:1]` is the list of the first token,
and it is the empty list when no token is left: a slice (Week 7) never
raises an `IndexError`. So when the tokens run out inside a combination,
the test is true once more, the next call of `read_from` finds the
empty list, and its first lines raise the exception.

**The function calls itself** for every part of a combination, because
the syntax says that every part is an expression. The function has the
shape of the description of the syntax, line by line. Each call reads
one expression, and the tree of the calls is the tree of the
expression.

<!-- figure: trace
class: CalcError
function: tokenize
function: atom
function: read_from
given: tokenize, atom
run: print(read_from(tokenize("(+ 1 (* 2 3))")))
run: print(read_from(tokenize("(* (- 7) 6)")))
error: print(read_from(tokenize("(+ 1 (* 2")))
-->

In the figure every frame has a name `tokens`, and all of them are bound
to the same list, which gets shorter with every token that is taken. The
third run ends early: the text stops inside the inner combination.

`read_from` leaves the tokens behind the first expression in the list. A
whole text should be one expression and nothing else:

```python
def read(text):
    """Return the expression that the string text shows."""
    tokens = tokenize(text)
    expression = read_from(tokens)
    if len(tokens) > 0:
        raise CalcError("unexpected " + tokens[0])
    return expression
```

```python
>>> read("(* (+ 1 2) (- 10 4) 2)")
('*', ('+', 1, 2), ('-', 10, 4), 2)
>>> read("-4.5")
-4.5
>>> read("(+ 1 (* 2 3")
Traceback (most recent call last):
  ...
CalcError: unexpected end of input
>>> read("(+ 1 2))")
Traceback (most recent call last):
  ...
CalcError: unexpected )
>>> read("(+ 1 2) 3")
Traceback (most recent call last):
  ...
CalcError: unexpected 3
```

Follow the third call. `read` calls `read_from` for the outer
combination, which calls `read_from` for the inner one, which reads `*`,
`2`, and `3` and then calls `read_from` on an empty list. That call
raises the exception, four calls deep. It passes through the two calls of
`read_from` and through `read`, and not one of them has a line of code
for it. Here nobody handles it, so the interpreter shows it. In Hour 3
the loop of the calculator will.

**What the reader does not check.** Look at what it accepts:

```python
>>> read("(1 2 3)")
(1, 2, 3)
>>> read("(+ x (sqrt 2))")
('+', 'x', ('sqrt', 2))
>>> read("()")
()
```

None of these is an expression of the calculator: a number is no
operator, there are no names, and a combination needs an operator. The
reader does not mind. It knows the *notation*, which is atoms and
parentheses that match, and it turns every text in this notation into
nested tuples. Whether the tuples mean anything is a question for the
evaluator. This division is useful: the same reader will serve next
week's language without a change, and it could read data that is no
program at all.

#### Try it now [Core live] — accepted or refused? (5 minutes)

For each text, write what `read` returns, or the message of the
`CalcError` that it raises.

```text
1.  read("(- (* 2 3) (/ 8 4) 1)")
2.  read("( + 1 2 )")
3.  read(")(")
4.  read("((1))")
5.  read("(+ 1 (2 3)")
6.  read("+ 1 2")
7.  read("")
```

How many times is `read_from` called for the first text?

<details>
<summary>Reveal solution</summary>

```python
>>> read("(- (* 2 3) (/ 8 4) 1)")
('-', ('*', 2, 3), ('/', 8, 4), 1)
>>> read("( + 1 2 )")
('+', 1, 2)
>>> read("((1))")
((1,),)
```

```python
>>> for text in [")(", "(+ 1 (2 3)", "+ 1 2", ""]:
...     try:
...         print(read(text))
...     except CalcError as e:
...         print("CalcError:", e)
CalcError: unexpected )
CalcError: unexpected end of input
CalcError: unexpected 1
CalcError: unexpected end of input
```

Text 4 is a combination whose only part is a combination whose only part
is 1. Python writes a tuple of one item with a comma, `(1,)`. In text 5
the inner combination is complete, and the outer one is not. In text 6
the first expression is the symbol `+`, and then a token is left. The
empty text has no expression to begin with.

`read_from` is called once for every expression: 3 combinations and 8
atoms in the first text, so 11 times.

</details>

#### Try it now [Core live] — more than one expression (6 minutes)

A program is often a series of expressions. Write `read_all(text)`,
which returns the list of all the expressions that the text shows. Use
`tokenize` and `read_from`.

```text
>>> read_all("(+ 1 2) 7 (* 2 (- 3))")
[('+', 1, 2), 7, ('*', 2, ('-', 3))]
>>> read_all("")
[]
```

What does your function do with the text `"(+ 1 2) )"`?

<details>
<summary>Reveal solution</summary>

```python
def read_all(text):
    """Return the list of the expressions that the string text shows."""
    tokens = tokenize(text)
    expressions = []
    while len(tokens) > 0:
        expressions.append(read_from(tokens))
    return expressions
```

```python
>>> read_all("(+ 1 2) 7 (* 2 (- 3))")
[('+', 1, 2), 7, ('*', 2, ('-', 3))]
>>> read_all("")
[]
>>> read_all("(+ 1 2) )")
Traceback (most recent call last):
  ...
CalcError: unexpected )
```

Each call of `read_from` takes one expression and leaves the rest, which
is what the loop needs. For the last text the second call finds a
closing parenthesis at the front. The exception leaves `read_all` too,
and the list with the first expression is lost with the frame: a
function that raises an exception returns nothing, not even a part of
its work.

</details>

### 9. Writing

The third station of the calculator, printing, is the reverse of
reading: from an expression to a text. For the calculator's values it
is easy, because they are numbers, and `print` displays a number. But
the error messages need to show expressions, and so will every value of
next week's language. The function is an exercise of Week 9:

```python
def to_lisp(e):
    """Return the expression e as a string in the notation of Lisp."""
    if isinstance(e, tuple):
        return "(" + " ".join([to_lisp(part) for part in e]) + ")"
    return str(e)
```

```python
>>> to_lisp(("+", 1, ("*", 2, 3)))
'(+ 1 (* 2 3))'
>>> to_lisp(read("( *   (+ 1 2)(- 5) )"))
'(* (+ 1 2) (- 5))'
>>> read(to_lisp(("*", ("-", 5), 2.5)))
('*', ('-', 5), 2.5)
```

`read` and `to_lisp` undo each other. For every expression `e`,
`read(to_lisp(e))` is `e` again. For a text, `to_lisp(read(text))` is
the same expression with tidy spaces. Two functions that are each
other's reverse test each other: a mistake in one of them breaks the
round trip.

---
## Hour 3 — From expression to value

### 10. `calc_eval` and `calc_apply`

The middle station computes the value of an expression. Begin with what
the four operators mean. Each is a function that takes a list of numbers.
For `+` Python has `sum`, and the other three are written in a few lines.

```python
def product(numbers):
    """Return the product of a list of numbers."""
    result = 1
    for x in numbers:
        result = result * x
    return result

def subtract(numbers):
    """Return the first number minus the others, or the negative of the only one."""
    if len(numbers) == 0:
        raise CalcError("- needs at least one argument")
    if len(numbers) == 1:
        return -numbers[0]
    return numbers[0] - sum(numbers[1:])

def divide(numbers):
    """Return the first number divided by the others, or 1 divided by the only one."""
    if len(numbers) == 0:
        raise CalcError("/ needs at least one argument")
    if len(numbers) == 1:
        return 1 / numbers[0]
    return numbers[0] / product(numbers[1:])
```

```python
>>> product([2, 3, 5]), product([])
(30, 1)
>>> subtract([10, 1, 2, 3]), subtract([5])
(4, -5)
>>> divide([12, 2, 3]), divide([2])
(2.0, 0.5)
```

An expression is data, and data gets predicates and selectors (Week 9):

```python
def is_number(e):
    """Return True if the expression e is a number."""
    return isinstance(e, (int, float))

def is_symbol(e):
    """Return True if the expression e is a symbol."""
    return isinstance(e, str)

def operator(e):
    """Return the operator of the combination e."""
    return e[0]

def operands(e):
    """Return the tuple of the operands of the combination e."""
    return e[1:]
```

Now the evaluator. It is two functions.

```python
def calc_eval(e):
    """Return the value of the expression e of the calculator."""
    if is_number(e):
        return e
    if is_symbol(e):
        raise CalcError(f"{e} has no value")
    if len(e) == 0:
        raise CalcError("() has no operator")
    arguments = [calc_eval(operand) for operand in operands(e)]
    return calc_apply(operator(e), arguments)

def calc_apply(op, args):
    """Apply the operator op to the list of numbers args, and return the result."""
    if op == "+":
        return sum(args)
    if op == "-":
        return subtract(args)
    if op == "*":
        return product(args)
    if op == "/":
        return divide(args)
    raise CalcError("unknown operator: " + to_lisp(op))
```

```python
>>> calc_eval(("+", 1, ("*", 2, 3)))
7
>>> calc_eval(read("(* (+ 1 2) (- 10 4) 2)"))
36
>>> calc_eval(read("(/ (+ 1 2 3) (- 4))"))
-1.5
>>> calc_eval(read("(+)")), calc_eval(read("42"))
(0, 42)
```

Put the meaning of the language, as section 6 states it, next to
`calc_eval`.

| The rule | The code |
|---|---|
| The value of a number is the number. | `if is_number(e): return e` |
| To evaluate a combination, evaluate its operands. | `arguments = [calc_eval(operand) for operand in operands(e)]` |
| Then apply the operator to their values. | `return calc_apply(operator(e), arguments)` |

In Week 1 these sentences described what Python does with
`add(1, mul(2, 3))`. Now they are a program, and the expressions that it
evaluates are our own data. The two functions divide the work as the
rule does.

- **`calc_eval` knows expressions.** It tells the kinds of expression
  apart, and it knows that the operands come first. It does not know
  what `+` does.
- **`calc_apply` knows operators.** It gets numbers and returns a
  number. It never sees an expression: when it is called, every operand
  has been evaluated.

`calc_eval` calls itself for the operands, so the calls follow the tree
of the expression, and each combination ends with one call of
`calc_apply`.

<!-- figure: trace
view: tree
class: CalcError
function: to_lisp
function: product
function: subtract
function: divide
function: is_number
function: is_symbol
function: operator
function: operands
function: calc_eval
function: calc_apply
given: to_lisp, product, subtract, divide, is_number, is_symbol, operator, operands
run: print(calc_eval(("+", 1, ("*", 2, 3))))
run: print(calc_eval(("*", ("+", 1, 2), ("-", 5))))
error: print(calc_eval(("+", 1, ("/", 6, ("-", 2, 2)))))
-->

**Errors.** The evaluator meets the expressions that the reader let
through.

```python
>>> calc_eval(read("(+ 1 x)"))
Traceback (most recent call last):
  ...
CalcError: x has no value
>>> calc_eval(read("(sqrt 16)"))
Traceback (most recent call last):
  ...
CalcError: unknown operator: sqrt
>>> calc_eval(read("((+ 1 2) 3)"))
Traceback (most recent call last):
  ...
CalcError: unknown operator: (+ 1 2)
>>> calc_eval(read("(* 2 (-))"))
Traceback (most recent call last):
  ...
CalcError: - needs at least one argument
>>> calc_eval(read("(+ 1 (/ 6 (- 2 2)))"))
Traceback (most recent call last):
  ...
ZeroDivisionError: division by zero
```

The first four exceptions are raised by our own `raise` statements. The
last one is raised by Python, at the `/` in `divide`, and it travels in
the same way: out of `divide`, `calc_apply`, and three calls of
`calc_eval`. The third run of the figure shows it.

What does the calculator answer to `(sqrt (/ 1 0))`? The operator is
unknown, and an operand divides by zero. Our code decides: the operands
are evaluated before `calc_apply` looks at the operator, so the answer
is the division by zero. Nobody planned this. An interpreter answers
every question about its language, also the questions that its author
never asked.

> **Lisp connection.** SICP section 4.1 writes the evaluator of Scheme
> in Scheme. Its heart is two procedures, `eval` and `apply`. This is
> `eval`, with the kinds of expression of next week left out:
>
> ```scheme
> (define (eval exp env)
>   (cond ((self-evaluating? exp) exp)
>         ((variable? exp) (lookup-variable-value exp env))
>         ;; ... the special forms: quote, define, if, lambda, ...
>         ((application? exp)
>          (apply (eval (operator exp) env)
>                 (list-of-values (operands exp) env)))
>         (else
>          (error "Unknown expression type -- EVAL" exp))))
> ```
>
> A number is `self-evaluating`. An `application` is our combination:
> `list-of-values` evaluates the operands, and `apply` gets the
> arguments. Two things are different. This `eval` has a second
> parameter, the environment `env`, in which it looks up the names. And
> it evaluates the operator too, with `(eval (operator exp) env)`, so
> the operator can be any expression whose value is a procedure. Both
> arrive in our interpreter next week.

#### Try it now [Core live] — be the evaluator (4 minutes)

Give the value of each expression, or the error.

```text
1.  (+ (* 2 3) (- 8))
2.  (* (+) (- 4 1 1))
3.  (/ 8 2 2)
4.  (- (/ 1 2))
5.  (+ 1 (*))
6.  (+ 1 (2))
```

How many calls of `calc_eval` and of `calc_apply` does the first one
need?

<details>
<summary>Reveal solution</summary>

```python
>>> [calc_eval(read(text)) for text in ["(+ (* 2 3) (- 8))", "(* (+) (- 4 1 1))"]]
[-2, 0]
>>> [calc_eval(read(text)) for text in ["(/ 8 2 2)", "(- (/ 1 2))", "(+ 1 (*))"]]
[2.0, -0.5, 2]
>>> calc_eval(read("(+ 1 (2))"))
Traceback (most recent call last):
  ...
CalcError: unknown operator: 2
```

`(+)` is 0, so the second product is 0. `(*)` is 1, the product of no
numbers. `/` returns a `float`, as Python's `/` does. In the last
expression `(2)` is a combination whose operator is the number 2.

The first expression has three combinations and three numbers. That is
six calls of `calc_eval`, one for every expression, and three calls of
`calc_apply`, one for every combination.

</details>

### 11. The read-eval-print loop

The three stations are ready, and one line puts them together:

```python
>>> print(calc_eval(read("(+ 1 (* 2 3))")))
7
```

A calculator must also survive a line that is wrong. This is the place
that knows what to do with an error of its user: show the message and go
on.

```python
def rep(line):
    """Read the line, evaluate it, and print its value or the error in it."""
    try:
        print(calc_eval(read(line)))
    except (CalcError, ZeroDivisionError) as e:
        print("Error:", e)

def repl(lines):
    """Read, evaluate, and print each of the lines."""
    for line in lines:
        print("calc>", line)
        rep(line)
```

```python
>>> repl(["(+ 1 (* 2 3))", "(/ 1 0)", "(+ 1 (* 2 3", "(* 2 5)"])
calc> (+ 1 (* 2 3))
7
calc> (/ 1 0)
Error: division by zero
calc> (+ 1 (* 2 3
Error: unexpected end of input
calc> (* 2 5)
10
```

This is the session of section 1. The second line fails in the
evaluator and the third in the reader, several calls deep each time. All
those calls are given up, the handler in `rep` prints one line, and the
loop takes the next line as if nothing had happened. `rep` stands for
*read, eval, print*, and `repl` adds the loop.

**Which exceptions?** The clause names two classes, and each stands for
a decision.

- `CalcError` is our class for the mistakes of the calculator's user.
  Handling it is the purpose of the loop.
- `ZeroDivisionError` is Python's class. We let Python find the division
  by zero, because it does that well, and we count it as a mistake of
  the user.
- Everything else is not handled, and that is a decision too. If
  `calc_apply` had a mistake such as `arg` for `args`, the `NameError`
  would stop the calculator with a traceback. That is right. The user
  of the calculator can do nothing about a mistake in the calculator,
  and its author needs the traceback. An `except Exception` in `rep`
  would turn every mistake of ours into a polite line that blames the
  user's expression.

An interpreter has two kinds of reader for its messages: the person who
uses the language, and the person who builds it. The two classes keep
them apart.

> **Supporting.** A real calculator takes its lines from the keyboard.
> The function `input(prompt)` displays the prompt, waits until the user
> has typed a line, and returns the line as a string. When the input
> ends, which a user says with Ctrl-D (Ctrl-Z and Enter on Windows), it
> raises an `EOFError`:
>
> ```python skip
> def calculator():
>     """Read lines from the keyboard, and print the value of each."""
>     while True:
>         try:
>             line = input("calc> ")
>         except EOFError:
>             print()
>             return
>         rep(line)
> ```
>
> The `try` statement surrounds the call of `input` and nothing else,
> because the end of the input is the one exception that this function
> expects. The notes cannot run this block. The example program
> `calc.py` holds the whole calculator with this loop: run it and type.

> **Lisp connection.** The loop of SICP section 4.1.4 is called the
> driver loop:
>
> ```scheme
> (define (driver-loop)
>   (prompt-for-input input-prompt)
>   (let ((input (read)))
>     (let ((output (eval input the-global-environment)))
>       (announce-output output-prompt)
>       (user-print output)))
>   (driver-loop))
> ```
>
> It reads, evaluates, prints, and calls itself to do it again. The name
> *read-eval-print loop* comes from Lisp, where the three stations are
> three procedures with these names. `read` is part of the language: a
> Lisp program can read an expression as data whenever it wants.

#### Try it now [Core live] — the calculator answers (4 minutes)

Predict the display.

```text
>>> repl(["(- 7)", "(- 7 (* 2 2", "(2 + 3)", "(+ 2 3) (* 4 5)",
...       "(* 2 (/ 3 0))", "(/ 0 3)"])
```

<details>
<summary>Reveal solution</summary>

```python
>>> repl(["(- 7)", "(- 7 (* 2 2", "(2 + 3)", "(+ 2 3) (* 4 5)",
...       "(* 2 (/ 3 0))", "(/ 0 3)"])
calc> (- 7)
-7
calc> (- 7 (* 2 2
Error: unexpected end of input
calc> (2 + 3)
Error: + has no value
calc> (+ 2 3) (* 4 5)
Error: unexpected (
calc> (* 2 (/ 3 0))
Error: division by zero
calc> (/ 0 3)
0.0
```

The third line is read without complaint, as a combination with the
operator `2` and the operands `+` and `3`. The evaluator begins with the
operands, and the symbol `+` has no value. `read` accepts one
expression, so the fourth line is refused, and nothing of it is
evaluated. In the fifth line the exception passes the multiplication:
no product is computed.

</details>

### 12. A language that grows

A calculator with four operators is a small thing. How does it get a
fifth? As `calc_apply` stands, by a new `if` statement in its body. The
chain of `if` statements does the work of a table, and a table can be
data. In Week 9 it was a list of pairs. Since Week 10 it is a
dictionary:

```python
OPERATORS = {"+": sum, "-": subtract, "*": product, "/": divide}

def calc_apply(op, args):
    """Apply the operator op to the list of numbers args, and return the result."""
    if not is_symbol(op) or op not in OPERATORS:
        raise CalcError("unknown operator: " + to_lisp(op))
    return OPERATORS[op](args)
```

```python
>>> calc_eval(read("(* (+ 1 2) (- 10 4) 2)"))
36
>>> calc_eval(read("(sqrt 16)"))
Traceback (most recent call last):
  ...
CalcError: unknown operator: sqrt
```

`calc_eval` did not change, and it uses the new `calc_apply` at once: a
name in the body of a function is looked up when the body runs. A new
operator is now a new entry of the table. The value of the entry is a
function that takes the list of the arguments:

```python
def square_root(numbers):
    """Return the square root of the only number of the list."""
    if len(numbers) != 1:
        raise CalcError("sqrt needs exactly one argument")
    if numbers[0] < 0:
        raise CalcError(f"sqrt of the negative number {numbers[0]}")
    return numbers[0] ** 0.5
```

```python
>>> OPERATORS["sqrt"] = square_root
>>> repl(["(sqrt 16)", "(sqrt (+ (* 3 3) (* 4 4)))", "(sqrt 1 2)", "(sqrt (- 4))"])
calc> (sqrt 16)
4.0
calc> (sqrt (+ (* 3 3) (* 4 4)))
5.0
calc> (sqrt 1 2)
Error: sqrt needs exactly one argument
calc> (sqrt (- 4))
Error: sqrt of the negative number -4
```

The language grew, and no line of the reader, of `calc_eval`, or of
`calc_apply` was touched. A symbol is bound to a function in a table:
that is the beginning of an environment, and next week the table
becomes one.

#### Try it now [Core live] — two more operators (6 minutes)

Give the calculator the operators `max`, which takes one or more
arguments and returns the largest, and `abs`, which takes exactly one.
A wrong number of arguments is a `CalcError`.

```text
>>> repl(["(max 3 (abs (- 7)) 5)", "(abs 1 2)", "(max)"])
calc> (max 3 (abs (- 7)) 5)
7
calc> (abs 1 2)
Error: abs needs exactly one argument
calc> (max)
Error: max needs at least one argument
```

What would the calculator do with `(max)` if the entry were simply
`OPERATORS["max"] = max`?

<details>
<summary>Reveal solution</summary>

```python
def largest(numbers):
    """Return the largest number of the list, which must not be empty."""
    if len(numbers) == 0:
        raise CalcError("max needs at least one argument")
    return max(numbers)

def absolute(numbers):
    """Return the absolute value of the only number of the list."""
    if len(numbers) != 1:
        raise CalcError("abs needs exactly one argument")
    return abs(numbers[0])
```

```python
>>> OPERATORS["max"] = largest
>>> OPERATORS["abs"] = absolute
>>> repl(["(max 3 (abs (- 7)) 5)", "(abs 1 2)", "(max)"])
calc> (max 3 (abs (- 7)) 5)
7
calc> (abs 1 2)
Error: abs needs exactly one argument
calc> (max)
Error: max needs at least one argument
```

Python's `max` takes a list, so `OPERATORS["max"] = max` works for every
correct expression. For `(max)` it gets the empty list and raises a
`ValueError`, and `rep` does not handle that class: the calculator
stops with a traceback because of a mistake of its user. The checks in
`largest` turn Python's exception into ours. A function of the table
has to speak the language of the calculator, in its errors as well.

</details>

**What an operator cannot be.** Not everything fits into the table.
Suppose we want a choice: `(if c a b)` has the value of `a` if `c` is
not 0, and the value of `b` otherwise. As an operator it is one line:

```python
>>> OPERATORS["if"] = lambda numbers: numbers[1] if numbers[0] != 0 else numbers[2]
>>> repl(["(if 1 10 20)", "(if (- 3 3) 10 20)", "(if 0 (/ 1 0) 5)"])
calc> (if 1 10 20)
10
calc> (if (- 3 3) 10 20)
20
calc> (if 0 (/ 1 0) 5)
Error: division by zero
```

The last answer should be 5. The condition is 0, so the division is the
operand that is *not* wanted, and the calculator has carried it out all
the same. The cause is in `calc_eval`. It evaluates every operand before
`calc_apply` is called, as Python does with the arguments of a function
(Week 13). An operator gets values, and by then it is too late to
decide which of the operands to evaluate. A choice is no operator. It
is a new *kind of expression*, with an evaluation rule of its own, and
its place is in `calc_eval`. Such an expression is called a **special
form**. Practice problem 13 gives the calculator this rule.

The calculator lacks more than that. It has no names: `(define x 3)`
would need a memory, and `x` a place to look. It has no functions of the
user's own. Names, functions, and special forms are next week's lecture.
The reader stays as it is. The evaluator grows from two short functions
to two functions of a page, and then it runs programs with recursion.

**A place to start from.** Look back at where each decision about the
language was made.

| To change | Change |
|---|---|
| how a program looks (the notation) | `tokenize` and `read_from` |
| which operators there are | the table `OPERATORS` |
| the rules of evaluation | `calc_eval` |
| how the answers look | the `print` in `rep` |

Every row is a few lines of Python. Brackets instead of parentheses are
a change of the first row (practice problem 8), and so is the notation
`1 + 2 * 3`, with a reader that knows which operator comes first
(practice problem 15). A calculator for fractions or for vectors is a
change of the second. A language of your own, the subject of the
hackathon, begins with a choice in each row. The example program
`calc.py` is the whole calculator in one file, about eighty lines of
code, with the loop that reads from the keyboard.

**What a team hands in.** The hackathon encourages AI, so a team need
not write its interpreter itself. A team answers for two other things,
the first two abilities of Week 1: saying exactly what the language
should do, and judging whether the interpreter does it. With its
presentation, each team hands in three things.

1. **A specification on one page.** How a program looks and what each
   kind of expression means, with at least five example programs and the
   result of each.
2. **The tests.** The programs with which the team judged the
   interpreter, each with the result that the team expects. Good tests
   also try the boundaries, and programs that must be refused with an
   error.
3. **One error that the team caught** in code that an AI system wrote:
   the program that showed it, what came out, what should have come out,
   and the repair.

---

## Summary

- An **exception** is an object that describes what stopped a
  computation. `raise` ends the function at once and returns nothing;
  the callers end too, one after the other, until a `try` statement
  handles the exception or the program stops with a **traceback**.
- `try: ... except Class as e: ...` runs the try suite. If an exception
  of the class is raised while it runs, at any depth of calls, the rest
  of the suite is skipped and the except suite runs. An exception of
  another class travels on.
- An exception lets the function that *notices* a problem and the
  function that *knows what to do* be far apart, with nothing in the
  code between them.
- Exceptions are objects of classes, and an `except` clause handles its
  class and every subclass. Handle the narrowest class that fits, and
  give the errors of your own program's users a class of their own:
  `class CalcError(Exception)`.
- A language has a **syntax** and a **meaning**. The calculator's
  expressions are numbers and combinations `(operator operand ...)`,
  the notation of Lisp.
- **Tokens** are the smallest pieces of a text that mean something.
  `tokenize` cuts a text into tokens, and `atom` turns a token into a
  number or a symbol.
- The **reader** builds the tree from the flat list of tokens.
  `read_from` takes one expression from the front of the list and calls
  itself for the parts of a combination; the list of tokens is its
  state.
- **`calc_eval`** knows the kinds of expression and evaluates the
  operands. **`calc_apply`** knows what the operators do with numbers.
  Together they are the evaluation rule of Week 1, written as a
  program.
- The **read-eval-print loop** reads a line, evaluates it, prints the
  value, and goes on. It handles the errors of the language's user and
  no others.
- An operator is an entry of a table. A construct that must decide
  which operands are evaluated, such as `if`, is no operator: it needs
  a rule in the evaluator.

---

## Self-check: what would Python display?

Predict the display of each numbered item, then open the answers. Each item
starts in a fresh interpreter.

**1.**

```python
def tenfold(n):
    if n > 2:
        raise ValueError("too big")
    return n * 10

results = []
for n in [1, 3, 2]:
    try:
        results.append(tenfold(n))
    except ValueError as problem:
        results.append(str(problem))
print(results)
```

**2.**

```python
visited = []

def step(n):
    visited.append(n)
    if n == 2:
        raise RuntimeError("two")
    return n

try:
    amount = step(1) + step(2) + step(3)
except RuntimeError:
    amount = -1
print(amount, visited)
```

**3.**

```python
def inner(d, key):
    return d[key]

def middle(d, key):
    try:
        return inner(d, key) + 1
    except TypeError:
        return "type"

def outer(d, key):
    try:
        return middle(d, key)
    except KeyError:
        return "key"

print(outer({"a": 1}, "a"), outer({"a": 1}, "b"), outer({"a": "x"}, "a"))
```

**4.**

```python
def kind(action):
    try:
        action()
    except ArithmeticError:
        return "arithmetic"
    except Exception as problem:
        return type(problem).__name__
    return "nothing"

actions = [lambda: 1 / 0, lambda: [][0], lambda: int("x"), lambda: 0]
print([kind(action) for action in actions])
```

**5.**

```python
def number_or_word(word):
    try:
        return int(word)
    except ValueError:
        try:
            return float(word)
        except ValueError:
            return word

print([number_or_word(word) for word in "7 7.0 -7 seven 7e1 +".split()])
```

**6.**

```python
def pieces(text):
    return text.replace("(", " ( ").replace(")", " ) ").split()

line = "(max (- 3) 2.5)"
print(len(line.split()), len(pieces(line)), pieces(line)[3:6])
```

**7.**

```python
def take(words):
    word = words.pop(0)
    if word != "(":
        return word
    parts = []
    while words[0] != ")":
        parts.append(take(words))
    words.pop(0)
    return tuple(parts)

left = "( a ( b c ) d ) e".split()
tree = take(left)
print(tree, left, len(tree))
```

**8.**

```python
def value(u):
    if not isinstance(u, tuple):
        return u
    numbers = [value(part) for part in u[1:]]
    if u[0] == "+":
        return sum(numbers)
    if u[0] == "max":
        return max(numbers)
    raise ValueError("unknown operator " + u[0])

print(value(("+", 1, ("max", 2, 7, 3))), value(("max", ("+",), ("+", 1, 1))))
```

<details>
<summary>Reveal answers</summary>

```python
>>> print(results)
[10, 'too big', 20]
>>> print(amount, visited)
-1 [1, 2]
>>> print(outer({"a": 1}, "a"), outer({"a": 1}, "b"), outer({"a": "x"}, "a"))
2 key type
>>> print([kind(action) for action in actions])
['arithmetic', 'IndexError', 'ValueError', 'nothing']
>>> print([number_or_word(word) for word in "7 7.0 -7 seven 7e1 +".split()])
[7, 7.0, -7, 'seven', 70.0, '+']
>>> print(len(line.split()), len(pieces(line)), pieces(line)[3:6])
4 8 ['-', '3', ')']
>>> print(tree, left, len(tree))
('a', ('b', 'c'), 'd') ['e'] 3
>>> print(value(("+", 1, ("max", 2, 7, 3))), value(("max", ("+",), ("+", 1, 1))))
8 2
```

- Item 1: the exception of `tenfold(3)` is handled inside the loop, so
  the loop goes on with 2.
- Item 2: `step(2)` raises the exception before the sum is complete.
  `step(3)` is never called, and the assignment in the try suite does
  not happen. The list keeps what was appended before the exception.
- Item 3: for the key `"b"`, `inner` raises a `KeyError`. The clause in
  `middle` names another class, so the exception goes on to `outer`. For
  the value `"x"`, the addition in `middle` raises a `TypeError`, and
  `middle` handles it itself.
- Item 4: Python takes the first clause that fits. A `ZeroDivisionError`
  is an `ArithmeticError`. The other two exceptions fit only the second
  clause, and without an exception the function reaches its last line.
- Item 5: `"7.0"` and `"7e1"` are refused by `int` and accepted by
  `float`.
- Item 6: `split` alone leaves the parentheses at their neighbours.
- Item 7: `take` uses up the tokens of one expression. The token `e`
  stays in the list.
- Item 8: `("+",)` is a sum without operands, 0, so the second value is
  the larger of 0 and 2.

</details>

---

## Looking ahead

There is no examination next week. Exam 10, in Week 16, covers this week
and the next one.

The calculator evaluates, and it cannot abstract: it has no names and no
functions. Next week it gets both. `define` binds a name in an
environment, `lambda` makes a function that remembers the environment in
which it was created, and `if` becomes the first special form. The
frames and the parents of the environment diagrams, which we have drawn
by hand since Week 5, turn into a small data structure, and
`calc_apply` learns to apply a function of the user by evaluating its
body. Then the interpreter runs recursive programs in a language that
we built ourselves.

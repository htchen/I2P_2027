# Week 14 Practice — Interpretation of Programs I

18 ungraded problems. Work on as many as you can; the examinations use problems of the same style and the same four levels.

## How to work on a problem

1. Open the starter file and read the statement at the top.
2. Replace `"*** YOUR CODE HERE ***"` with your own code. Use only the Python features introduced in the lectures so far.
3. Run the examples in the docstrings:

   ```sh
   python3 -m doctest p01_part_of_a_whole.py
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
| 1 | [Part of a Whole](#p01-part-of-a-whole) | Fundamental | 6 | [`p01_part_of_a_whole.py`](p01_part_of_a_whole.py) |
| 2 | [The Numbers in a Text](#p02-the-numbers-in-a-text) | Fundamental | 8 | [`p02_the_numbers_in_a_text.py`](p02_the_numbers_in_a_text.py) |
| 3 | [What Happened?](#p03-what-happened) | Fundamental | 8 | [`p03_what_happened.py`](p03_what_happened.py) |
| 4 | [How Deep?](#p04-how-deep) | Fundamental | 8 | [`p04_how_deep.py`](p04_how_deep.py) |
| 5 | [Fix the Reader](#p05-fix-the-reader) | Fundamental | 10 | [`p05_fix_the_reader.py`](p05_fix_the_reader.py) |
| 6 | [The Usual Notation](#p06-the-usual-notation) | Standard | 14 | [`p06_the_usual_notation.py`](p06_the_usual_notation.py) |
| 7 | [Operators at the End](#p07-operators-at-the-end) | Standard | 12 | [`p07_operators_at_the_end.py`](p07_operators_at_the_end.py) |
| 8 | [Two Kinds of Brackets](#p08-two-kinds-of-brackets) | Standard | 15 | [`p08_two_kinds_of_brackets.py`](p08_two_kinds_of_brackets.py) |
| 9 | [A Calculator of Integers](#p09-a-calculator-of-integers) | Standard | 14 | [`p09_a_calculator_of_integers.py`](p09_a_calculator_of_integers.py) |
| 10 | [Find and Fix: The Last Token](#p10-find-and-fix-the-last-token) | Standard | 15 | [`p10_find_and_fix_the_last_token.py`](p10_find_and_fix_the_last_token.py) |
| 11 | [Where Is the Mistake?](#p11-where-is-the-mistake) | Intermediate | 18 | [`p11_where_is_the_mistake.py`](p11_where_is_the_mistake.py) |
| 12 | [From Lisp to Postfix](#p12-from-lisp-to-postfix) | Intermediate | 20 | [`p12_from_lisp_to_postfix.py`](p12_from_lisp_to_postfix.py) |
| 13 | [A Choice in the Calculator](#p13-a-choice-in-the-calculator) | Intermediate | 20 | [`p13_a_choice_in_the_calculator.py`](p13_a_choice_in_the_calculator.py) |
| 14 | [The Last Answer](#p14-the-last-answer) | Intermediate | 22 | [`p14_the_last_answer.py`](p14_the_last_answer.py) |
| 15 | [Reading the Usual Notation](#p15-reading-the-usual-notation) | Challenging | 35 | [`p15_reading_the_usual_notation.py`](p15_reading_the_usual_notation.py) |
| 16 | [A Calculator Without Recursion](#p16-a-calculator-without-recursion) | Challenging | 35 | [`p16_a_calculator_without_recursion.py`](p16_a_calculator_without_recursion.py) |
| 17 | [Write the Tests: The Time of Day](#p17-write-the-tests-the-time-of-day) | Standard | 15 | [`p17_write_the_tests_the_time_of_day.py`](p17_write_the_tests_the_time_of_day.py) |
| 18 | [Read and Judge: A Ratio in a Text](#p18-read-and-judge-a-ratio-in-a-text) | Standard | 15 | [`p18_read_and_judge_a_ratio_in_a_text.py`](p18_read_and_judge_a_ratio_in_a_text.py) |

---

## P01. Part of a Whole

*Fundamental · about 6 minutes · [`p01_part_of_a_whole.py`](p01_part_of_a_whole.py)*

Write `percentage(part, whole)`, which returns `100 * part / whole`: how
many percent of `whole` the number `part` is. The function refuses
arguments that make no sense. It checks three things, in this order, and
raises an exception at the first one that fails.

1. `part` and `whole` are numbers: each of them is an `int` or a `float`.
   If one of them is not, the function raises a `TypeError` with the
   message `"part and whole must be numbers"`.
2. `whole` is greater than 0. If it is not, the function raises a
   `ValueError` with the message `"whole must be positive"`.
3. `part` is at least 0 and at most `whole`. If it is not, the function
   raises a `ValueError` with the message
   `"part must be between 0 and whole"`.

The tests do not use `True` or `False` as an argument.

```python
def percentage(part, whole):
    """Return how many percent of whole the number part is.

    >>> percentage(1, 4)
    25.0
    >>> percentage(30, 30)
    100.0
    >>> percentage(5, 0)
    Traceback (most recent call last):
        ...
    ValueError: whole must be positive
    >>> percentage("1", 4)
    Traceback (most recent call last):
        ...
    TypeError: part and whole must be numbers
    """
    "*** YOUR CODE HERE ***"
```

---

## P02. The Numbers in a Text

*Fundamental · about 8 minutes · [`p02_the_numbers_in_a_text.py`](p02_the_numbers_in_a_text.py)*

Write `numbers_in(text)`. The string `text` is a row of words with spaces
between them, so `text.split()` gives the list of the words. The function
returns the list of the numbers that the words show, in the order of the
text:

- a word that `int` accepts gives the integer `int(word)`;
- any other word that `float` accepts gives the number `float(word)`;
- a word that neither of them accepts gives nothing.

The function raises no exception, whatever the words are.

Do not look at the characters of a word to decide which of the three
cases it is. The way to find out whether `int` accepts a word is to call
it, and to handle the exception with which it refuses.

```python
def numbers_in(text):
    """Return the list of the numbers that the words of the string text show.

    >>> numbers_in("3 apples and 2.5 pears")
    [3, 2.5]
    >>> numbers_in("no number here")
    []
    >>> numbers_in("-7 +4 1e3 x9 12.")
    [-7, 4, 1000.0, 12.0]
    """
    "*** YOUR CODE HERE ***"
```

---

## P03. What Happened?

*Fundamental · about 8 minutes · [`p03_what_happened.py`](p03_what_happened.py)*

Write `outcome(function, argument)`, which calls `function(argument)`
once and reports what happened, as a tuple.

- If the call returns a value `v`, the report is `("value", v)`.
- If the call raises an exception `e` of the class `Exception` or of one
  of its subclasses, the report is `("error", name, message)`. `name` is
  the name of the class of `e`, a string such as `"ZeroDivisionError"`,
  and `message` is `str(e)`.

So no exception of these classes leaves `outcome`, whatever the function
does.

```python
def outcome(function, argument):
    """Call function(argument) once, and return a report of what happened.

    >>> outcome(int, "42")
    ('value', 42)
    >>> outcome(int, "x")
    ('error', 'ValueError', "invalid literal for int() with base 10: 'x'")
    >>> outcome(lambda x: 10 / x, 0)
    ('error', 'ZeroDivisionError', 'division by zero')
    """
    "*** YOUR CODE HERE ***"
```

---

## P04. How Deep?

*Fundamental · about 8 minutes · [`p04_how_deep.py`](p04_how_deep.py)*

Write `depth(text)`. The string `text` may have the parentheses `(` and
`)` among its characters; all the other characters do not matter. Read
from left to right, a `(` opens a parenthesis, and a `)` closes the one
that was opened last and is still open. The function returns the largest
number of parentheses that are open at one time: 0 for a text without
parentheses, and 2 for `"(+ 1 (* 2 3))"`.

If the parentheses do not match, the function raises a `ValueError`:

- with the message `"unexpected )"`, at a `)` that comes when no
  parenthesis is open;
- with the message `"missing )"`, if a parenthesis is still open at the
  end of the text.

The text is read from left to right, so for a text with both mistakes the
first of the two messages is the right one.

The text may be long, and its parentheses may be nested many thousand
deep.

```python
def depth(text):
    """Return how deep the parentheses of the string text are nested.

    >>> depth("(+ 1 (* 2 3))")
    2
    >>> depth("7")
    0
    >>> depth("(+ 1 (* 2 3)")
    Traceback (most recent call last):
        ...
    ValueError: missing )
    >>> depth("(+ 1 2))")
    Traceback (most recent call last):
        ...
    ValueError: unexpected )
    """
    "*** YOUR CODE HERE ***"
```

---

## P05. Fix the Reader

*Fundamental · about 10 minutes · [`p05_fix_the_reader.py`](p05_fix_the_reader.py)*

`read_tokens(tokens)` is meant to work as the reader of the lecture does.
Its argument is a list of tokens, which are strings. The function takes
the tokens of one expression from the front of the list and returns the
expression: a token that is no parenthesis stands for itself, a string,
and the tokens from a `"("` to the `")"` that closes it give a tuple of
expressions. The tokens of the expression are removed from the list. The
tokens that come after the expression stay in it.

If the list does not begin with a whole expression, the function is meant
to raise a `ValueError`: with the message `"unexpected )"` if the
expression would have to begin with a `")"`, and with the message
`"unexpected end of input"` if the tokens end before the expression does.

The function below has two mistakes. The first shows in the tokens that
the function leaves in the list, and through them in the value of every
combination that has a combination among its parts. The second shows when
the tokens end too early. Try the function, find the two mistakes, and
correct them. Change as little as you can.

```python
def read_tokens(tokens):
    """Take the tokens of one expression from the front of the list tokens, and
    return the expression.

    >>> tokens = ["(", "+", "1", "2", ")", "x"]
    >>> read_tokens(tokens)
    ('+', '1', '2')
    >>> tokens
    ['x']
    >>> read_tokens(["(", "a", "(", "b", "c", ")", "d", ")"])
    ('a', ('b', 'c'), 'd')
    >>> read_tokens(["(", "a", "b"])
    Traceback (most recent call last):
        ...
    ValueError: unexpected end of input
    """
    if len(tokens) == 0:
        raise ValueError("unexpected end of input")
    token = tokens.pop(0)
    if token == ")":
        raise ValueError("unexpected )")
    if token != "(":
        return token
    parts = []
    while tokens[0] != ")":
        parts.append(read_tokens(tokens))
    return tuple(parts)
```

---

## P06. The Usual Notation

*Standard · about 14 minutes · [`p06_the_usual_notation.py`](p06_the_usual_notation.py)*

An expression of this problem is a number, or a tuple `(op, left, right)`
of an operator, which is one of the strings `"+"`, `"-"`, `"*"`, `"/"`,
and two operands, which are expressions.

Write `to_infix(e)`, which returns the expression `e` as a string in the
usual notation of arithmetic, with each operator between its operands. A
number is written as `str` writes it. A combination is written as its
left operand, a space, the operator, a space, and its right operand.

Parentheses are written only where the usual rules need them. An operand
gets parentheses around it if it is a combination, and one of these two
things is true:

- its operator is `+` or `-`, and the operator of the combination around
  it is `*` or `/`;
- it is the right operand, and its operator and the operator of the
  combination around it are both of `+` and `-`, or both of `*` and `/`.

Every other operand is written without parentheses. With these rules the
string means the same computation as the tuple: `10 - (4 - 1)` keeps its
parentheses, and `(10 - 4) - 1` is written as `10 - 4 - 1`.

```python
# Define your helper functions here.


def to_infix(e):
    """Return the expression e as a string in the usual notation.

    >>> to_infix(("+", 1, ("*", 2, 3)))
    '1 + 2 * 3'
    >>> to_infix(("*", ("+", 1, 2), 3))
    '(1 + 2) * 3'
    >>> to_infix(("-", 10, ("-", 4, 1)))
    '10 - (4 - 1)'
    >>> to_infix(("-", ("-", 10, 4), 1))
    '10 - 4 - 1'
    >>> to_infix(7)
    '7'
    """
    "*** YOUR CODE HERE ***"
```

---

## P07. Operators at the End

*Standard · about 12 minutes · [`p07_operators_at_the_end.py`](p07_operators_at_the_end.py)*

In *postfix notation* an operator stands after its two operands: `1 2 +`
means 1 + 2, and `1 2 3 * +` means 1 + 2 * 3. The notation needs no
parentheses, and no rule about which operator comes first.

Write `postfix(text)`, which returns the value of an expression in
postfix notation. The tokens of `text` are separated by spaces. A token
is one of the operators `+`, `-`, `*`, `/`, or an integer in a form that
`int` accepts.

The value is computed with a list of numbers, which is empty at the
beginning. The tokens are read from left to right.

- A number is put at the end of the list.
- An operator takes the last two numbers out of the list, is applied to
  them, and its result is put at the end of the list. The number that was
  the last one in the list is the right operand, so `7 2 -` is 5. The
  operators mean what they mean in Python: `/` is the division with `/`.

After the last token one number is left in the list. It is the value.

A mistake in the text is answered with a `ValueError`:

- with the message `"too few operands"`, if an operator finds fewer than
  two numbers in the list;
- with the message `"too many operands"`, if more than one number is left
  at the end;
- with the message `"no expression"`, if no number is left at the end,
  because the text has no token;
- for a token that is no operator and that `int` refuses, the `ValueError`
  of `int` is the right exception: do not handle it.

A division by zero is no mistake of the notation. The function does not
handle the `ZeroDivisionError` of Python either.

```python
from operator import add, sub, mul, truediv


def postfix(text):
    """Return the value of the expression in postfix notation that text shows.

    >>> postfix("1 2 +")
    3
    >>> postfix("1 2 3 * +")
    7
    >>> postfix("7 2 -")
    5
    >>> postfix("2 3 4 +")
    Traceback (most recent call last):
        ...
    ValueError: too many operands
    >>> postfix("2 +")
    Traceback (most recent call last):
        ...
    ValueError: too few operands
    """
    "*** YOUR CODE HERE ***"
```

---

## P08. Two Kinds of Brackets

*Standard · about 15 minutes · [`p08_two_kinds_of_brackets.py`](p08_two_kinds_of_brackets.py)*

A notation for nested data has two kinds of brackets: the parentheses
`( ... )` show a tuple, and the square brackets `[ ... ]` show a list.
Between a pair of brackets stand its parts, any number of them: atoms and
bracketed expressions. An atom is a token that is no bracket. It stands
for the integer `int(token)` if `int` accepts the token, and for the
token itself, a string, if not.

    (a [1 2] (b))    shows    ('a', [1, 2], ('b',))

Write `read_nested(text)`, which returns the value that the string `text`
shows. The file gives you `tokenize`, which cuts a text into its tokens.

The function raises a `ValueError` for a text that does not show exactly
one expression. The text is read from the left, and the first mistake
decides the message.

- The message is `"unexpected end of input"` if the text ends before the
  expression does. The text without tokens is such a text.
- The message is `"unexpected "` and a token after it, as in
  `"unexpected ]"`, for a token that cannot stand at its place. That is a
  closing bracket at a place where the expression or a part of it must
  begin, and so also a closing bracket of the wrong kind, as the `)` in
  `(a [1 2)`. And it is the first token that comes after the end of the
  expression, as the `b` in `(a) b`.

```python
def tokenize(text):
    """Return the list of the tokens of the string text: the four brackets, and
    the words between them. (Given.)

    >>> tokenize("(a [1 2](b))")
    ['(', 'a', '[', '1', '2', ']', '(', 'b', ')', ')']
    """
    for bracket in "()[]":
        text = text.replace(bracket, " " + bracket + " ")
    return text.split()


# Define your helper functions here.


def read_nested(text):
    """Return the value that the string text shows.

    >>> read_nested("(a [1 2] (b))")
    ('a', [1, 2], ('b',))
    >>> read_nested("[(1 2) [] ()]")
    [(1, 2), [], ()]
    >>> read_nested("42")
    42
    >>> read_nested("(a [1 2)")
    Traceback (most recent call last):
        ...
    ValueError: unexpected )
    >>> read_nested("[1 2")
    Traceback (most recent call last):
        ...
    ValueError: unexpected end of input
    """
    "*** YOUR CODE HERE ***"
```

---

## P09. A Calculator of Integers

*Standard · about 14 minutes · [`p09_a_calculator_of_integers.py`](p09_a_calculator_of_integers.py)*

An expression of this problem is an `int`, or a tuple `(op, left, right)`
of an operator and two operands. The operator is one of the strings
`"+"`, `"-"`, `"*"`, `"//"`, `"%"`, and it means what it means in Python.
The operands are expressions.

Define a class of exceptions `EvalError`, a subclass of `Exception`, for
the mistakes in an expression. Then write `int_eval(e)`, which returns
the value of the expression `e`, an integer.

If `e` is no expression, or if it has no value, `int_eval` raises an
`EvalError`. It looks for the mistakes in this order, and each mistake
has its message.

1. `e` is neither an `int` nor a tuple: `"not an expression"`.
2. `e` is a tuple, and its length is not 3: `"two operands needed"`.
3. The first item of the tuple is none of the five operators:
   `"unknown operator"`.
4. Now the two operands are evaluated, the left one first. A mistake in
   an operand is found here.
5. The operator is `//` or `%`, and the value of the right operand is 0:
   `"division by zero"`.

So no `ZeroDivisionError` leaves `int_eval`. For the person who uses the
calculator, a division by zero is one more mistake in the expression.

The tests do not use `True` or `False` as an expression.

```python
# Define the class EvalError here.


def int_eval(e):
    """Return the value of the expression e.

    >>> int_eval(("+", 1, ("*", 2, 3)))
    7
    >>> int_eval(("//", 17, ("%", 17, 5)))
    8
    >>> try:
    ...     print(int_eval(("//", 5, ("-", 2, 2))))
    ... except EvalError as problem:
    ...     print("EvalError:", problem)
    EvalError: division by zero
    >>> issubclass(EvalError, Exception)
    True
    """
    "*** YOUR CODE HERE ***"
```

---

## P10. Find and Fix: The Last Token

*Standard · about 15 minutes · [`p10_find_and_fix_the_last_token.py`](p10_find_and_fix_the_last_token.py)*

The reader of the lecture needs spaces between its tokens: it reads
`2+3` as one word. `tokens(text)` is supposed to do better. It reads the
text character by character and returns the list of its tokens. The text
is made of digits, of spaces, and of the characters `+`, `-`, `*`, `/`,
`(`, `)`. A row of digits gives one token, an `int`. Each of the other
six characters is a token of its own, a string. Spaces are no tokens,
and they are needed nowhere, but a space ends a number: `"1 2"` has two
tokens.

```python
def tokens(text):
    result = []
    number = ""
    for c in text:
        if c in "0123456789":
            number = number + c
        else:
            if number != "":
                result.append(int(number))
                number = ""
            if c != " ":
                result.append(c)
    return result
```

The function has a bug. Do two things.

1. Bind the name `counterexample` to a string of at most 8 characters,
   made of the characters above, for which `tokens` returns the wrong
   list. For many texts the function is right, so choose with care.
2. Write `fixed_tokens(text)`, which returns the correct list for every
   text of these characters.

**Restrictions**

- Do not import anything.

```python
counterexample = "(12+3)*4"


def fixed_tokens(text):
    """Return the list of the tokens of the string text.

    >>> fixed_tokens("12+(3*45)")
    [12, '+', '(', 3, '*', 45, ')']
    >>> fixed_tokens("  7 -  10 ")
    [7, '-', 10]
    >>> fixed_tokens("2*31")
    [2, '*', 31]
    """
    "*** YOUR CODE HERE ***"
```

---

## P11. Where Is the Mistake?

*Intermediate · about 18 minutes · [`p11_where_is_the_mistake.py`](p11_where_is_the_mistake.py)*

A message such as "unexpected )" says what is wrong with a text. A person
who has to correct the text also wants to know where. An exception is an
object, so it can carry that as an attribute.

Define a class of exceptions `BracketError`, a subclass of `Exception`.
`BracketError(message, position)` makes an exception `e` whose message is
`message`, so that `str(e)` returns it, and whose attribute `e.position`
is `position`. For that, give the class an `__init__` method that calls
`Exception.__init__(self, message)` and then binds the attribute.

Then write `check_brackets(text)`. The string `text` may have brackets of
three kinds among its characters: `( )`, `[ ]`, and `{ }`. All the other
characters do not matter. Each closing bracket must close the bracket
that was opened last and is still open, and that must be a bracket of its
own kind. If all the brackets of the text match in this way, the function
returns the number of pairs.

If not, it raises a `BracketError` for the first mistake, read from the
left:

- A closing bracket comes when no bracket is open, or when the bracket
  that was opened last and is still open is of another kind. The message
  is `"unexpected "` and the closing bracket, as in `"unexpected ]"`. The
  position is the index of that closing bracket in the text.
- The text ends, and a bracket is still open. The message is
  `"unclosed "` and the open bracket that is nearest to the end of the
  text, as in `"unclosed ("`. The position is the index of that bracket.

The text may be long, and its brackets may be nested many thousand deep.

```python
# Define the class BracketError here.


def check_brackets(text):
    """Return the number of pairs of brackets in the string text, if they match.

    >>> check_brackets("f(a[1], {b: (c)})")
    4
    >>> check_brackets("no brackets")
    0
    >>> try:
    ...     print(check_brackets("f(a[1)]"))
    ... except BracketError as e:
    ...     print(e, "at", e.position)
    unexpected ) at 5
    >>> try:
    ...     print(check_brackets("{ (a) [b"))
    ... except BracketError as e:
    ...     print(e, "at", e.position)
    unclosed [ at 6
    """
    "*** YOUR CODE HERE ***"
```

---

## P12. From Lisp to Postfix

*Intermediate · about 20 minutes · [`p12_from_lisp_to_postfix.py`](p12_from_lisp_to_postfix.py)*

A program that turns the programs of one language into programs of
another language is a *compiler*. Write a small one. Its source language
is the language of the calculator of the lecture, with expressions as
nested tuples. Its target is the postfix notation of problem 7, in which
every operator has exactly two operands and stands after them.

`to_postfix(e)` returns a string in postfix notation that has the value
of the expression `e`. The numbers of `e` are integers, the operators are
`+`, `-`, `*`, `/`, and an operator of the calculator takes any number of
operands. The table says what the function returns. In it, `A`, `B`, `C`
are the strings that `to_postfix` returns for the operands `a`, `b`, `c`.
The tokens of the result are separated by one space each.

| Expression | Result | Reason |
|---|---|---|
| a number `n` | `str(n)` | |
| `(+)` and `(*)` | `0` and `1` | the sum and the product of no numbers |
| `(+ a)` and `(* a)` | `A` | |
| `(+ a b c)` | `A B + C +` | from left to right, also for more operands |
| `(* a b c)` | `A B * C *` | the same |
| `(- a)` | `0 A -` | the negative of a |
| `(/ a)` | `1 A /` | 1 divided by a |
| `(- a b c)` | `A S -` | S is the result for `(+ b c)`: a minus the sum of the others |
| `(/ a b c)` | `A P /` | P is the result for `(* b c)`: a divided by their product |

The last two rows hold for any number of operands from two on. With two
operands, `(- a b)` gives `A B -`. In the tests, `-` and `/` have at
least one operand.

```python
def to_postfix(e):
    """Return a string in postfix notation that has the value of the expression e.

    >>> to_postfix(("+", 1, ("*", 2, 3)))
    '1 2 3 * +'
    >>> to_postfix(("*", ("+", 1, 2), ("-", 10, 4), 2))
    '1 2 + 10 4 - * 2 *'
    >>> to_postfix(("-", 10, 1, 2, 3))
    '10 1 2 + 3 + -'
    >>> to_postfix(("-", 5))
    '0 5 -'
    >>> to_postfix(("+",))
    '0'
    """
    "*** YOUR CODE HERE ***"
```

---

## P13. A Choice in the Calculator

*Intermediate · about 20 minutes · [`p13_a_choice_in_the_calculator.py`](p13_a_choice_in_the_calculator.py)*

The lecture ended with something that no operator of the calculator can
do: leave one of its operands alone. This problem gives the calculator a
rule of evaluation for that.

The file gives you the operators of a calculator: the class `CalcError`,
the dictionary `OPERATORS`, and `calc_apply(op, args)`. There are `+` and
`*` for any number of operands, `-` and `/` for two operands, and the
comparisons `<`, `>`, `=`, which take two operands and give 1 for true
and 0 for false.

Write `eval_if(e)`, which returns the value of the expression `e`.
Expressions are the nested tuples of the lecture. The rules are those of
`calc_eval`, and one new rule, the fourth:

1. A number is its own value.
2. A symbol has no value: a `CalcError`.
3. The empty combination `()` has no value: a `CalcError`.
4. A combination whose first part is the symbol `if` is a *choice*:
   `("if", test, yes, no)`. If it does not have exactly three parts after
   the `if`, that is a mistake: a `CalcError` with the message
   `"if needs three parts"`, raised before any part is evaluated.
   Otherwise the value of `test` is computed first. If it is not 0, the
   value of the choice is the value of `yes`, and `no` is not evaluated.
   If it is 0, the value of the choice is the value of `no`, and `yes` is
   not evaluated.
5. For every other combination, the operands are evaluated from left to
   right, and then `calc_apply` is called with the operator and the list
   of their values.

The expressions inside an expression are evaluated by `eval_if` as well,
so a choice may stand anywhere: as an operand, as the test of another
choice, or as one of its branches. A part that is not evaluated is not
looked at: a mistake in it is not found.

```python
class CalcError(Exception):
    """A mistake of the person who uses the calculator. (Given.)"""


def product(numbers):
    """Return the product of a list of numbers. (Given.)"""
    result = 1
    for x in numbers:
        result = result * x
    return result


def binary(name, function):
    """Return an operator that takes exactly two numbers, in a list. (Given.)"""
    def operator_function(numbers):
        if len(numbers) != 2:
            raise CalcError(name + " needs two arguments")
        return function(numbers[0], numbers[1])
    return operator_function


OPERATORS = {
    "+": sum,
    "*": product,
    "-": binary("-", lambda a, b: a - b),
    "/": binary("/", lambda a, b: a / b),
    "<": binary("<", lambda a, b: 1 if a < b else 0),
    ">": binary(">", lambda a, b: 1 if a > b else 0),
    "=": binary("=", lambda a, b: 1 if a == b else 0),
}


def calc_apply(op, args):
    """Apply the operator op to the list of numbers args, and return the result.
    (Given.)"""
    if not isinstance(op, str) or op not in OPERATORS:
        raise CalcError("unknown operator: " + str(op))
    return OPERATORS[op](args)


def eval_if(e):
    """Return the value of the expression e, in which a choice may stand.

    >>> eval_if(("+", 1, ("*", 2, 3)))
    7
    >>> eval_if(("if", ("<", 2, 3), ("+", 1, 1), ("*", 5, 5)))
    2
    >>> eval_if(("if", 0, ("/", 1, 0), 5))
    5
    >>> eval_if(("+", 1, ("if", (">", 2, 3), 10, 20)))
    21
    """
    "*** YOUR CODE HERE ***"
```

---

## P14. The Last Answer

*Intermediate · about 22 minutes · [`p14_the_last_answer.py`](p14_the_last_answer.py)*

Many calculators have a key for the last answer. Give the calculator of
the lecture such a key: the symbol `ans`.

The file gives you the calculator: `read(text)`, `calc_eval(e)`, and the
class `CalcError`. Leave them as they are.

Write `session(lines)`. `lines` is a list of strings: the lines that a
person types, one after the other. The function returns the list of the
answers of the calculator, one string for each line.

- If the line has a value, the answer is `str(value)`.
- If reading or evaluating the line raises a `CalcError` or a
  `ZeroDivisionError` `e`, the answer is `"Error: "` and `str(e)` after
  it.

In a line, the symbol `ans` stands for the value of the last line before
it that had a value. It may stand at every place where a number may
stand, at any depth, and more than once. A line that is answered with an
error changes nothing: `ans` keeps its value. Before the first line with
a value, `ans` is a symbol like every other symbol, and the calculator
says of it what it says of them: `ans has no value`.

`calc_eval` knows nothing about `ans`. So put the number in the place of
the symbol before the expression is evaluated.

Every call of `session` is a session of its own, which begins without a
last answer.

```python
class CalcError(Exception):
    """A mistake of the person who uses the calculator. (Given.)"""


def tokenize(text):
    """Return the list of the tokens of the string text. (Given.)"""
    spaced = text.replace("(", " ( ").replace(")", " ) ")
    return spaced.split()


def atom(token):
    """Return the number that token shows, or token itself if it shows none.
    (Given.)"""
    try:
        return int(token)
    except ValueError:
        try:
            return float(token)
        except ValueError:
            return token


def read_from(tokens):
    """Take the tokens of one expression from the front of the list, and return
    it. (Given.)"""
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


def read(text):
    """Return the expression that the string text shows. (Given.)

    >>> read("(+ 1 (* ans 3))")
    ('+', 1, ('*', 'ans', 3))
    """
    tokens = tokenize(text)
    expression = read_from(tokens)
    if len(tokens) > 0:
        raise CalcError("unexpected " + tokens[0])
    return expression


def product(numbers):
    """Return the product of a list of numbers. (Given.)"""
    result = 1
    for x in numbers:
        result = result * x
    return result


def subtract(numbers):
    """Return the first number minus the others, or the negative of the only
    one. (Given.)"""
    if len(numbers) == 0:
        raise CalcError("- needs at least one argument")
    if len(numbers) == 1:
        return -numbers[0]
    return numbers[0] - sum(numbers[1:])


def divide(numbers):
    """Return the first number divided by the others, or 1 divided by the only
    one. (Given.)"""
    if len(numbers) == 0:
        raise CalcError("/ needs at least one argument")
    if len(numbers) == 1:
        return 1 / numbers[0]
    return numbers[0] / product(numbers[1:])


OPERATORS = {"+": sum, "-": subtract, "*": product, "/": divide}


def calc_eval(e):
    """Return the value of the expression e of the calculator. (Given.)

    >>> calc_eval(("+", 1, ("*", 2, 3)))
    7
    """
    if isinstance(e, (int, float)):
        return e
    if isinstance(e, str):
        raise CalcError(f"{e} has no value")
    if len(e) == 0:
        raise CalcError("() has no operator")
    arguments = [calc_eval(operand) for operand in e[1:]]
    return calc_apply(e[0], arguments)


def calc_apply(op, args):
    """Apply the operator op to the list of numbers args. (Given.)"""
    if not isinstance(op, str) or op not in OPERATORS:
        raise CalcError("unknown operator: " + str(op))
    return OPERATORS[op](args)


# Define your helper functions here.


def session(lines):
    """Return the list of the answers of the calculator to the lines.

    >>> session(["(+ 1 2)", "(* ans ans)", "(- ans 1", "(+ ans 1)"])
    ['3', '9', 'Error: unexpected end of input', '10']
    >>> session(["(+ ans 1)", "5", "(/ ans 0)", "(/ ans 2)", "(* ans 2)"])
    ['Error: ans has no value', '5', 'Error: division by zero', '2.5', '5.0']
    """
    "*** YOUR CODE HERE ***"
```

---

## P15. Reading the Usual Notation

*Challenging · about 35 minutes · [`p15_reading_the_usual_notation.py`](p15_reading_the_usual_notation.py)*

`read` of the lecture reads the notation of Lisp, in which the
parentheses show the tree of an expression. In the usual notation of
arithmetic the tree has to be worked out from rules: `*` and `/` come
before `+` and `-`, and operators of the same strength are applied from
left to right.

Write `read_infix(text)`, which reads an expression in the usual notation
and returns it as an expression of the calculator of the lecture, in
nested tuples.

The text is made of digits, of spaces, and of the characters `+`, `-`,
`*`, `/`, `(`, `)`. A number is a row of digits. Spaces may stand between
the tokens, and they are needed nowhere: `2*(3+4)` and `2 * ( 3 + 4 )`
show the same expression.

The rules of the notation, from the weakest to the strongest:

    expression:   term,     then any number of times:   + term     or   - term
    term:         factor,   then any number of times:   * factor   or   / factor
    factor:       a number,   or   - factor,   or   ( expression )

What the function returns:

- A number gives an `int`.
- `a + b` gives the tuple `("+", A, B)`, where `A` and `B` are what `a`
  and `b` give. The same holds for `-`, `*`, and `/`. A row is built from
  the left: `a - b - c` gives `("-", ("-", A, B), C)`.
- A minus sign in front of a factor, as in `-5` and in `-(1 + 2)`, gives a
  tuple with one operand: `("-", F)`.
- Parentheses give no tuple of their own: `(7)` gives `7`.

A text that is no expression by these rules gets a `ValueError`, with a
message of your choice. Examples are `"1 +"`, `"(1 + 2"`, `"1 2"`,
`"2 * / 3"`, `")"`, the text without tokens, and every text with a
character that the notation does not have.

A text may be a row of a few thousand terms, so write each "any number
of times" as a loop. In the tests, parentheses are nested at most 50
deep.

A suggestion: write a tokenizer first, and then one function for each of
the three rules. Each of the three takes its tokens from the front of a
list, as `read_from` of the lecture does.

```python
# Define your helper functions here.


def read_infix(text):
    """Return the expression that the string text shows in the usual notation.

    >>> read_infix("1 + 2 * 3")
    ('+', 1, ('*', 2, 3))
    >>> read_infix("(1 + 2) * 3")
    ('*', ('+', 1, 2), 3)
    >>> read_infix("10 - 4 - 1")
    ('-', ('-', 10, 4), 1)
    >>> read_infix("-(2 + 3) * 4")
    ('*', ('-', ('+', 2, 3)), 4)
    >>> read_infix("2*-3")
    ('*', 2, ('-', 3))
    >>> read_infix("1 +")
    Traceback (most recent call last):
        ...
    ValueError: unexpected end of input
    """
    "*** YOUR CODE HERE ***"
```

---

## P16. A Calculator Without Recursion

*Challenging · about 35 minutes · [`p16_a_calculator_without_recursion.py`](p16_a_calculator_without_recursion.py)*

`read_from` and `calc_eval` call themselves for every part of an
expression. So the calculator of the lecture cannot work with an
expression that is nested a few thousand deep: Python runs out of frames.
An interpreter for a real language must not have such a limit.

Write `deep_value(text)`, which returns the value of the expression that
the string `text` shows in the notation of Lisp, and which uses no
recursion. The expressions are those of the calculator with three
operators:

- `(+ a b ...)` is the sum of the operands, and `(+)` is 0;
- `(* a b ...)` is the product of the operands, and `(*)` is 1;
- `(- a b ...)` is the first operand minus all the others, and with one
  operand, `(- a)`, it is the negative of `a`. It has at least one
  operand.

The numbers are integers in a form that `int` accepts. Every text of the
tests is a correct expression, so the function needs no error messages.

The idea is the one of problems 7 and 11: keep what is not finished in a
list that is used as a stack. Here these are the combinations that have
been opened and not closed. A `(` begins a new combination on top of the
stack. An operator or a number belongs to the combination on top. A `)`
finishes the combination on top: take it from the stack, compute its
value, and give the value to the combination below, as its next operand.

The expressions of the tests are nested up to 20,000 deep and have up to
60,000 tokens. Go through the tokens with a `for` statement.
`tokens.pop(0)` moves all the tokens that are left, at every call, and
for a long text that takes far more time than all the rest of the work.

**Restrictions**

- Do not use recursion; no function may call itself.

```python
# Define your helper functions here.


def deep_value(text):
    """Return the value of the expression that the string text shows.

    >>> deep_value("(+ 1 (* 2 3))")
    7
    >>> deep_value("(* (+ 1 2) (- 10 4) 2)")
    36
    >>> deep_value("(- 10 1 2 3)")
    4
    >>> deep_value("(+ 1 " * 3000 + "0" + ")" * 3000)
    3000
    """
    "*** YOUR CODE HERE ***"
```

---

## P17. Write the Tests: The Time of Day

*Standard · about 15 minutes · [`p17_write_the_tests_the_time_of_day.py`](p17_write_the_tests_the_time_of_day.py)*

A time of day is written as `hh:mm`: two digits for the hour, a colon, and
two digits for the minute, and nothing else. A digit is one of the
characters `0` to `9`. The hour is from 00 to 23, and the minute is from 00
to 59.

Somebody has written a function `parse_time(text)`. It takes a string. If
the string is a time of day, the function should return the number of
minutes since midnight, an integer: 450 for `"07:30"`. For every other
string it should raise a `ValueError`. You do not see this function, and
you do not write it. You write the tests that decide whether it is right.

One test is one call of the given function `expect`. The call
`expect("07:30", 450)` says: "for the text `07:30`, the right result is
450". A test can also expect the exception. The call
`expect("noon", "ValueError")` says: "for the text `noon`, the function
must raise a `ValueError`". Write your tests in the body of `my_tests`, at
most 10 of them.

The hidden tests try your tests on several versions of `parse_time`. All
of them are wrong. For at least one text, each of them does something that
a right function does not do: it returns another number, it returns a
value where it should raise a `ValueError`, it raises a `ValueError` for a
time of day, or it raises an exception of another class. Your tests
*catch* a wrong version if one of them asks for a text at which the
version is wrong. You earn points for every wrong version that your tests
catch.

So do not ask which texts are typical. Ask where somebody who writes this
function could make a mistake, and put your tests there.

- The first argument of `expect` is a string of at most 8 characters. The
  second is the right result for it: an integer, or the string
  `"ValueError"`; the class `ValueError` is taken for that string. A test
  that expects a wrong result catches nothing and costs points: it would
  reject a function that is right.
- Only your first 10 tests count. Of two tests for the same text, only the
  first counts.

```python
def expect(text, result):
    """Say that parse_time(text) should return result, or that it should
    raise a ValueError if result is the string "ValueError". (Given.)

    Here the function only displays the test. The hidden tests replace it
    by a function that collects your tests.

    >>> expect("07:30", 450)
    parse_time('07:30') should return 450
    >>> expect("noon", "ValueError")
    parse_time('noon') should raise a ValueError
    """
    if result == "ValueError" or result is ValueError:
        print(f"parse_time({text!r}) should raise a ValueError")
    else:
        print(f"parse_time({text!r}) should return {result}")


def my_tests():
    """Test parse_time: call expect once for each test, at most 10 times."""
    "*** YOUR CODE HERE ***"
```

---

## P18. Read and Judge: A Ratio in a Text

*Standard · about 15 minutes · [`p18_read_and_judge_a_ratio_in_a_text.py`](p18_read_and_judge_a_ratio_in_a_text.py)*

A *ratio* is a text with exactly one slash, such as `3/4`, in which `int`
accepts the part before the slash and the part after it, and in which the
number after the slash is not 0. The file below defines five functions,
`ratio_a` to `ratio_e`. Each of them takes a string and is supposed to do
this:

- if the string is a ratio, return the first number divided by the
  second, which is 0.75 for `"3/4"`;
- for every other string, raise a `ValueError` with the message
  `no ratio`.

Each of the five passes its two examples. But only some of them are right
for every string.

All five call `text.split("/")`, which cuts a text at every slash:
`"3/4".split("/")` is `["3", "4"]`, `"34".split("/")` is `["34"]`, and
`"3/4/5".split("/")` is `["3", "4", "5"]`.

Read the five functions and judge them. Below the functions, replace each
`"?"`:

- if the function is right for every string, by `None`;
- if it is not, by a string for which the function does not do what it is
  supposed to do: it returns another value, it returns a value where it
  should raise the `ValueError`, or it raises another exception.

`wrong_a` belongs to `ratio_a`, `wrong_b` to `ratio_b`, and so on. Do not
change the five functions.

Decide by reading first. For every operation that can fail, ask which
exception it raises, and whether a clause of the `try` statement around it
handles an exception of that class. Then you may call the functions at the
prompt, to test what you think.

Your string has at most 10 characters. A string for which the function is
wrong, but which is not one of the shortest such strings, earns a part of
the points.

```python
def ratio_a(text):
    """Return the value of the ratio that the string text shows.

    >>> ratio_a("3/4")
    0.75
    >>> ratio_a("x/4")
    Traceback (most recent call last):
        ...
    ValueError: no ratio
    """
    parts = text.split("/")
    if len(parts) != 2:
        raise ValueError("no ratio")
    try:
        return int(parts[0]) / int(parts[1])
    except (ValueError, ZeroDivisionError):
        raise ValueError("no ratio")


def ratio_b(text):
    """Return the value of the ratio that the string text shows.

    >>> ratio_b("3/4")
    0.75
    >>> ratio_b("x/4")
    Traceback (most recent call last):
        ...
    ValueError: no ratio
    """
    try:
        top, bottom = text.split("/")
        top, bottom = int(top), int(bottom)
    except ValueError:
        raise ValueError("no ratio")
    return top / bottom


def ratio_c(text):
    """Return the value of the ratio that the string text shows.

    >>> ratio_c("3/4")
    0.75
    >>> ratio_c("x/4")
    Traceback (most recent call last):
        ...
    ValueError: no ratio
    """
    parts = text.split("/")
    try:
        return int(parts[0]) / int(parts[1])
    except (ValueError, IndexError, ZeroDivisionError):
        raise ValueError("no ratio")


def ratio_d(text):
    """Return the value of the ratio that the string text shows.

    >>> ratio_d("3/4")
    0.75
    >>> ratio_d("x/4")
    Traceback (most recent call last):
        ...
    ValueError: no ratio
    """
    try:
        top, bottom = text.split("/")
        return int(top) / int(bottom)
    except (ValueError, ZeroDivisionError):
        raise ValueError("no ratio")


def ratio_e(text):
    """Return the value of the ratio that the string text shows.

    >>> ratio_e("3/4")
    0.75
    >>> ratio_e("x/4")
    Traceback (most recent call last):
        ...
    ValueError: no ratio
    """
    parts = text.split("/")
    try:
        top, bottom = int(parts[0]), int(parts[1])
    except ValueError:
        raise ValueError("no ratio")
    if len(parts) > 2 or bottom == 0:
        raise ValueError("no ratio")
    return top / bottom


wrong_a = "?"
wrong_b = "?"
wrong_c = "?"
wrong_d = "?"
wrong_e = "?"
```

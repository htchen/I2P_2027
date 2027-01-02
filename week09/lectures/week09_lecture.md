# Week 9 Lecture Notes — Symbolic Computation

> Part III · Abstraction with Data · Reading: *SICP* 2.3; *Composing
> Programs* 2.2 (Strings); for quotation in Scheme, *Composing Programs*,
> second edition, 3.2.4

---

## Student route

- **Core:** tell a name from a symbol; store a formula as a nested tuple
  and write functions on it with one case for each kind of expression;
  write `deriv` with predicates, selectors, and constructors, and improve
  its results by changing the constructors alone; store a set as a list in
  two ways and compare the costs; decode and encode with a Huffman tree.
- **Practice:** work through the [Week 9 practice problems](../practice/README.md).
  Their four levels are those of an examination: problems 1–5 are
  Fundamental, like its Problem 1; problems 6–10 are Standard, like
  Problem 2; problems 11–14 are Intermediate, like Problem 3; and
  problems 15–16 are Challenging, like Problem 4. The minimum is
  problems 1–10. But Problems 3 and 4 of an examination carry 6 of its 10
  points, so go on to problems 11–16 when you can. Problems 17 and 18 do not
  ask for a function from a specification. In problem 17 you write the tests
  that tell a right function from wrong ones (Standard). In problem 18 you
  read a function that does not say what it computes, and you write it again
  in another way (Intermediate). The [examples](../examples/) are complete
  programs that you can run and change.
- **Review:** solve two earlier problems again, without looking at your old
  solutions:
  [Above the Barrier](../../week06/practice/README.md#p03-above-the-barrier)
  (Week 6, problem 3: operations written with a constructor and selectors
  only) and
  [Ends and Middle](../../week07/practice/README.md#p02-ends-and-middle)
  (Week 7, problem 2: indices and slices). On the website, **Start over**
  gives the empty starter back.
- **Supporting ideas:** the type of `True`, tuples with one item, the code
  of the characters, and the reason why Huffman's method finds a best code
  are good to have seen. The method matters more: say what the kinds of
  data are, give each kind a predicate and selectors, and write one case
  for each kind.
- **Lisp connection:** boxes marked *Lisp connection* show quotation and
  the Scheme procedures of SICP section 2.3, from which this lecture is
  taken. They are not examined.

**Examinations.** Exam 6 takes place this week. It covers Week 8: tree
recursion and trees. The material of this lecture is examined in Exam 7,
in Week 10.

---

## Learning objectives

By the end of this lecture, you should be able to:

1. Say what the name `x` and the symbol `"x"` mean to Python, and use
   strings as symbols.
2. Ask for the type of a value with `isinstance`.
3. Store an algebraic expression as a nested tuple, and write a recursive
   function on it with one case for numbers, one for variables, and one for
   compound expressions.
4. Evaluate an expression with an association list that holds the values
   of its variables.
5. Write `deriv` in terms of predicates, selectors, and constructors,
   simplify its results by changing the constructors alone, and change the
   representation of expressions without changing `deriv`.
6. Store a set as an unordered list and as an ordered list, and compare
   the number of steps that the operations take.
7. Decode a string of bits with a Huffman tree, encode a message, and
   build the tree from the counts of the symbols.

---

## Three-hour plan

| Hour | Main question | In-class production |
|------|---------------|---------------------|
| 1 | How does a program compute with names instead of numbers? | Store formulas as data, then evaluate, print, and rewrite them |
| 2 | How does a program differentiate a formula? | Write `deriv`, improve its results, and change the representation below it |
| 3 | What does the choice of a representation cost? | Write set operations on two representations, and decode and encode with a Huffman tree |

As before, each hour has short **Try it now** exercises. Predict on paper
first, then run the code. Open **Reveal solution** only after an attempt.

---

## Hour 1 — Symbols and expressions

### 1. Names and symbols

```python
>>> x = 5
>>> x
5
>>> "x"
'x'
>>> x + 1
6
>>> "x" + "1"
'x1'
```

The second and the third line of input look almost the same, and they mean
different things. `x` is a **name**. Python evaluates it: it looks the name
up in the current environment and finds 5. `"x"` is a string. Python looks
nothing up: the value of the expression `"x"` is the string itself.

People make the same difference when they speak.

```text
Say your name aloud.          "Ada."
Say "your name" aloud.        "Your name."
```

The quotation marks change what is asked for: not the thing that the words
stand for, but the words themselves. This is **quotation**, and Python's
quotation marks do exactly this to a name.

In Week 7 a string was text for people, a sequence of characters that a
program takes apart and puts together. This week a string has a second
use. A **symbol** is a value that stands for a name and nothing more. A
program does not look at the characters of a symbol. It asks only one
question: are these two the same symbol?

```python
>>> "x" == "x"
True
>>> "x" == "y"
False
>>> fruit = ["apple", "pear", "plum"]
>>> "pear" in fruit
True
>>> "peach" in fruit
False
```

Why should a program compute with names? Until now our data were numbers,
alone or in pairs, lists, and trees. But much of what people do with a
computer is not arithmetic. A formula such as `x * y + 3` consists of
names and operators. So does a sentence, and so does a program. Data of
this kind is **symbolic data**, and computing with it is **symbolic
computation**. This week's programs take a formula and return its value,
or another formula: its derivative.

A program that meets numbers and symbols in the same data must tell them
apart.

```python
>>> isinstance("x", str)
True
>>> isinstance(5, str)
False
>>> isinstance(5, int)
True
>>> isinstance(2.5, int)
False
>>> isinstance(2.5, (int, float))
True
>>> isinstance(("+", "x", 3), tuple)
True
```

> **`isinstance(value, type)`** returns `True` if the value is of the given
> type, and `False` otherwise. `int`, `float`, `str`, `list`, and `tuple`
> are the names of the types that you know. If the second argument is a
> tuple of types, one of them is enough: `(int, float)` asks "is it a
> number?".

You have used these names as functions: `str(2027)` makes a string, and
`int("7")` makes an integer. The name of a type does both jobs. As a
function it makes a value of the type, and `isinstance` uses it to ask
whether a value has the type.

```python
def is_number(v):
    """Return True if the value v is a number."""
    return isinstance(v, (int, float))

def count_symbols(items):
    """Return how many items of the list items are symbols."""
    return len([v for v in items if isinstance(v, str)])
```

```python
>>> is_number(2.5)
True
>>> is_number("2.5")
False
>>> count_symbols(["x", 3, "y", 4.5, "x"])
3
```

> **Supporting.** `isinstance(True, int)` is `True`. Python counts its two
> truth values among the integers, and `True == 1`. The data of this week
> holds no truth values, so `is_number` does what its name says.

> **Lisp connection.** In Scheme a symbol is a type of its own, and a
> single quotation mark in front of a name makes one. `'a` is short for
> `(quote a)`.
>
> ```scheme
> (define a 1)
> (define b 2)
> (list a b)       ; (1 2)
> (list 'a 'b)     ; (a b)
> (list 'a b)      ; (a 2)
> (eq? 'pear 'pear)                    ; #t
> (memq 'pear '(apple pear plum))      ; (pear plum)
> (memq 'peach '(apple pear plum))     ; #f
> ```
>
> A quoted list, `'(apple pear plum)`, is a list of symbols: the one mark
> quotes everything inside. `eq?` asks whether two symbols are the same.
> `memq` looks for a symbol in a list and returns the rest of the list
> from that symbol on, or false. Python has no type for symbols. A string
> does the work, `==` is `eq?`, and `in` answers the question of `memq`.

#### Try it now [Core live] — name or symbol? (4 minutes)

Predict each value.

<details>
<summary>Reveal solution</summary>

```python
>>> a = 3
>>> b = "a"
>>> [a, b, "b"]
[3, 'a', 'b']
>>> b == "a"
True
>>> a == "a"
False
>>> isinstance(b, str)
True
>>> b + "b"
'ab'
>>> isinstance([a], (int, float))
False
```

`a` is a name for 3, and `b` is a name for the symbol `"a"`. In the list,
the first two items are the values of two names, and the third is a symbol
that was written down directly. The number 3 is not equal to any string.
`[a]` is a list that holds a number, and a list is not a number.

</details>

### 2. Expressions as data

```python
>>> x, y = 5, 2
>>> x * y + 3
13
```

Python has evaluated the formula, and the formula is gone: 13 does not say
where it came from. To compute *with* a formula, a program must keep the
formula itself as a value. Quotation does that. One could quote the whole
text, `"x * y + 3"`, but a string is flat. A program that wants the
operator, or the left operand, would have to read the text character by
character. (Week 14 does that.) The expression trees of Week 1 show a
better way. A formula has parts, and its parts have parts:

```text
        +
      /   \
     *     3
    / \
   x   y
```

<!-- figure: eval
setup: from operator import add, mul
setup: x, y = 5, 2
expr: add(mul(x, y), 3)
-->

Store this tree as a nested tuple, with the operator in front of its
operands:

```python
>>> e = ("+", ("*", "x", "y"), 3)
>>> e[0]
'+'
>>> e[1]
('*', 'x', 'y')
>>> e[2]
3
>>> e[1][2]
'y'
```

Nothing is evaluated here. `"x"` and `"+"` are symbols, and the tuple is a
value like any other: it can be bound to a name, passed to a function, and
returned. From now on an **expression** is one of three kinds of value.

> - A **number**, such as `3` or `2.5`.
> - A **variable**: a symbol such as `"x"`.
> - A **compound expression**: a tuple whose first item is an
>   **operator**, a symbol such as `"+"`, and whose other items are the
>   **operands**. Every operand is an expression.

The third line uses the word that is being defined. Expressions are a
recursive data type, as the trees of Week 8 are, and a function on an
expression will be a recursive function.

As always, a data type gets functions of its own: predicates that tell the
kinds apart, a constructor, and selectors.

```python
def is_variable(e):
    """Return True if the expression e is a variable."""
    return isinstance(e, str)

def is_compound(e):
    """Return True if the expression e is a compound expression."""
    return isinstance(e, tuple)

def compound(op, *args):
    """Return the compound expression with the operator op and the operands args."""
    return (op,) + args

def operator(e):
    """Return the operator of the compound expression e."""
    return e[0]

def operands(e):
    """Return the tuple of the operands of the compound expression e."""
    return e[1:]
```

```python
>>> compound("+", compound("*", "x", "y"), 3)
('+', ('*', 'x', 'y'), 3)
>>> operator(e)
'+'
>>> operands(e)
(('*', 'x', 'y'), 3)
>>> is_variable("x"), is_variable(e), is_compound(e), is_number(3)
(True, False, True, True)
```

The parameter `*args` is new. A parameter with a star collects all the
arguments that are left in a tuple, so `compound` takes one operator and
any number of operands, as `llist` takes any number of items (Week 7).
`(op,)` is a tuple with one item. The comma makes it a tuple: `(op)`
without a comma is only `op` in parentheses.

Here is the first function on expressions. It returns the numbers and the
variables of an expression, from left to right.

```python
def atoms(e):
    """Return the list of the numbers and the variables of the expression e.

    >>> atoms(("+", ("*", "x", "y"), 3))
    ['x', 'y', 3]
    """
    if is_number(e) or is_variable(e):
        return [e]
    result = []
    for part in operands(e):
        result = result + atoms(part)
    return result
```

```python
>>> atoms(e)
['x', 'y', 3]
>>> atoms(("*", ("+", "x", 1), ("+", "x", ("*", 2, "y"))))
['x', 1, 'x', 2, 'y']
>>> atoms(7)
[7]
```

This is `leaves` of Week 8 in new clothes. A number and a variable are the
leaves of the tree, and a compound expression sends the function to its
operands. Notice that the loop walks through `operands(e)` and not through
`e`. The operator is a symbol too, and a loop over the whole tuple would
hand `"+"` to `atoms` as if it were a variable.

> **Lisp connection.** The tuple `("+", ("*", "x", "y"), 3)` is the Scheme
> expression `(+ (* x y) 3)`, item for item. In Lisp this is no
> coincidence. A program is written as lists, and a list is data, so a
> quotation mark is all that is needed to turn a piece of program into a
> value:
>
> ```scheme
> (+ (* 5 2) 3)        ; 13
> '(+ (* 5 2) 3)       ; the list (+ (* 5 2) 3)
> (car '(+ (* 5 2) 3)) ; the symbol +
> ```
>
> Notation with the operator in front is called **prefix notation**. Our
> tuples are Lisp expressions with commas and quotation marks added.

#### Try it now [Core live] — an expression in the notation of Lisp (6 minutes)

Write `to_lisp(e)`, which returns the expression `e` as a string in the
notation of Lisp: a compound expression is in parentheses, and its
operator and operands are separated by one space. `" ".join(parts)` joins
a list of strings with spaces between them.

<details>
<summary>Reveal solution</summary>

```python
def to_lisp(e):
    """Return the expression e as a string in the notation of Lisp.

    >>> to_lisp(("+", ("*", "x", "y"), 3))
    '(+ (* x y) 3)'
    >>> to_lisp("x")
    'x'
    >>> to_lisp(("*", 2.5, ("-", "a", "b")))
    '(* 2.5 (- a b))'
    """
    if is_number(e) or is_variable(e):
        return str(e)
    parts = [operator(e)] + [to_lisp(part) for part in operands(e)]
    return "(" + " ".join(parts) + ")"
```

A number becomes its text, and a variable is its own text: `str("x")` is
`"x"`. For a compound expression, the recursive calls return the texts of
the operands, and the operator, which is a string already, goes in front.

</details>

### 3. The value of an expression

The expression `("+", ("*", "x", "y"), 3)` has no value by itself. It has a
value once `x` and `y` have values. So a function that evaluates an
expression needs a second argument: a table that says which value each
variable has. The simplest table is a list of pairs, a name with its
value. Such a list is called an **association list**.

```python
def lookup(key, table):
    """Return the value that the association list table gives for key.

    If no pair of the table has the key, return None.
    """
    for k, value in table:
        if k == key:
            return value
    return None
```

```python
>>> env = [("x", 5), ("y", 2)]
>>> lookup("y", env)
2
>>> lookup("x", env)
5
>>> print(lookup("z", env))
None
```

The `for` statement unpacks each pair into two names, as in Week 7. The
table is named `env`, for *environment*: it does for our expressions what
a frame of an environment diagram does for Python, which is to bind names
to values.

An operator needs a meaning as well. A second association list gives each
operator symbol a function.

```python
from operator import add, sub, mul, truediv

OPERATORS = [("+", add), ("-", sub), ("*", mul), ("/", truediv)]
```

Now the evaluator can be written. It has one case for each kind of
expression.

```python
def evaluate(e, env):
    """Return the value of the expression e.

    The association list env gives the values of the variables of e.

    >>> evaluate(("+", ("*", "x", "y"), 3), [("x", 5), ("y", 2)])
    13
    """
    if is_number(e):
        return e
    if is_variable(e):
        return lookup(e, env)
    function = lookup(operator(e), OPERATORS)
    arguments = [evaluate(part, env) for part in operands(e)]
    return function(*arguments)
```

```python
>>> evaluate(e, env)
13
>>> evaluate(e, [("x", 1), ("y", 1)])
4
>>> evaluate(("/", ("-", "x", 1), 8), env)
0.5
>>> evaluate(7, env)
7
```

The last line of `evaluate` has a star too, and here it stands in a
call. It does the opposite of the star in a parameter list: it takes the
list `arguments` apart, and its items become the arguments of the call.
So `function(*[5, 2])` is the call `function(5, 2)`.

Read the three cases again, slowly.

- The value of a number is the number.
- The value of a variable is what the environment binds it to.
- To evaluate a compound expression, look up the operator, evaluate the
  operands, and apply the function to the values.

These are the evaluation rules of Week 1. Then they were sentences that
described what Python does with a call expression such as
`add(mul(x, y), 3)`. Now they are a program of eight lines, and the
expressions that it evaluates are our own data. A program that evaluates
expressions is called an **interpreter**. This one is very small, and
Weeks 14 and 15 build a full one, but its shape will not change: one case
for each kind of expression, and a recursive call for the parts.

The calls of `evaluate` form a tree, and it is the tree of the expression.

<!-- figure: trace
view: tree
setup: from operator import add, sub, mul, truediv
function: is_number
function: is_variable
function: operator
function: operands
function: lookup
function: evaluate
given: is_number, is_variable, operator, operands, lookup
program:
    OPERATORS = [("+", add), ("-", sub), ("*", mul), ("/", truediv)]
    env = [("x", 5), ("y", 2)]
run: print(evaluate(("+", ("*", "x", "y"), 3), env))
run: print(evaluate(("*", ("-", "x", 1), ("+", "y", 1)), env))
-->

A new operator needs no new case. It needs a new row in the table, and the
function may take any number of arguments.

```python
>>> from math import sqrt
>>> OPERATORS = OPERATORS + [("sqrt", sqrt), ("max", max)]
>>> evaluate(("sqrt", ("+", ("*", "x", "x"), ("*", "y", "y"))), [("x", 3), ("y", 4)])
5.0
>>> evaluate(("max", "x", "y", 4), env)
5
```

If the environment has no value for a variable, `lookup` returns `None`,
and the arithmetic that follows stops with an error. Every variable of the
expression must be in the table.

### 4. Functions that return expressions

`atoms` returns a list, `to_lisp` a string, and `evaluate` a number. A
function can also take an expression and return an *expression*. This is
where symbolic computation begins. To substitute is to put an expression in
the place of a variable: in `x * y + 3`, put `a + 1` in the place of `x`,
and the result is `(a + 1) * y + 3`.

```python
def substitute(e, name, value):
    """Return the expression e with value in the place of the variable name.

    >>> substitute(("+", ("*", "x", "y"), 3), "x", ("+", "a", 1))
    ('+', ('*', ('+', 'a', 1), 'y'), 3)
    """
    if is_number(e):
        return e
    if is_variable(e):
        return value if e == name else e
    parts = [substitute(part, name, value) for part in operands(e)]
    return compound(operator(e), *parts)
```

```python
>>> substitute(e, "x", ("+", "a", 1))
('+', ('*', ('+', 'a', 1), 'y'), 3)
>>> substitute(e, "y", 10)
('+', ('*', 'x', 10), 3)
>>> substitute(e, "z", 10)
('+', ('*', 'x', 'y'), 3)
>>> e
('+', ('*', 'x', 'y'), 3)
```

The function has the three cases of `evaluate`. A number stays as it is. A
variable is replaced if it is the one that is looked for. A compound
expression is built again with `compound`, from the same operator and the
new operands. Nothing is changed in place: the last line shows that `e` is
what it was.

Substitution and evaluation are relatives. If every variable is replaced
by a number, what is left can be evaluated without an environment:

```python
>>> numbers_only = substitute(substitute(e, "x", 5), "y", 2)
>>> numbers_only
('+', ('*', 5, 2), 3)
>>> evaluate(numbers_only, [])
13
```

#### Try it now [Core live] — the usual notation (7 minutes)

People write the operator between the operands: `((x * y) + 3)`. Write
`to_infix(e)`, which returns the expression `e` as a string in this
notation. Every compound expression of `e` has two operands. Put
parentheses around every compound expression, and one space on each side
of the operator.

<details>
<summary>Reveal solution</summary>

```python
def to_infix(e):
    """Return the expression e as a string with the operators in the middle.

    >>> to_infix(("+", ("*", "x", "y"), 3))
    '((x * y) + 3)'
    >>> to_infix(("*", ("+", "a", 1), ("-", "b", 2.5)))
    '((a + 1) * (b - 2.5))'
    >>> to_infix("x")
    'x'
    """
    if is_number(e) or is_variable(e):
        return str(e)
    left, right = operands(e)
    return f"({to_infix(left)} {operator(e)} {to_infix(right)})"
```

Unpacking takes the two operands apart, and an f-string puts the three
texts together. The parentheses around every compound expression are more
than people would write, but they are never wrong. Leaving out the ones
that are not needed is a practice problem.

</details>

---

## Hour 2 — Symbolic differentiation

### 5. The rules, written with wishful thinking

Week 5 had a function `deriv(g)` that took a *function* and returned a
function whose values are close to the derivative: numbers in, numbers out.
A student of calculus does something else. From the formula x² + 4x the
student gets the formula 2x + 4, and no number is computed on the way. The
work is done on symbols, by a few rules:

```text
dc/dx = 0                               c is a number, or a variable other than x
dx/dx = 1
d(u + v)/dx = du/dx + dv/dx
d(u * v)/dx = u * dv/dx + du/dx * v
```

The last two rules are recursive. The derivative of a sum is built from the
derivatives of its two terms, and the terms are smaller expressions. A
recursive function on expressions can follow the rules word for word.

Do not think about tuples yet. Week 6 called this **wishful thinking**:
suppose that someone has already written the functions for sums and
products that we would like to have.

| Function | What it does |
|----------|--------------|
| `is_sum(e)` | is the expression `e` a sum? |
| `addend(e)`, `augend(e)` | the first and the second term of the sum `e` |
| `make_sum(a, b)` | the sum of the expressions `a` and `b` |
| `is_product(e)` | is the expression `e` a product? |
| `multiplier(e)`, `multiplicand(e)` | the first and the second factor of the product `e` |
| `make_product(a, b)` | the product of the expressions `a` and `b` |

(*Addend* and *augend*, *multiplier* and *multiplicand* are the old words
of arithmetic for the two parts of a sum and of a product.) With these
functions, the four rules become a program:

```python
def error(message):
    """Stop the program with the given message."""
    assert False, message

def deriv(e, var):
    """Return the derivative of the expression e with respect to the variable var."""
    if is_number(e):
        return 0
    if is_variable(e):
        return 1 if e == var else 0
    if is_sum(e):
        return make_sum(deriv(addend(e), var), deriv(augend(e), var))
    if is_product(e):
        return make_sum(
            make_product(multiplier(e), deriv(multiplicand(e), var)),
            make_product(deriv(multiplier(e), var), multiplicand(e)))
    return error(f"deriv has no rule for {e}")
```

Compare the function with the rules, line by line. `deriv` does not know
how an expression is stored. It asks what kind of expression it has, takes
the parts with selectors, and builds the answer with constructors.

The last line is for an expression of a kind that no rule covers. An
`assert` statement whose condition is `False` always stops the program, so
`error` never returns. Week 14 shows the proper way to report an error;
until then this small function does the work.

### 6. Sums and products as data

Now the wish must be granted. Hour 1 already has the tools: a sum is a
compound expression whose operator is `"+"`.

```python
def is_sum(e):
    """Return True if the expression e is a sum."""
    return is_compound(e) and operator(e) == "+"

def addend(e):
    """Return the first term of the sum e."""
    return operands(e)[0]

def augend(e):
    """Return the second term of the sum e."""
    return operands(e)[1]

def make_sum(a, b):
    """Return the sum of the expressions a and b."""
    return compound("+", a, b)

def is_product(e):
    """Return True if the expression e is a product."""
    return is_compound(e) and operator(e) == "*"

def multiplier(e):
    """Return the first factor of the product e."""
    return operands(e)[0]

def multiplicand(e):
    """Return the second factor of the product e."""
    return operands(e)[1]

def make_product(a, b):
    """Return the product of the expressions a and b."""
    return compound("*", a, b)
```

```python
>>> deriv(("+", "x", 3), "x")
('+', 1, 0)
>>> deriv(("*", "x", "y"), "x")
('+', ('*', 'x', 0), ('*', 1, 'y'))
>>> deriv(("*", "x", "y"), "y")
('+', ('*', 'x', 1), ('*', 0, 'y'))
```

The program differentiates. The figure shows how: a call of `deriv` is
replaced by the constructor calls of its rule, and the recursive calls
inside them are replaced in turn.

<!-- figure: eval
function: is_number
function: is_variable
function: is_compound
function: compound
function: operator
function: operands
function: is_sum
function: addend
function: augend
function: make_sum
function: is_product
function: multiplier
function: multiplicand
function: make_product
function: error
function: deriv
given: is_number, is_variable, is_compound, compound, operator, operands
given: is_sum, addend, augend, is_product, multiplier, multiplicand
expand: yes
expr: deriv(("+", "x", 3), "x")
expr: deriv(("*", "x", "y"), "x")
-->

The program now has three layers, and each layer uses only the names of
the layer below it.

```text
   deriv    evaluate    substitute    atoms         programs on expressions
 ---------------------------------------------------------------------------
   is_sum   addend   augend   make_sum              sums and products
   is_product   multiplier   multiplicand   make_product
 ---------------------------------------------------------------------------
   is_number   is_variable   is_compound            expressions
   compound    operator    operands
 ---------------------------------------------------------------------------
   numbers, strings, and tuples                     Python
```

The answers are right, and they are ugly. `('+', 1, 0)` is 1, and
x · 0 + 1 · y is y. A larger example shows the problem at full size. It is
easier to read through `to_infix` of Hour 1:

```python
>>> big = ("*", ("*", "x", "y"), ("+", "x", 3))
>>> to_infix(big)
'((x * y) * (x + 3))'
>>> to_infix(deriv(big, "x"))
'(((x * y) * (1 + 0)) + (((x * 0) + (1 * y)) * (x + 3)))'
```

#### Try it now [Core live] — apply the rules by hand (5 minutes)

Predict each value. The constructors do not simplify yet, so every rule
leaves its trace in the answer.

<details>
<summary>Reveal solution</summary>

```python
>>> deriv(("+", "x", "x"), "x")
('+', 1, 1)
>>> deriv(("*", 3, "x"), "x")
('+', ('*', 3, 1), ('*', 0, 'x'))
>>> deriv(("*", "y", "y"), "x")
('+', ('*', 'y', 0), ('*', 0, 'y'))
>>> deriv(("+", ("*", 2, "x"), "y"), "y")
('+', ('+', ('*', 2, 0), ('*', 0, 'x')), 1)
>>> deriv(5, "x")
0
```

A sum gives a sum of two derivatives, and a product gives a sum of two
products. In the third line `y` is not the variable of the differentiation,
so both derivatives are 0. In the fourth line the variable is `y`, and the
product `2 * x` is differentiated all the same, by the product rule: the
rules are applied without any thought about what the result will be.

</details>

### 7. Simplifying in the constructors

Week 6 had the same trouble. `add_rat` returned 6/8 where 3/4 was wanted,
and the cure was not in `add_rat`: the constructor `make_rat` learned to
reduce its result. Do the same here. A sum is built in one place only, in
`make_sum`, so this is where a little algebra belongs.

```python
def make_sum(a, b):
    """Return the sum of the expressions a and b, in a simple form.

    >>> make_sum("x", 0)
    'x'
    >>> make_sum(2, 3)
    5
    >>> make_sum("x", 3)
    ('+', 'x', 3)
    """
    if a == 0:
        return b
    if b == 0:
        return a
    if is_number(a) and is_number(b):
        return a + b
    return compound("+", a, b)
```

The constructor may now return something that is not a sum at all: one of
its arguments, or a number. That is allowed. Its contract is to return an
expression that *means* the sum of `a` and `b`.

#### Try it now [Core live] — a product in a simple form (6 minutes)

Write the new `make_product(a, b)`. Anything times 0 is 0. Anything times 1
is itself. The product of two numbers is a number. In every other case the
result is the compound expression.

<details>
<summary>Reveal solution</summary>

```python
def make_product(a, b):
    """Return the product of the expressions a and b, in a simple form.

    >>> make_product("x", 0)
    0
    >>> make_product(1, ("+", "x", 3))
    ('+', 'x', 3)
    >>> make_product(2, 3)
    6
    >>> make_product("x", "y")
    ('*', 'x', 'y')
    """
    if a == 0 or b == 0:
        return 0
    if a == 1:
        return b
    if b == 1:
        return a
    if is_number(a) and is_number(b):
        return a * b
    return compound("*", a, b)
```

```python
>>> deriv(("*", "x", "y"), "x")
'y'
>>> deriv(("*", 3, "x"), "x")
3
```

The comparisons with `==` are safe for every kind of expression: a tuple
or a string is simply not equal to 0. The test for 0 comes first, because
0 times 1 must be 0 and not what the other cases would make of it.

</details>

```python
>>> deriv(("+", "x", 3), "x")
1
>>> deriv(("*", "x", "y"), "x")
'y'
>>> deriv(big, "x")
('+', ('*', 'x', 'y'), ('*', 'y', ('+', 'x', 3)))
>>> to_infix(deriv(big, "x"))
'((x * y) + (y * (x + 3)))'
```

`deriv` has not been touched. When it calls `make_sum`, Python looks the
name up at that moment and finds the new function. This is what the
barrier is for: the rules of differentiation are in one place, the algebra
of sums and products is in another, and each can be improved alone.

<!-- figure: eval
function: is_number
function: is_variable
function: is_compound
function: compound
function: operator
function: operands
function: is_sum
function: addend
function: augend
function: make_sum
function: is_product
function: multiplier
function: multiplicand
function: make_product
function: error
function: deriv
given: is_number, is_variable, is_compound, compound, operator, operands
given: is_sum, addend, augend, is_product, multiplier, multiplicand
expand: yes
expr: deriv(("*", "x", "y"), "x")
expr: deriv(("+", ("*", 3, "x"), "y"), "x")
-->

The last answer is still not what a person would write: x · y + y · (x + 3)
is also 2xy + 3y. But which of the two is simpler? That depends on what
the formula is needed for, and a program that always finds "the simplest
form" does not exist. Our constructors only remove what is plainly
useless.

Is the answer right? Evaluate it. The formula is x · y · (x + 3), which is
y · (x² + 3x), so its derivative is y · (2x + 3). For x = 2 and y = 5 that
is 35.

```python
>>> evaluate(deriv(big, "x"), [("x", 2), ("y", 5)])
35
```

The numerical method of Week 5 agrees. To use it, the expression must
become a function of one number, and a `lambda` expression does that: it
leaves `x` open and gives `y` a value.

```python
def slope(g, x, dx=0.00001):
    """Return an approximation of the derivative of the function g at x."""
    return (g(x + dx) - g(x)) / dx
```

```python
>>> round(slope(lambda x: evaluate(big, [("x", x), ("y", 5)]), 2), 3)
35.0
```

The two methods answer different questions. `slope` gives one number, for
one point, and only nearly. `deriv` gives the formula, exactly and for
every point at once.

### 8. A new kind of expression

How much work is a new rule? The power rule says

```text
d(u ** n)/dx = n * u ** (n - 1) * du/dx          n is a number
```

A power needs what sums and products have: a predicate, two selectors, and
a constructor. Then `deriv` needs one more case, and nothing else changes.

#### Try it now [Core live] — the power rule (10 minutes)

A power is the compound expression `("**", u, n)`: `u` is an expression,
the base, and `n` is a number, the exponent. Write `is_power(e)`,
`base(e)`, `exponent(e)`, and `make_power(u, n)`, and add the power rule to
`deriv`. `make_power` simplifies: `u ** 0` is 1, `u ** 1` is `u`, and a
number to the power of a number is a number.

```python
def deriv(e, var):
    """Return the derivative of the expression e with respect to the variable var."""
    if is_number(e):
        return 0
    if is_variable(e):
        return 1 if e == var else 0
    if is_sum(e):
        return make_sum(deriv(addend(e), var), deriv(augend(e), var))
    if is_product(e):
        return make_sum(
            make_product(multiplier(e), deriv(multiplicand(e), var)),
            make_product(deriv(multiplier(e), var), multiplicand(e)))
    return error(f"deriv has no rule for {e}")
```

<details>
<summary>Reveal solution</summary>

```python
def is_power(e):
    """Return True if the expression e is a power."""
    return is_compound(e) and operator(e) == "**"

def base(e):
    """Return the base of the power e."""
    return operands(e)[0]

def exponent(e):
    """Return the exponent of the power e."""
    return operands(e)[1]

def make_power(u, n):
    """Return the expression u to the power of the number n, in a simple form.

    >>> make_power("x", 1)
    'x'
    >>> make_power("x", 0)
    1
    >>> make_power(2, 5)
    32
    >>> make_power("x", 3)
    ('**', 'x', 3)
    """
    if n == 0:
        return 1
    if n == 1:
        return u
    if is_number(u):
        return u ** n
    return compound("**", u, n)

def deriv(e, var):
    """Return the derivative of the expression e with respect to the variable var.

    >>> deriv(("**", "x", 3), "x")
    ('*', 3, ('**', 'x', 2))
    >>> deriv(("**", "x", 2), "x")
    ('*', 2, 'x')
    >>> deriv(("**", ("+", ("*", 3, "x"), 1), 2), "x")
    ('*', ('*', 2, ('+', ('*', 3, 'x'), 1)), 3)
    """
    if is_number(e):
        return 0
    if is_variable(e):
        return 1 if e == var else 0
    if is_sum(e):
        return make_sum(deriv(addend(e), var), deriv(augend(e), var))
    if is_product(e):
        return make_sum(
            make_product(multiplier(e), deriv(multiplicand(e), var)),
            make_product(deriv(multiplier(e), var), multiplicand(e)))
    if is_power(e):
        return make_product(
            make_product(exponent(e), make_power(base(e), exponent(e) - 1)),
            deriv(base(e), var))
    return error(f"deriv has no rule for {e}")
```

```python
>>> deriv(("+", ("**", "x", 2), ("*", 4, "x")), "x")
('+', ('*', 2, 'x'), 4)
>>> deriv(("**", "y", 5), "x")
0
```

The new case is the rule, read from left to right: `n` times `u` to the
power `n` - 1, times the derivative of `u`. Because `make_power` returns
`u` itself for the exponent 1, the derivative of x² is 2 · x and not
2 · x¹. The third example is the chain rule at work: the base is
3x + 1, and its derivative, 3, is the last factor. In the last example
the derivative of the base is 0, and `make_product` turns the whole
product into 0.

</details>

The evaluator learns powers in the way that it learns every operator, by a
new row of its table. Then the formula from the beginning of the hour can
be checked:

```python
>>> OPERATORS = OPERATORS + [("**", pow)]
>>> poly = ("+", ("**", "x", 2), ("*", 4, "x"))
>>> to_infix(deriv(poly, "x"))
'((2 * x) + 4)'
>>> evaluate(poly, [("x", 3)]), evaluate(deriv(poly, "x"), [("x", 3)])
(21, 10)
```

> **Lisp connection.** This hour is SICP section 2.3.2, and `deriv` there
> has the same four cases:
>
> ```scheme
> (define (deriv exp var)
>   (cond ((number? exp) 0)
>         ((variable? exp)
>          (if (same-variable? exp var) 1 0))
>         ((sum? exp)
>          (make-sum (deriv (addend exp) var)
>                    (deriv (augend exp) var)))
>         ((product? exp)
>          (make-sum
>            (make-product (multiplier exp)
>                          (deriv (multiplicand exp) var))
>            (make-product (deriv (multiplier exp) var)
>                          (multiplicand exp))))
>         (else
>          (error "unknown expression type -- DERIV" exp))))
>
> (define (sum? x) (and (pair? x) (eq? (car x) '+)))
> (define (addend s) (cadr s))
> (define (augend s) (caddr s))
> ```
>
> `cadr` is the second item of a list and `caddr` the third. The power
> rule is Exercise 2.56. Exercise 2.57 allows sums and products of more
> than two terms. Exercise 2.58 asks for the representation of the next
> section, and then for formulas as people really write them, without the
> parentheses that the rules of arithmetic make unnecessary. Exercise 2.57
> and the second half of Exercise 2.58 are in this week's practice set.

### 9. Another representation, and nothing above it changes

Suppose that the formulas come from people who write the operator in the
middle: `("x", "+", 3)` and not `("+", "x", 3)`. How much of the program
must be written again?

Look at the layers. `deriv` and `evaluate` never touch a tuple. Neither do
`is_sum`, `addend`, or `make_product`. Only three functions know where the
operator stands.

```python
def compound(op, *args):
    """Return the expression with the operator op between its two operands."""
    return (args[0], op, args[1])

def operator(e):
    """Return the operator of the compound expression e."""
    return e[1]

def operands(e):
    """Return the tuple of the operands of the compound expression e."""
    return (e[0], e[2])
```

```python
>>> deriv(("x", "*", ("x", "+", 3)), "x")
('x', '+', ('x', '+', 3))
>>> deriv((("x", "**", 3), "+", ("y", "*", "x")), "x")
((3, '*', ('x', '**', 2)), '+', 'y')
>>> evaluate((("x", "*", "y"), "+", 3), [("x", 5), ("y", 2)])
13
>>> to_lisp((("x", "*", "y"), "+", 3))
'(+ (* x y) 3)'
```

Every function above the barrier works on the new tuples, and answers in
the new form. `to_lisp` has even become a translator from one notation to
the other, without knowing it. This is the lesson of Weeks 6 and 7 once
more: one interface, two representations.

The new representation has a price. Every operator must have exactly two
operands, so `("sqrt", "x")` cannot be written. The rest of the lecture
goes back to the notation of Lisp.

```python
def compound(op, *args):
    """Return the compound expression with the operator op and the operands args."""
    return (op,) + args

def operator(e):
    """Return the operator of the compound expression e."""
    return e[0]

def operands(e):
    """Return the tuple of the operands of the compound expression e."""
    return e[1:]
```

```python
>>> deriv(("*", "x", ("+", "x", 3)), "x")
('+', 'x', ('+', 'x', 3))
```

---

## Hour 3 — Sets and codes

### 10. Sets as unordered lists

For expressions, one representation was as good as the other. That is not
always so. The next data type is small, and the choice of its
representation decides how fast its operations are.

A **set** is a collection of different values, its **elements**. No
element is in a set twice, and the elements have no order. A set is
defined by what can be done with it:

| Operation | Meaning |
|-----------|---------|
| `is_element(x, s)` | is `x` an element of the set `s`? |
| `adjoin(x, s)` | the set that holds `x` and the elements of `s` |
| `intersection(s, t)` | the set of the elements that are in both `s` and `t` |
| `union(s, t)` | the set of the elements that are in `s` or in `t` |

The first idea for a representation is a list in which no value occurs
twice.

```python
def is_element(x, s):
    """Return True if x is an element of the set s."""
    for y in s:
        if y == x:
            return True
    return False

def adjoin(x, s):
    """Return the set that holds x and the elements of the set s."""
    if is_element(x, s):
        return s
    return s + [x]

def intersection(s, t):
    """Return the set of the elements that are in both s and t."""
    return [x for x in s if is_element(x, t)]
```

```python
>>> odd = [1, 3, 5, 7, 9]
>>> is_element(5, odd), is_element(4, odd)
(True, False)
>>> adjoin(11, odd)
[1, 3, 5, 7, 9, 11]
>>> adjoin(3, odd)
[1, 3, 5, 7, 9]
>>> intersection([3, 1, 4, 5], [5, 9, 2, 3])
[3, 5]
```

`is_element` does what Python's `in` does. It is written out here so that
its steps can be counted. `adjoin` must look before it adds, or the list
would hold a value twice. `union` is a practice problem.

The elements may be symbols. This function, which the end of the hour
needs, collects the different items of a sequence:

```python
def distinct(items):
    """Return the set of the items of the sequence items."""
    result = []
    for x in items:
        result = adjoin(x, result)
    return result
```

```python
>>> distinct("BACADAEAFABBAAAGAH")
['B', 'A', 'C', 'D', 'E', 'F', 'G', 'H']
>>> distinct([3, 1, 3, 3, 2, 1])
[3, 1, 2]
```

Now count. To find out that `x` is *not* in a set of `n` elements,
`is_element` must compare `x` with every one of them: `n` comparisons. In
the notation of Week 4, the number of steps is Θ(`n`). `adjoin` calls
`is_element` once, so it is Θ(`n`) as well. `intersection` calls it for
every element of `s`: for two sets of `n` elements that is `n` · `n`
comparisons in the worst case, Θ(`n`²). Two sets of 10000 elements may
need a hundred million comparisons.

### 11. Sets as ordered lists

The costs change if the elements are kept in increasing order. This needs
elements that `<` can compare, such as numbers.

```python
def is_element_ordered(x, s):
    """Return True if x is an element of the ordered set s."""
    for y in s:
        if y == x:
            return True
        if y > x:
            return False
    return False
```

```python
>>> is_element_ordered(5, [1, 3, 5, 7, 9])
True
>>> is_element_ordered(4, [1, 3, 5, 7, 9])
False
```

The search for 4 stops at 5: every later element is larger still, so 4
cannot follow. For a value that is not in the set, the search now looks at
half of the list on average, where it had to look at all of it. That is
twice as fast, and still Θ(`n`).

The real gain is in `intersection`. Look at the first element of each
list. If the two are equal, the value is in both sets. If one is smaller,
it is smaller than *everything* in the other list, so it cannot be in
both sets, and it can be dropped without any search.

```python
def intersection_ordered(s, t):
    """Return the intersection of the ordered sets s and t."""
    result = []
    i, j = 0, 0
    while i < len(s) and j < len(t):
        if s[i] == t[j]:
            result = result + [s[i]]
            i, j = i + 1, j + 1
        elif s[i] < t[j]:
            i = i + 1
        else:
            j = j + 1
    return result
```

```python
>>> intersection_ordered([1, 3, 5, 7, 9], [2, 3, 4, 7, 8, 9])
[3, 7, 9]
>>> intersection_ordered([1, 2, 3], [4, 5, 6])
[]
```

<!-- figure: trace
view: table
function: intersection_ordered
run: print(intersection_ordered([1, 3, 5, 7, 9], [2, 3, 4, 7, 8, 9]))
run: print(intersection_ordered([1, 2, 3], [4, 5, 6]))
-->

`i` and `j` are the positions of the two first elements that are still to
be looked at. Every pass of the loop moves at least one of them forward,
and neither ever moves back. So the loop makes at most
`len(s)` + `len(t)` passes: Θ(`n`) where the unordered lists needed
Θ(`n`²). For two sets of 10000 elements that is at most 20000 passes.

#### Try it now [Core live] — a new element in its place (7 minutes)

Write `adjoin_ordered(x, s)`, which returns the ordered set `s` with the
element `x` added at the right place. If `x` is in `s` already, the result
is `s`. Walk forward with an index until the place is found; the slices
`s[:i]` and `s[i:]` are the elements before and from position `i`.

<details>
<summary>Reveal solution</summary>

```python
def adjoin_ordered(x, s):
    """Return the ordered set that holds x and the elements of the ordered set s.

    >>> adjoin_ordered(4, [1, 3, 5])
    [1, 3, 4, 5]
    >>> adjoin_ordered(3, [1, 3, 5])
    [1, 3, 5]
    >>> adjoin_ordered(9, [1, 3, 5])
    [1, 3, 5, 9]
    >>> adjoin_ordered(0, [])
    [0]
    """
    i = 0
    while i < len(s) and s[i] < x:
        i = i + 1
    if i < len(s) and s[i] == x:
        return s
    return s[:i] + [x] + s[i:]
```

The loop passes all elements that are smaller than `x`. It stops at the
end of the list or at the first element that is not smaller. If that
element is `x` itself, nothing is added. Both tests ask `i < len(s)`
first, so that `s[i]` is never asked for a position that does not exist.

</details>

A Python list has one more thing to offer: any position can be reached in
one step. So a search in an ordered list need not start at the front. It
can look at the middle. If the middle element is too small, the whole
first half is too small, and the search goes on in the second half alone.

```python
def is_element_fast(x, s):
    """Return True if x is an element of the ordered set s, by halving."""
    low, high = 0, len(s) - 1
    while low <= high:
        middle = (low + high) // 2
        if s[middle] == x:
            return True
        if s[middle] < x:
            low = middle + 1
        else:
            high = middle - 1
    return False
```

```python
>>> primes = [2, 3, 5, 7, 11, 13, 17, 19, 23, 29, 31]
>>> is_element_fast(23, primes), is_element_fast(4, primes)
(True, False)
```

<!-- figure: trace
view: table
function: is_element_fast
program:
    primes = [2, 3, 5, 7, 11, 13, 17, 19, 23, 29, 31]
run: print(is_element_fast(23, primes))
run: print(is_element_fast(4, primes))
-->

`low` and `high` are the ends of the part of the list where `x` may still
be. Every pass cuts this part in half, so the number of passes is the
number of halvings of Week 4: Θ(log `n`). A set of a million elements is
searched in about 20 passes. This is **binary search**.

| Operation | Unordered list | Ordered list |
|-----------|----------------|--------------|
| `is_element` | Θ(`n`) | Θ(`n`) from the front, Θ(log `n`) by halving |
| `adjoin` | Θ(`n`) | Θ(`n`) |
| `intersection` | Θ(`n`²) | Θ(`n`) |

A program that uses the four operations does not see which list is
below them. It only runs faster or slower. An association list is a set
too, a set of pairs that are found by their keys, and `lookup` of Hour 1
is `is_element` for it, with Θ(`n`) steps. Week 10 introduces Python's own
types for sets and for tables, which are faster than all of these.

> **Lisp connection.** SICP section 2.3.3 gives the same two
> representations, with recursion on the rest of a linked list where our
> loops move an index:
>
> ```scheme
> (define (intersection-set set1 set2)
>   (if (or (null? set1) (null? set2))
>       '()
>       (let ((x1 (car set1)) (x2 (car set2)))
>         (cond ((= x1 x2)
>                (cons x1 (intersection-set (cdr set1) (cdr set2))))
>               ((< x1 x2) (intersection-set (cdr set1) set2))
>               ((< x2 x1) (intersection-set set1 (cdr set2)))))))
> ```
>
> A linked list has no positions that can be reached in one step, so
> halving does not work on it. For a search in Θ(log `n`) steps the book
> stores a set as a binary tree, with the smaller elements in the left
> branch and the larger ones in the right branch. A practice problem of
> this week builds such trees.

### 12. Codes of fixed and of variable length

A computer stores a text as bits. A **code** gives every symbol a string
of bits. With eight symbols, three bits are enough for each:

```text
A 000    B 001    C 010    D 011    E 100    F 101    G 110    H 111
```

The message `BACADAEAFABBAAAGAH` has 18 symbols, so it takes 54 bits. Half
of its symbols are `A`, however. A code that gives the frequent symbols
short strings and the rare ones long strings needs fewer bits in all:

```text
A 0      B 100    C 1010   D 1011   E 1100   F 1101   G 1110   H 1111
```

With this code the message takes 9 · 1 + 3 · 3 + 6 · 4 = 42 bits. But a
new problem appears. In a code of fixed length, every third bit ends a
symbol. Here, where does a symbol end? The code above has an answer. `A`
is `0`, and no other string begins with `0`. `B` is `100`, and no other
string begins with `100`. No string of the code is the beginning of
another one. Such a code is a **prefix code**, and a message in a prefix
code can be read in only one way.

A prefix code is a tree. The symbols are at the leaves, and the bits of a
symbol are the way from the root to its leaf: `0` means left, and `1`
means right. Here is a small one, for four symbols:

```text
            ABDC 8
           /      \
        A 4      BDC 4            A  0
                /     \           B  10
             B 2     DC 2         D  110
                    /    \        C  111
                 D 1    C 1
```

A node of the tree shows two things: the symbols below it, and a
**weight**. The weight of a leaf says how often its symbol occurs. The
weight of another node is the sum of the weights below it. The weights
are needed when a tree is built, and that comes last. First the tree is
used.

### 13. Decoding and encoding with a tree

The trees of Week 8 are all that is needed. A node of a code tree is a
tree whose label is a tuple: the symbols as a string, and the weight. As
always, a data type of its own gets functions of its own.

```python
from sicp import tree, label, branches, is_leaf

def make_leaf(symbol, weight):
    """Return the leaf of a code tree for a symbol with the given weight."""
    return tree((symbol, weight))

def symbols(t):
    """Return the symbols of the code tree t, as a string."""
    return label(t)[0]

def weight(t):
    """Return the weight of the code tree t."""
    return label(t)[1]

def make_code_tree(left, right):
    """Return the code tree with the two given code trees as its branches."""
    both = symbols(left) + symbols(right)
    total = weight(left) + weight(right)
    return tree((both, total), [left, right])

def left_branch(t):
    """Return the left branch of the code tree t."""
    return branches(t)[0]

def right_branch(t):
    """Return the right branch of the code tree t."""
    return branches(t)[1]
```

```python
sample = make_code_tree(
    make_leaf("A", 4),
    make_code_tree(make_leaf("B", 2),
                   make_code_tree(make_leaf("D", 1), make_leaf("C", 1))))
```

```python
>>> symbols(sample), weight(sample)
('ABDC', 8)
>>> symbols(right_branch(sample)), weight(right_branch(sample))
('BDC', 4)
>>> is_leaf(left_branch(sample)), symbols(left_branch(sample))
(True, 'A')
```

The constructor computes the label of a new node from its two branches,
so the symbols and the weights can never be wrong. A symbol is one
character here, and the symbols of a node are a string.

To decode, start at the root and let every bit choose a branch. At a
leaf, one symbol has been read: write it down, and go back to the root.

```python
def choose_branch(bit, t):
    """Return the branch of the code tree t that the bit selects."""
    if bit == "0":
        return left_branch(t)
    return right_branch(t)

def decode(bits, t):
    """Return the message that the string of bits encodes with the code tree t."""
    message = ""
    node = t
    for bit in bits:
        node = choose_branch(bit, node)
        if is_leaf(node):
            message = message + symbols(node)
            node = t
    return message
```

```python
>>> decode("0110010101110", sample)
'ADABBCA'
```

The figure shows the walk. The thick border marks the node that `node` is
bound to. It goes down with every bit and jumps back to the root after a
leaf.

<!-- figure: trace
setup: from sicp import tree, label, branches, is_leaf
function: make_leaf
function: symbols
function: weight
function: make_code_tree
function: left_branch
function: right_branch
function: choose_branch
function: decode
given: make_leaf, symbols, weight, make_code_tree
given: left_branch, right_branch, choose_branch
program:
    low = make_code_tree(make_leaf("D", 1), make_leaf("C", 1))
    right = make_code_tree(make_leaf("B", 2), low)
    sample = make_code_tree(make_leaf("A", 4), right)
run: print(decode("0110010", sample))
run: print(decode("111100", sample))
-->

#### Try it now [Core live] — read the bits (4 minutes)

Predict each value. Use the picture of the sample tree.

<details>
<summary>Reveal solution</summary>

```python
>>> decode("0", sample)
'A'
>>> decode("10", sample)
'B'
>>> decode("111", sample)
'C'
>>> decode("1100", sample)
'DA'
>>> decode("010110111", sample)
'ABDC'
>>> len(decode("0000000000", sample))
10
```

One bit is enough for `A`, and `D` and `C` need three. In `"1100"` the
first three bits lead to the leaf of `D`, and the fourth bit starts again
at the root. Ten zeros are ten `A`s: the frequent symbol is the cheap one.

</details>

Encoding goes the other way: from a symbol to the bits of its path. At
each node the question is which branch holds the symbol, and the labels
answer it.

#### Try it now [Core live] — from symbols to bits (8 minutes)

Write `encode_symbol(symbol, t)`, which returns the bits of one symbol of
the code tree `t` as a string. Use recursion: at a leaf no bit is left to
write, and at another node the first bit says which branch has the symbol
among its `symbols`. Then write `encode(message, t)`, which returns the
bits of a whole message. Every symbol of the message is in the tree.

<details>
<summary>Reveal solution</summary>

```python
def encode_symbol(symbol, t):
    """Return the bits of one symbol of the code tree t, as a string.

    >>> encode_symbol("A", sample)
    '0'
    >>> encode_symbol("D", sample)
    '110'
    >>> encode_symbol("C", sample)
    '111'
    """
    if is_leaf(t):
        return ""
    if symbol in symbols(left_branch(t)):
        return "0" + encode_symbol(symbol, left_branch(t))
    return "1" + encode_symbol(symbol, right_branch(t))

def encode(message, t):
    """Return the bits of the message, encoded with the code tree t.

    >>> encode("ADABBCA", sample)
    '0110010101110'
    >>> encode("", sample)
    ''
    """
    return "".join([encode_symbol(symbol, t) for symbol in message])
```

```python
>>> decode(encode("CAB", sample), sample)
'CAB'
```

`encode_symbol` walks down one path, and every step adds the bit of the
branch that it takes. At the leaf the path is complete, and the empty
string ends the recursion. `"".join` glues the bits of all the symbols
together with nothing between them.

</details>

### 14. Building the tree

Which tree gives the shortest message? David Huffman found the method in
1951, as a student. The rare symbols should be far from the root, so
start with them.

> **Huffman's method.** Make a leaf for every symbol, with the number of
> its occurrences as its weight. Then, as long as there is more than one
> tree: take the two trees with the smallest weights and join them into
> one tree. The tree that is left is the code tree.

For the message `BACADAEAFABBAAAGAH` the trees are joined in this order.
Each line shows the trees that are left, with their weights, ordered by
weight.

```text
C 1    D 1    E 1    F 1    G 1    H 1    B 3    A 9
E 1    F 1    G 1    H 1    CD 2   B 3    A 9
G 1    H 1    CD 2   EF 2   B 3    A 9
CD 2   EF 2   GH 2   B 3    A 9
GH 2   B 3    CDEF 4    A 9
CDEF 4    GHB 5    A 9
A 9    CDEFGHB 9
ACDEFGHB 18
```

The method needs the two lightest trees again and again. So keep the
trees in a list that is ordered by weight: then the two lightest are the
first two. This is the ordered list of section 11, with `adjoin_ordered`
in a new form. Trees are compared by their weights, and two trees of the
same weight may both be in the list.

```python
def adjoin_tree(t, trees):
    """Return the list trees, which is ordered by weight, with the tree t added."""
    i = 0
    while i < len(trees) and weight(trees[i]) <= weight(t):
        i = i + 1
    return trees[:i] + [t] + trees[i:]

def leaf_set(pairs):
    """Return the leaves for the pairs (symbol, weight), ordered by weight."""
    trees = []
    for symbol, count in pairs:
        trees = adjoin_tree(make_leaf(symbol, count), trees)
    return trees

def huffman_tree(pairs):
    """Return a Huffman tree for the pairs (symbol, weight)."""
    trees = leaf_set(pairs)
    while len(trees) > 1:
        merged = make_code_tree(trees[0], trees[1])
        trees = adjoin_tree(merged, trees[2:])
    return trees[0]
```

The loop of `huffman_tree` is the method, word for word: join the first
two trees, and put the new tree in its place among the others. With the
weights of the sample tree of section 13, the method builds that very
tree:

```python
>>> small = huffman_tree([("A", 4), ("B", 2), ("D", 1), ("C", 1)])
>>> str(small) == str(sample)
True
```

In the figure, `trees[0]` and `trees[1]` are the two lightest trees. Watch
how they become the branches of `merged`, and where `merged` goes in the
list.

<!-- figure: trace
setup: from sicp import tree, label, branches, is_leaf
function: make_leaf
function: symbols
function: weight
function: make_code_tree
function: adjoin_tree
function: leaf_set
function: huffman_tree
given: make_leaf, symbols, weight, make_code_tree, adjoin_tree, leaf_set
run: t = huffman_tree([("A", 4), ("B", 2), ("D", 1), ("C", 1)])
run: t = huffman_tree([("A", 5), ("B", 2), ("R", 2), ("C", 1), ("D", 1)])
-->

The pairs come from the message. They are an association list, which the
set of the symbols of section 10 gives almost for free;
`message.count(symbol)` returns how often the symbol occurs in the
string.

```python
def frequencies(message):
    """Return the pairs (symbol, count) for the symbols of the string message."""
    return [(symbol, message.count(symbol)) for symbol in distinct(message)]
```

Now everything works together.

```python
>>> message = "BACADAEAFABBAAAGAH"
>>> counts = frequencies(message)
>>> counts
[('B', 3), ('A', 9), ('C', 1), ('D', 1), ('E', 1), ('F', 1), ('G', 1), ('H', 1)]
>>> huff = huffman_tree(counts)
>>> symbols(huff), weight(huff)
('ACDEFGHB', 18)
>>> [encode_symbol(s, huff) for s in "ABCH"]
['0', '111', '1000', '1101']
>>> bits = encode(message, huff)
>>> bits
'111010000100101010010110111111000110001101'
>>> len(bits)
42
>>> decode(bits, huff) == message
True
```

```text
                 ACDEFGHB 18
                /           \
             A 9          CDEFGHB 9
                         /         \
                    CDEF 4         GHB 5
                   /      \        /    \
                CD 2     EF 2    GH 2   B 3
                /  \     /  \    /  \
              C 1  D 1 E 1  F 1 G 1 H 1
```

The message takes 42 bits, as with the code of section 12, and 54 with
three bits for every symbol. The tree is not the one of section 12: when
two trees have the same weight, either may be taken first, and several
codes are equally good.

> **Supporting.** It can be proved that no prefix code encodes the message
> in fewer bits than a Huffman code that was built from the counts of its
> symbols. The proof is not part of this course. Huffman codes are part
> of the ZIP, PNG, and JPEG formats. Text is usually stored with a code of
> fixed length: `ord("A")` is 65, the number of the character `A`, and a
> simple text file writes it as the eight bits 01000001.

> **Lisp connection.** This is SICP section 2.3.4. The book stores a leaf
> as the list `(leaf A 8)`, whose first item says what kind of data the
> list is, and a tree as a list of its two branches, its symbols, and its
> weight:
>
> ```scheme
> (define (make-leaf symbol weight) (list 'leaf symbol weight))
> (define (leaf? object) (eq? (car object) 'leaf))
>
> (define (make-code-tree left right)
>   (list left
>         right
>         (append (symbols left) (symbols right))
>         (+ (weight left) (weight right))))
> ```
>
> The sample tree of this hour is the one of Exercise 2.67, `encode` is
> Exercise 2.68, and `huffman_tree` is Exercise 2.69. Our leaves and
> trees are trees of the module `sicp` below the barrier; above it, the
> functions have the names of the book.

---

## Summary

- A name is evaluated, and a string is a value by itself. A string that is
  used as a name, and only compared with `==`, is a **symbol**. Data made
  of symbols is **symbolic data**.
- `isinstance(value, type)` asks for the type of a value; a tuple of types
  means "one of these".
- An **expression** is a number, a variable, or a compound expression: a
  tuple with an operator in front of its operands, as in Lisp. A function
  on expressions has one case for each kind and calls itself on the
  operands.
- An **association list** is a list of pairs of a key and a value.
  `evaluate` looks up variables in one and operators in another; it is a
  small **interpreter**, and its three cases are the evaluation rules of
  Week 1.
- `deriv` is the rules of differentiation, written with predicates,
  selectors, and constructors. The constructors simplify, and the
  representation can change, and `deriv` stays as it is.
- A **set** can be stored as an unordered list or as an ordered list. The
  operations are the same and the costs are not: `intersection` needs
  Θ(`n`²) steps on unordered lists and Θ(`n`) on ordered ones, and
  **binary search** finds an element of an ordered list in Θ(log `n`)
  steps.
- A **prefix code** gives frequent symbols short strings of bits, and no
  string is the beginning of another. It is a tree: `decode` walks down
  from the root, one branch for each bit.
- **Huffman's method** builds a best tree by joining the two lightest
  trees until one is left. An ordered list keeps the lightest trees in
  front.

---

## Self-check: what would Python display?

Predict the display of each numbered item, then open the answers. Each item
starts in a fresh interpreter.

**1.**

```python
p = 2
q = "p"
print(p, q, "q", q == "p", isinstance(q, str), isinstance(p, str))
```

**2.**

```python
form = ("+", "a", ("*", 2, "a"))
print(len(form), form[2][0], isinstance(form[2], tuple), isinstance(form[1], str))
```

**3.**

```python
def tally(u):
    if isinstance(u, tuple):
        return sum([tally(part) for part in u[1:]])
    return 1 if isinstance(u, str) else 0

print(tally(("+", "a", ("*", 2, "a"))), tally(("*", 3, 4)), tally("+"))
```

**4.**

```python
def find(key, table):
    for k, v in table:
        if k == key:
            return v
    return None

book = [("a", 1), ("b", 2), ("a", 3)]
print(find("a", book), find("c", book), find("a", [("a", 9)] + book))
```

**5.**

```python
def plus(u, v):
    if u == 0:
        return v
    if v == 0:
        return u
    return ("+", u, v)

print(plus("a", 0), plus(0, 0), plus(1, 2), plus(plus("a", 0), plus(0, "b")))
```

**6.**

```python
def d(u, var):
    if isinstance(u, tuple) and u[0] == "+":
        return ("+", d(u[1], var), d(u[2], var))
    if isinstance(u, tuple) and u[0] == "*":
        return ("+", ("*", u[1], d(u[2], var)), ("*", d(u[1], var), u[2]))
    return 1 if u == var else 0

print(d(("+", "a", 7), "a"))
print(d(("*", "a", "a"), "a"))
```

**7.**

```python
def probes(x, s):
    low, high, count = 0, len(s) - 1, 0
    while low <= high:
        middle = (low + high) // 2
        count = count + 1
        if s[middle] == x:
            return count
        if s[middle] < x:
            low = middle + 1
        else:
            high = middle - 1
    return count

row = list(range(15))
print(probes(7, row), probes(0, row), probes(99, list(range(1000))))
```

**8.**

```python
from sicp import tree, label, branches, is_leaf

code = tree("", [tree("N"), tree("", [tree("O"), tree("S")])])

def read(digits, t):
    text, node = "", t
    for digit in digits:
        node = branches(node)[int(digit)]
        if is_leaf(node):
            text, node = text + label(node), t
    return text

print(read("0100", code), read("11100", code), len(read("000", code)))
```

<details>
<summary>Reveal answers</summary>

The last line of each item displays the following. Item 6 has two lines.

```python
>>> print(p, q, "q", q == "p", isinstance(q, str), isinstance(p, str))
2 p q True True False
>>> print(len(form), form[2][0], isinstance(form[2], tuple), isinstance(form[1], str))
3 * True True
>>> print(tally(("+", "a", ("*", 2, "a"))), tally(("*", 3, 4)), tally("+"))
2 0 1
>>> print(find("a", book), find("c", book), find("a", [("a", 9)] + book))
1 None 9
>>> print(plus("a", 0), plus(0, 0), plus(1, 2), plus(plus("a", 0), plus(0, "b")))
a 0 ('+', 1, 2) ('+', 'a', 'b')
>>> print(d(("+", "a", 7), "a"))
('+', 1, 0)
>>> print(d(("*", "a", "a"), "a"))
('+', ('*', 'a', 1), ('*', 1, 'a'))
>>> print(probes(7, row), probes(0, row), probes(99, list(range(1000))))
1 4 10
>>> print(read("0100", code), read("11100", code), len(read("000", code)))
NON SON 3
```

- Item 1: `p` is a name for 2, and `q` is a name for the symbol `"p"`.
  `print` shows a string without its quotation marks. The string `"q"` was
  written down directly and has nothing to do with the name `q`.
- Item 2: the tuple has three items: an operator and two operands. The
  second operand is a tuple again, and its first item is its operator.
  `form[1]` is the symbol `"a"`, which is a string.
- Item 3: `tally` counts the variables. The slice `u[1:]` leaves the
  operator out, so `"+"` and `"*"` are not counted inside a tuple. Alone,
  `"+"` is a string like any other, and the function cannot know that it
  was meant as an operator.
- Item 4: the first pair with the key wins, so the second pair for `"a"`
  is never seen. A key that is missing gives `None`. A new pair in front
  hides an old one: this is how a table gets a new value without any
  change to the old list.
- Item 5: this constructor knows about 0 and about nothing else, so
  `plus(1, 2)` stays a compound expression. In the last call both inner
  calls simplify first, to `"a"` and to `"b"`.
- Item 6: the rules are applied without simplification. The derivative of
  a sum is a sum of derivatives, and the product rule gives two products,
  even for `a * a`, where a person would write `2 * a`.
- Item 7: `probes` counts the passes of a binary search. 7 is the middle
  of 15 positions, so one look is enough. Finding 0 takes four looks: at
  the positions 7, 3, 1, and 0. A thousand elements never need more than
  ten.
- Item 8: the code is `N` = 0, `O` = 10, and `S` = 11. `int(digit)` is 0
  or 1 and selects the left or the right branch. `"11100"` is read as
  11, 10, 0.

</details>

---

## Looking ahead

Exam 7 takes place next week. It covers this week.

Look back at every function of the last nine weeks: each one took values
and returned a new value, and nothing was ever changed. `adjoin` returned
a new list, and `make_sum` a new expression. Next week this rule is given
up. A name can be bound again inside a function that keeps a **state**,
and a list can be **changed** in place. That makes some programs much
faster: a table that remembers results turns the slow tree recursions of
Week 8 into fast ones. It also makes programs harder to reason about, and
the substitution model must give way to the environment model for good.
**State and mutation** are the subject of Week 10.

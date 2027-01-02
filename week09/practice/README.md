# Week 9 Practice — Symbolic Computation

18 ungraded problems. Work on as many as you can; the examinations use problems of the same style and the same four levels.

## How to work on a problem

1. Open the starter file and read the statement at the top.
2. Replace `"*** YOUR CODE HERE ***"` with your own code. Use only the Python features introduced in the lectures so far.
3. Run the examples in the docstrings:

   ```sh
   python3 -m doctest p01_numbers_and_symbols.py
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
| 1 | [Numbers and Symbols](#p01-numbers-and-symbols) | Fundamental | 7 | [`p01_numbers_and_symbols.py`](p01_numbers_and_symbols.py) |
| 2 | [Measuring an Expression](#p02-measuring-an-expression) | Fundamental | 8 | [`p02_measuring_an_expression.py`](p02_measuring_an_expression.py) |
| 3 | [Union and Difference](#p03-union-and-difference) | Fundamental | 8 | [`p03_union_and_difference.py`](p03_union_and_difference.py) |
| 4 | [Horner's Rule](#p04-horners-rule) | Fundamental | 8 | [`p04_horners_rule.py`](p04_horners_rule.py) |
| 5 | [Fix the Variables](#p05-fix-the-variables) | Fundamental | 8 | [`p05_fix_the_variables.py`](p05_fix_the_variables.py) |
| 6 | [Conditions and Local Names](#p06-conditions-and-local-names) | Standard | 14 | [`p06_conditions_and_local_names.py`](p06_conditions_and_local_names.py) |
| 7 | [Differences and Quotients](#p07-differences-and-quotients) | Standard | 15 | [`p07_differences_and_quotients.py`](p07_differences_and_quotients.py) |
| 8 | [Sums and Products of Any Length](#p08-sums-and-products-of-any-length) | Standard | 12 | [`p08_sums_and_products_of_any_length.py`](p08_sums_and_products_of_any_length.py) |
| 9 | [A Table of Codes](#p09-a-table-of-codes) | Standard | 14 | [`p09_a_table_of_codes.py`](p09_a_table_of_codes.py) |
| 10 | [Find and Fix: The Simplifier](#p10-find-and-fix-the-simplifier) | Standard | 15 | [`p10_find_and_fix_the_simplifier.py`](p10_find_and_fix_the_simplifier.py) |
| 11 | [The Fewest Parentheses](#p11-the-fewest-parentheses) | Intermediate | 18 | [`p11_the_fewest_parentheses.py`](p11_the_fewest_parentheses.py) |
| 12 | [Ordered Sets](#p12-ordered-sets) | Intermediate | 18 | [`p12_ordered_sets.py`](p12_ordered_sets.py) |
| 13 | [Sets as Binary Trees](#p13-sets-as-binary-trees) | Intermediate | 20 | [`p13_sets_as_binary_trees.py`](p13_sets_as_binary_trees.py) |
| 14 | [The Code of Every Symbol](#p14-the-code-of-every-symbol) | Intermediate | 18 | [`p14_the_code_of_every_symbol.py`](p14_the_code_of_every_symbol.py) |
| 15 | [The Coefficients of a Polynomial](#p15-the-coefficients-of-a-polynomial) | Challenging | 30 | [`p15_the_coefficients_of_a_polynomial.py`](p15_the_coefficients_of_a_polynomial.py) |
| 16 | [Formulas as People Write Them](#p16-formulas-as-people-write-them) | Challenging | 30 | [`p16_formulas_as_people_write_them.py`](p16_formulas_as_people_write_them.py) |
| 17 | [Write the Tests: Removing from an Ordered Set](#p17-write-the-tests-removing-from-an-ordered-set) | Standard | 15 | [`p17_write_the_tests_removing_from_an_ordered_set.py`](p17_write_the_tests_removing_from_an_ordered_set.py) |
| 18 | [Read and Rewrite: A Puzzle on Expressions](#p18-read-and-rewrite-a-puzzle-on-expressions) | Intermediate | 25 | [`p18_read_and_rewrite_a_puzzle_on_expressions.py`](p18_read_and_rewrite_a_puzzle_on_expressions.py) |

---

## P01. Numbers and Symbols

*Fundamental · about 7 minutes · [`p01_numbers_and_symbols.py`](p01_numbers_and_symbols.py)*

The items of a list are numbers and symbols in any order: integers, floats,
and strings that are used as names. The function `atoms` of the lecture
returns such a list for an expression.

Write three functions.

- `numbers_of(items)` returns the list of the numbers of `items`, in the
  order in which they stand there.
- `symbols_of(items)` returns the list of the symbols of `items`, in the
  order in which they stand there.
- `scaled(items, factor)` returns a list like `items` in which every number
  is multiplied by the number `factor`. The symbols stay as they are.

An item that occurs twice in `items` occurs twice in the result. A string
is a symbol whatever its characters are: `"3"` is a symbol, and `3` is a
number.

```python
def numbers_of(items):
    """Return the list of the numbers of the list items.

    >>> numbers_of(["x", 3, "y", 4.5, "x"])
    [3, 4.5]
    >>> numbers_of(["3", 3])
    [3]
    """
    "*** YOUR CODE HERE ***"


def symbols_of(items):
    """Return the list of the symbols of the list items.

    >>> symbols_of(["x", 3, "y", 4.5, "x"])
    ['x', 'y', 'x']
    >>> symbols_of([1, 2])
    []
    """
    "*** YOUR CODE HERE ***"


def scaled(items, factor):
    """Return the list items with every number multiplied by factor.

    >>> scaled(["x", 3, "y", 4.5, "x"], 2)
    ['x', 6, 'y', 9.0, 'x']
    >>> scaled(["a", "b"], 10)
    ['a', 'b']
    """
    "*** YOUR CODE HERE ***"
```

---

## P02. Measuring an Expression

*Fundamental · about 8 minutes · [`p02_measuring_an_expression.py`](p02_measuring_an_expression.py)*

An expression is a number, a variable, or a compound expression: a tuple
with an operator in front of its operands, as in the lecture. An operator
may have one operand or several, as in `("sqrt", "x")` and
`("max", "x", "y", 4)`.

Write two functions that measure an expression.

- `operations(e)` returns the number of operations of the expression `e`:
  the number of compound expressions in `e`, and `e` itself counts if it is
  one.
- `depth(e)` returns how deep the operations of `e` are nested. The depth
  of a number or of a variable is 0. The depth of a compound expression is
  one more than the largest depth among its operands.

The expression `("+", ("*", "x", "y"), 3)` has 2 operations, and its depth
is 2.

The functions of the lecture that tell the kinds of expression apart and
that take a compound expression apart are given. Work with them: your own
functions need no indexing. Some of the hidden tests replace `operator`
and `operands` by the functions of another representation.

The expressions of the hidden tests have at most 300 numbers and variables,
and their depth is at most 100.

**Restrictions**

- Your solution must be recursive.
- Do not use indexing or slicing.

```python
def is_number(e):
    """Return True if the expression e is a number."""
    return isinstance(e, (int, float))


def is_variable(e):
    """Return True if the expression e is a variable."""
    return isinstance(e, str)


def is_compound(e):
    """Return True if the expression e is a compound expression."""
    return isinstance(e, tuple)


def operator(e):
    """Return the operator of the compound expression e."""
    return e[0]


def operands(e):
    """Return the tuple of the operands of the compound expression e."""
    return e[1:]


def operations(e):
    """Return the number of operations of the expression e.

    >>> operations(("+", ("*", "x", "y"), 3))
    2
    >>> operations(("max", "x", "y", 4))
    1
    >>> operations("x")
    0
    """
    "*** YOUR CODE HERE ***"


def depth(e):
    """Return how deep the operations of the expression e are nested.

    >>> depth(("+", ("*", "x", "y"), 3))
    2
    >>> depth(("max", "x", "y", 4))
    1
    >>> depth(7)
    0
    """
    "*** YOUR CODE HERE ***"
```

---

## P03. Union and Difference

*Fundamental · about 8 minutes · [`p03_union_and_difference.py`](p03_union_and_difference.py)*

A set is stored as an unordered list, as in the lecture: a list in which no
value occurs twice. The elements are numbers or symbols. The functions
`is_element` and `adjoin` of the lecture are given.

Write three more operations on such sets.

- `union(s, t)` returns the set of the values that are elements of `s` or
  of `t`. The result holds the elements of `s` in their order, and after
  them the elements of `t` that are not in `s`, in their order.
- `difference(s, t)` returns the set of the elements of `s` that are not
  elements of `t`, in their order.
- `is_subset(s, t)` returns `True` if every element of `s` is an element of
  `t`, and `False` otherwise.

The lists `s` and `t` must stay as they are. Python has a type of its own
for sets, which Week 10 introduces. This problem is about the lists, so do
not use it.

**Restrictions**

- Do not use `set`.
- Do not use `frozenset`.
- Do not use `dict`.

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


def union(s, t):
    """Return the set of the values that are in the set s or in the set t.

    >>> union([3, 1, 4], [4, 5, 3, 9])
    [3, 1, 4, 5, 9]
    >>> union(["a", "b"], ["c"])
    ['a', 'b', 'c']
    """
    "*** YOUR CODE HERE ***"


def difference(s, t):
    """Return the set of the elements of the set s that are not in the set t.

    >>> difference([3, 1, 4, 5], [4, 9, 3])
    [1, 5]
    >>> difference(["a", "b"], ["c"])
    ['a', 'b']
    """
    "*** YOUR CODE HERE ***"


def is_subset(s, t):
    """Return True if every element of the set s is an element of the set t.

    >>> is_subset([4, 3], [3, 1, 4])
    True
    >>> is_subset([4, 2], [3, 1, 4])
    False
    """
    "*** YOUR CODE HERE ***"
```

---

## P04. Horner's Rule

*Fundamental · about 8 minutes · [`p04_horners_rule.py`](p04_horners_rule.py)*

A polynomial such as 7 + 2x + 3x² is given by the list of its coefficients,
`[7, 2, 3]`: the constant comes first, and the coefficient of the highest
power comes last. Horner's rule writes a polynomial with as few
multiplications as possible:

```text
7 + 2x + 3x²   is   7 + x * (2 + x * 3)
```

In general, the polynomial with the coefficients a0, a1, a2, ... is
a0 + x * (a1 + x * (a2 + ...)).

Write `horner(coefficients, var)`, which returns this form as an
expression. `coefficients` is a list of at least one number, and `var` is
the variable, a symbol.

- For a single coefficient, the expression is the coefficient itself.
- For more coefficients, it is the sum of the first coefficient and a
  product: the variable times the Horner form of the other coefficients.

Build the sum and the product with the constructors `make_sum` and
`make_product` of the lecture, which are given, and give them their
arguments in the order of the sentence above. The constructors simplify,
so a coefficient 0 or 1 leaves no trace: `horner([0, 1], "x")` is `"x"`,
and not `("+", 0, ("*", "x", 1))`.

The lists of the hidden tests have at most 200 coefficients.

**Restrictions**

- Your solution must use `make_sum`.
- Your solution must use `make_product`.

```python
def is_number(e):
    """Return True if the expression e is a number."""
    return isinstance(e, (int, float))


def compound(op, *args):
    """Return the compound expression with the operator op and the operands args."""
    return (op,) + args


def make_sum(a, b):
    """Return the sum of the expressions a and b, in a simple form."""
    if a == 0:
        return b
    if b == 0:
        return a
    if is_number(a) and is_number(b):
        return a + b
    return compound("+", a, b)


def make_product(a, b):
    """Return the product of the expressions a and b, in a simple form."""
    if a == 0 or b == 0:
        return 0
    if a == 1:
        return b
    if b == 1:
        return a
    if is_number(a) and is_number(b):
        return a * b
    return compound("*", a, b)


def horner(coefficients, var):
    """Return the polynomial with the given coefficients as an expression in
    the variable var, in the form of Horner's rule.

    >>> horner([7, 2, 3], "x")
    ('+', 7, ('*', 'x', ('+', 2, ('*', 'x', 3))))
    >>> horner([7, 2], "t")
    ('+', 7, ('*', 't', 2))
    >>> horner([7], "x")
    7
    >>> horner([0, 1], "x")
    'x'
    """
    "*** YOUR CODE HERE ***"
```

---

## P05. Fix the Variables

*Fundamental · about 8 minutes · [`p05_fix_the_variables.py`](p05_fix_the_variables.py)*

`variables(e)` should return the list of the different variables of the
expression `e`. Every variable is in the list once, and the variables are
in the order in which they first appear in `e`, from left to right.

An expression is a number, a variable, or a compound expression: a tuple
with an operator in front of its operands, as in the lecture. The place
decides what a symbol is. The first item of a compound expression is its
operator, and every other symbol is a variable, whatever its name is.

For most expressions the function below returns a list that holds symbols
which are not variables of the expression. Find the mistake and repair it.

**Restrictions**

- Your solution must be recursive.

```python
def is_number(e):
    """Return True if the expression e is a number."""
    return isinstance(e, (int, float))


def is_variable(e):
    """Return True if the expression e is a variable."""
    return isinstance(e, str)


def operator(e):
    """Return the operator of the compound expression e."""
    return e[0]


def operands(e):
    """Return the tuple of the operands of the compound expression e."""
    return e[1:]


def variables(e):
    """Return the list of the different variables of the expression e, in
    the order of their first appearance.

    >>> variables(("+", ("*", "x", "y"), ("*", "x", 3)))
    ['x', 'y']
    >>> variables(("sqrt", ("+", "b", "a")))
    ['b', 'a']
    >>> variables(7)
    []
    """
    if is_number(e):
        return []
    if is_variable(e):
        return [e]
    result = []
    for part in e:
        for name in variables(part):
            if name not in result:
                result = result + [name]
    return result
```

---

## P06. Conditions and Local Names

*Standard · about 14 minutes · [`p06_conditions_and_local_names.py`](p06_conditions_and_local_names.py)*

The evaluator of the lecture looks the operator of a compound expression up
in the table `OPERATORS`, and applies the function that it finds to the
values of all the operands:

```python
def evaluate(e, env):
    if is_number(e):
        return e
    if is_variable(e):
        return lookup(e, env)
    function = lookup(operator(e), OPERATORS)
    arguments = [evaluate(part, env) for part in operands(e)]
    return function(*arguments)
```

Two useful kinds of expression do not fit this rule, because some of their
parts must not be evaluated.

- `("if", test, yes, no)` is a conditional expression. To evaluate it,
  evaluate `test` first. If its value is true, the value of the whole
  expression is the value of `yes`, and `no` is not evaluated at all.
  Otherwise it is the value of `no`, and `yes` is not evaluated at all.
- `("let", name, value, body)` gives a variable a value for a part of a
  formula. To evaluate it, evaluate the expression `value` in `env`. Then
  evaluate `body` in an environment in which the symbol `name` is bound to
  that value, and every other variable has the value that it has in `env`.
  If `env` has a value for `name` already, `body` sees the new one.

Write `evaluate(e, env)` with these two kinds of expression in addition to
the three of the lecture. The table below has two new rows for comparisons,
so a test can be written as `("<", "x", 0)` or as `("=", "x", "y")`.

```text
("if", ("<", "x", 0), ("-", 0, "x"), "x")          the absolute value of x
("let", "d", ("-", "x", "y"), ("*", "d", "d"))     the square of x - y
```

Expressions of all five kinds may be nested in each other. In the hidden
tests, every variable that must be evaluated has a value.

**Restrictions**

- Your solution must be recursive.
- Do not use `eval`.
- Do not use `exec`.

```python
from operator import add, sub, mul, truediv, lt, eq


def is_number(e):
    """Return True if the expression e is a number."""
    return isinstance(e, (int, float))


def is_variable(e):
    """Return True if the expression e is a variable."""
    return isinstance(e, str)


def operator(e):
    """Return the operator of the compound expression e."""
    return e[0]


def operands(e):
    """Return the tuple of the operands of the compound expression e."""
    return e[1:]


def lookup(key, table):
    """Return the value that the association list table gives for key.

    If no pair of the table has the key, return None.
    """
    for k, value in table:
        if k == key:
            return value
    return None


OPERATORS = [("+", add), ("-", sub), ("*", mul), ("/", truediv), ("<", lt), ("=", eq)]


def evaluate(e, env):
    """Return the value of the expression e; the association list env gives
    the values of its variables.

    >>> evaluate(("if", ("<", "x", 0), ("-", 0, "x"), "x"), [("x", -7)])
    7
    >>> evaluate(("let", "d", ("-", "x", "y"), ("*", "d", "d")), [("x", 7), ("y", 4)])
    9
    >>> evaluate(("if", ("=", "x", 0), 0, ("/", 6, "x")), [("x", 0)])
    0
    >>> evaluate(("let", "x", ("+", "x", 1), ("*", "x", 2)), [("x", 5)])
    12
    """
    "*** YOUR CODE HERE ***"
```

---

## P07. Differences and Quotients

*Standard · about 15 minutes · [`p07_differences_and_quotients.py`](p07_differences_and_quotients.py)*

The function `deriv` of the lecture differentiates sums and products:

```python
def deriv(e, var):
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

For a difference or a quotient it stops with an error, although the
evaluator knows `"-"` and `"/"`. Two more rules repair that:

```text
d(u - v)/dx = du/dx - dv/dx
d(u / v)/dx = (du/dx * v - u * dv/dx) / (v * v)
```

The functions for sums and products are given below. So are the predicates
and the selectors of the two new kinds of expression: `is_difference`,
`minuend`, and `subtrahend` for `("-", u, v)`, and `is_quotient`,
`dividend`, and `divisor` for `("/", u, v)`. Write the rest.

- `make_difference(a, b)` returns the difference of the expressions `a` and
  `b` in a simple form. If `b` is 0, it is `a`. If both are numbers, it is
  the number `a - b`. In every other case it is the compound expression
  `("-", a, b)`.
- `make_quotient(a, b)` returns the quotient of the expressions `a` and `b`
  in a simple form. If `a` is 0, it is 0. If `b` is 1, it is `a`. In every
  other case it is the compound expression `("/", a, b)`; two numbers are
  not divided.
- `deriv(e, var)` is the function above with the two new rules.

The hidden tests compare the results of the two constructors with the
expressions that are described here. For `deriv` they do not look at the
form of the result. They compute its value for several values of `x` and
`y`, so every expression that is a correct derivative passes. The examples
in the docstring of `deriv` show what a solution returns that builds every
expression with the constructors.

**Restrictions**

- Your solution must be recursive.

```python
def error(message):
    """Stop the program with the given message."""
    assert False, message


def is_number(e):
    """Return True if the expression e is a number."""
    return isinstance(e, (int, float))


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
    """Return the sum of the expressions a and b, in a simple form."""
    if a == 0:
        return b
    if b == 0:
        return a
    if is_number(a) and is_number(b):
        return a + b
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
    """Return the product of the expressions a and b, in a simple form."""
    if a == 0 or b == 0:
        return 0
    if a == 1:
        return b
    if b == 1:
        return a
    if is_number(a) and is_number(b):
        return a * b
    return compound("*", a, b)


def is_difference(e):
    """Return True if the expression e is a difference."""
    return is_compound(e) and operator(e) == "-"


def minuend(e):
    """Return the expression from which the difference e subtracts."""
    return operands(e)[0]


def subtrahend(e):
    """Return the expression that the difference e subtracts."""
    return operands(e)[1]


def is_quotient(e):
    """Return True if the expression e is a quotient."""
    return is_compound(e) and operator(e) == "/"


def dividend(e):
    """Return the expression that the quotient e divides."""
    return operands(e)[0]


def divisor(e):
    """Return the expression by which the quotient e divides."""
    return operands(e)[1]


def make_difference(a, b):
    """Return the difference of the expressions a and b, in a simple form.

    >>> make_difference("x", 0)
    'x'
    >>> make_difference(7, 2)
    5
    >>> make_difference("x", "y")
    ('-', 'x', 'y')
    """
    "*** YOUR CODE HERE ***"


def make_quotient(a, b):
    """Return the quotient of the expressions a and b, in a simple form.

    >>> make_quotient(0, "x")
    0
    >>> make_quotient("x", 1)
    'x'
    >>> make_quotient(6, 3)
    ('/', 6, 3)
    """
    "*** YOUR CODE HERE ***"


def deriv(e, var):
    """Return the derivative of the expression e with respect to the variable var.

    >>> deriv(("-", ("*", 5, "x"), "y"), "x")
    5
    >>> deriv(("-", "x", "y"), "z")
    0
    >>> deriv(("/", "x", 4), "y")
    0
    """
    "*** YOUR CODE HERE ***"
```

---

## P08. Sums and Products of Any Length

*Standard · about 12 minutes · [`p08_sums_and_products_of_any_length.py`](p08_sums_and_products_of_any_length.py)*

In the lecture a sum has two terms, and a product has two factors. Lisp is
less strict, and so are people: `("+", "x", "y", 3)` is x + y + 3, and
`("*", 2, "x", "y")` is 2 * x * y.

`deriv` can differentiate such expressions, and not one line of `deriv`
must change for it. It is enough to read a long sum in the right way: as
the first term plus the sum of the other terms.

- `addend(e)` is the first term of the sum `e`, as before.
- `augend(e)` is the rest of the sum `e`. If the sum has two terms, the
  augend is the second term, as before. If it has more, the augend is the
  sum of all the terms but the first: the augend of `("+", "x", "y", 3)` is
  `("+", "y", 3)`.
- `multiplier(e)` and `multiplicand(e)` are the same for a product.

Write `augend(e)` and `multiplicand(e)`. Everything else is given, and
`deriv` is the function of the lecture, word for word. A sum has at least
two terms, and a product has at least two factors.

Build an expression with `compound`, and take one apart with `operator`
and `operands`. Some of the hidden tests replace these three functions by
those of another representation, in which the operators stand between the
operands, as in `("x", "+", "y", "+", 3)`. The sums and products of the
hidden tests have at most 100 terms or factors.

```python
def error(message):
    """Stop the program with the given message."""
    assert False, message


def is_number(e):
    """Return True if the expression e is a number."""
    return isinstance(e, (int, float))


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


def is_sum(e):
    """Return True if the expression e is a sum."""
    return is_compound(e) and operator(e) == "+"


def addend(e):
    """Return the first term of the sum e."""
    return operands(e)[0]


def augend(e):
    """Return the sum e without its first term.

    >>> augend(("+", "x", "y"))
    'y'
    >>> augend(("+", "x", "y", 3))
    ('+', 'y', 3)
    """
    "*** YOUR CODE HERE ***"


def make_sum(a, b):
    """Return the sum of the expressions a and b, in a simple form."""
    if a == 0:
        return b
    if b == 0:
        return a
    if is_number(a) and is_number(b):
        return a + b
    return compound("+", a, b)


def is_product(e):
    """Return True if the expression e is a product."""
    return is_compound(e) and operator(e) == "*"


def multiplier(e):
    """Return the first factor of the product e."""
    return operands(e)[0]


def multiplicand(e):
    """Return the product e without its first factor.

    >>> multiplicand(("*", 2, "x"))
    'x'
    >>> multiplicand(("*", 2, "x", "y"))
    ('*', 'x', 'y')
    """
    "*** YOUR CODE HERE ***"


def make_product(a, b):
    """Return the product of the expressions a and b, in a simple form."""
    if a == 0 or b == 0:
        return 0
    if a == 1:
        return b
    if b == 1:
        return a
    if is_number(a) and is_number(b):
        return a * b
    return compound("*", a, b)


def deriv(e, var):
    """Return the derivative of the expression e with respect to the variable var.

    >>> deriv(("*", "x", "y", ("+", "x", 3)), "x")
    ('+', ('*', 'x', 'y'), ('*', 'y', ('+', 'x', 3)))
    >>> deriv(("+", "x", "y", "x", 5), "x")
    2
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
    return error(f"deriv has no rule for {e}")
```

---

## P09. A Table of Codes

*Standard · about 14 minutes · [`p09_a_table_of_codes.py`](p09_a_table_of_codes.py)*

A code gives every symbol a string of bits. This problem stores a code as
an association list: a list of pairs of a symbol and its string of bits.

```python
[("A", "0"), ("B", "10"), ("D", "110"), ("C", "111")]
```

A symbol is a string of one character. No symbol is in a table twice, and
every string of bits has at least one bit.

Write three functions.

- `encode_with(message, table)` returns the string of bits for the string
  `message`: the bits of its symbols, one after the other. Every symbol of
  the message is in the table.
- `is_prefix_code(table)` returns `True` if the table is a prefix code, and
  `False` otherwise. In a prefix code, the string of bits of a symbol is
  never the beginning of the string of another symbol. Two symbols with
  the same string of bits are therefore not a prefix code.
- `decode_with(bits, table)` returns the message that the string `bits`
  stands for. Here the table is a prefix code, and `bits` is what some
  message was encoded to. So the bits can be read in only one way: collect
  bits until they are the string of a symbol.

The table above is the code of the sample tree of the lecture, and with it
the bits `"0110010101110"` stand for `"ADABBCA"`.

The messages of the hidden tests have at most 400 symbols, and the tables
at most 30.

**Restrictions**

- Do not use `dict`.

```python
# Define your helper functions here.


def encode_with(message, table):
    """Return the string of bits for the message in the code of the table.

    >>> sample = [("A", "0"), ("B", "10"), ("D", "110"), ("C", "111")]
    >>> encode_with("ADABBCA", sample)
    '0110010101110'
    >>> encode_with("", sample)
    ''
    """
    "*** YOUR CODE HERE ***"


def is_prefix_code(table):
    """Return True if no string of bits of the table is the beginning of the
    string of another symbol.

    >>> is_prefix_code([("A", "0"), ("B", "10"), ("D", "110"), ("C", "111")])
    True
    >>> is_prefix_code([("A", "0"), ("B", "01"), ("C", "11")])
    False
    """
    "*** YOUR CODE HERE ***"


def decode_with(bits, table):
    """Return the message that the string bits stands for in the prefix code
    of the table.

    >>> sample = [("A", "0"), ("B", "10"), ("D", "110"), ("C", "111")]
    >>> decode_with("0110010101110", sample)
    'ADABBCA'
    >>> decode_with("111", sample)
    'C'
    """
    "*** YOUR CODE HERE ***"
```

---

## P10. Find and Fix: The Simplifier

*Standard · about 15 minutes · [`p10_find_and_fix_the_simplifier.py`](p10_find_and_fix_the_simplifier.py)*

`simplify(e)` is supposed to return an expression in a simpler form that
has the same value as the expression `e`, whatever the values of the
variables are. The expressions have the operators `"+"`, `"-"`, and `"*"`,
each with two operands, and their numbers are integers.

```python
def simplify(e):
    if is_number(e) or is_variable(e):
        return e
    op = operator(e)
    a, b = [simplify(part) for part in operands(e)]
    if is_number(a) and is_number(b):
        return lookup(op, OPERATORS)(a, b)
    if op in ("+", "-") and b == 0:
        return a
    if op in ("+", "-") and a == 0:
        return b
    if op == "*" and (a == 0 or b == 0):
        return 0
    if op == "*" and b == 1:
        return a
    if op == "*" and a == 1:
        return b
    return compound(op, a, b)
```

The function simplifies the two operands first. Then it tries its rules one
after the other, and the first rule that fits gives the result. One of the
rules is not a law of arithmetic, so for some expressions the result does
not have the value of `e`. Do two things.

1. Bind the name `counterexample` to a tuple `(e, env)`: an expression `e`
   and an association list `env` that gives every variable of `e` an
   integer, such that `simplify(e)` and `e` have different values. The
   expression has at most 10 numbers and variables.
2. Write `fixed_simplify(e)`. It follows the same rules in the same order,
   except that the wrong rule is applied only where it is a law of
   arithmetic. Where no rule fits, the result is the compound expression,
   as in `simplify`.

The functions of the lecture and the table of the three operators are
given. The expressions of the hidden tests have at most 300 numbers and
variables, and their operations are nested at most 100 deep.

**Restrictions**

- Your solution must be recursive.

```python
from operator import add, sub, mul


def is_number(e):
    """Return True if the expression e is a number."""
    return isinstance(e, (int, float))


def is_variable(e):
    """Return True if the expression e is a variable."""
    return isinstance(e, str)


def compound(op, *args):
    """Return the compound expression with the operator op and the operands args."""
    return (op,) + args


def operator(e):
    """Return the operator of the compound expression e."""
    return e[0]


def operands(e):
    """Return the tuple of the operands of the compound expression e."""
    return e[1:]


def lookup(key, table):
    """Return the value that the association list table gives for key."""
    for k, value in table:
        if k == key:
            return value
    return None


OPERATORS = [("+", add), ("-", sub), ("*", mul)]

counterexample = (("+", "x", 0), [("x", 1)])


def fixed_simplify(e):
    """Return an expression in a simpler form that has the same value as e.

    >>> fixed_simplify(("+", ("*", 1, "x"), ("*", 0, "y")))
    'x'
    >>> fixed_simplify(("*", ("+", 2, 3), "x"))
    ('*', 5, 'x')
    >>> fixed_simplify(("-", "x", ("-", 4, 4)))
    'x'
    """
    "*** YOUR CODE HERE ***"
```

---

## P11. The Fewest Parentheses

*Intermediate · about 18 minutes · [`p11_the_fewest_parentheses.py`](p11_the_fewest_parentheses.py)*

`to_infix` of the lecture writes an expression in the usual notation, with
parentheses around every compound expression: `((x * y) + 3)`. People leave
out the parentheses that the rules of arithmetic make unnecessary, and
write `x * y + 3`.

Write `show(e)`, which returns the expression `e` as a string in the usual
notation with as few parentheses as possible. The operators are `"+"`,
`"-"`, `"*"`, and `"/"`, each with two operands. There is one space on each
side of an operator, as in `to_infix`, and a number or a variable is
written as `str` writes it. The numbers are not negative.

Python reads such a text by two rules, and your string must lead Python
back to the expression that you were given.

- `*` and `/` are applied before `+` and `-`: `a + b * c` means
  `a + (b * c)`.
- Operators of the same rank are applied from left to right:
  `a - b - c` means `(a - b) - c`, and `a / b * c` means `(a / b) * c`.

So `("-", ("-", "a", "b"), "c")` is written `a - b - c`, but
`("-", "a", ("-", "b", "c"))` needs its parentheses: `a - (b - c)`. The
same holds for `("+", "a", ("+", "b", "c"))`, which is `a + (b + c)`.
Without the parentheses Python would read another expression, although one
with the same value.

The functions of the lecture are given. The expressions of the hidden tests
have at most 300 numbers and variables, and their operations are nested at
most 100 deep.

**Restrictions**

- Do not import anything.
- Do not use `eval`.
- Do not use `exec`.

```python
def is_number(e):
    """Return True if the expression e is a number."""
    return isinstance(e, (int, float))


def is_variable(e):
    """Return True if the expression e is a variable."""
    return isinstance(e, str)


def operator(e):
    """Return the operator of the compound expression e."""
    return e[0]


def operands(e):
    """Return the tuple of the operands of the compound expression e."""
    return e[1:]


def show(e):
    """Return the expression e in the usual notation, with as few
    parentheses as possible.

    >>> show(("+", ("*", "x", "y"), 3))
    'x * y + 3'
    >>> show(("*", ("+", "x", "y"), 3))
    '(x + y) * 3'
    >>> show(("-", ("-", "a", "b"), "c"))
    'a - b - c'
    >>> show(("-", "a", ("-", "b", "c")))
    'a - (b - c)'
    >>> show("x")
    'x'
    """
    "*** YOUR CODE HERE ***"


# Define your helper functions here.
```

---

## P12. Ordered Sets

*Intermediate · about 18 minutes · [`p12_ordered_sets.py`](p12_ordered_sets.py)*

A set of numbers is stored as an ordered list, as in the lecture: the
elements are in increasing order, and no number is in the list twice.
`intersection_ordered` of the lecture walks along both lists at the same
time and never goes back. So its number of steps grows like the sum of the
two lengths, and not like their product.

Write two more operations in the same way.

- `union_ordered(s, t)` returns the ordered set of the numbers that are
  elements of `s` or of `t`.
- `difference_ordered(s, t)` returns the ordered set of the elements of `s`
  that are not elements of `t`.

Both results are ordered lists again, and the lists `s` and `t` stay as
they are.

Some of the hidden tests count how often two elements are compared with
each other. For two sets of 2000 elements, one walk along both lists
compares about 8000 times. The tests allow 16000, and they stop a call
that needs more. A search by halving for every element of `s` compares
about 40000 times, and a search from the front millions of times. Sorting
is not allowed either: the lists are in order already.

The sets of the hidden tests have up to 2000 elements. A recursion that
takes one element at a time would go too deep for them, so walk with a
loop, as `intersection_ordered` does.

**Restrictions**

- Do not use `sorted`.
- Do not use `sort`.
- Do not use `set`.
- Do not use `frozenset`.
- Do not use `dict`.

```python
def union_ordered(s, t):
    """Return the ordered set of the numbers that are in s or in t.

    >>> union_ordered([1, 3, 5, 7], [2, 3, 4, 7, 8])
    [1, 2, 3, 4, 5, 7, 8]
    >>> union_ordered([1, 2], [])
    [1, 2]
    """
    "*** YOUR CODE HERE ***"


def difference_ordered(s, t):
    """Return the ordered set of the elements of s that are not in t.

    >>> difference_ordered([1, 3, 5, 7], [2, 3, 4, 7, 8])
    [1, 5]
    >>> difference_ordered([1, 2], [])
    [1, 2]
    """
    "*** YOUR CODE HERE ***"
```

---

## P13. Sets as Binary Trees

*Intermediate · about 20 minutes · [`p13_sets_as_binary_trees.py`](p13_sets_as_binary_trees.py)*

A search in an ordered list can jump to the middle, because Python reaches
every position of a list in one step. Another representation of sets has
the middle built in: the binary search tree. Such a tree is either empty,
or it has an entry, which is one element of the set, a left branch, and a
right branch. The branches are trees again. All elements in the left branch
are smaller than the entry, and all elements in the right branch are
larger. Here is a tree for the set of 1, 3, 5, 7, 9, and 11. The left
branch of a tree stands below it first and the right branch second, each
two spaces further to the right; `-` is an empty branch, and the empty
branches of 1, 5, and 11 are left out.

```text
7
  3
    1
    5
  9
    -
    11
```

Is 5 in this set? It is smaller than the entry 7, so only the left branch
can hold it: one comparison has ruled out half of the tree.

The data type is given below: the empty tree `EMPTY`, the predicate
`is_empty(t)`, the constructor `make_tree(x, left, right)`, and the
selectors `entry(t)`, `left_branch(t)`, and `right_branch(t)`. Write three
functions above this barrier. The elements are numbers.

- `tree_has(x, t)` returns `True` if `x` is an element of the tree `t`, and
  `False` otherwise. It goes down one path of the tree only.
- `tree_adjoin(x, t)` returns a tree that holds `x` and the elements of
  `t`. If `x` is in `t` already, the result is a tree like `t`. Otherwise
  `x` becomes the entry of a new tree at the bottom, at the place where the
  search for it ended, and everything else keeps its place.
- `tree_elements(t)` returns the list of the elements of `t` in increasing
  order.

Some of the hidden tests replace the six given names by those of another
representation. Others count how often `tree_has` and `tree_adjoin` compare
`x` with an element: in a tree of 1023 elements in which no path is longer
than 10 entries, they allow 40 comparisons. No tree of the tests is more
than 100 entries deep.

**Restrictions**

- Your solution must be recursive.
- Do not use indexing or slicing.

```python
EMPTY = ()


def is_empty(t):
    """Return True if the tree t is empty."""
    return t == ()


def make_tree(x, left, right):
    """Return the tree with the entry x and the two given trees as branches."""
    return (x, left, right)


def entry(t):
    """Return the entry of the tree t, which is not empty."""
    return t[0]


def left_branch(t):
    """Return the left branch of the tree t, which is not empty."""
    return t[1]


def right_branch(t):
    """Return the right branch of the tree t, which is not empty."""
    return t[2]


def tree_has(x, t):
    """Return True if x is an element of the binary search tree t.

    >>> small = make_tree(7, make_tree(3, EMPTY, EMPTY), make_tree(9, EMPTY, EMPTY))
    >>> tree_has(9, small)
    True
    >>> tree_has(5, small)
    False
    """
    "*** YOUR CODE HERE ***"


def tree_adjoin(x, t):
    """Return a binary search tree that holds x and the elements of t.

    >>> tree_adjoin(7, EMPTY)
    (7, (), ())
    >>> tree_adjoin(3, tree_adjoin(7, EMPTY))
    (7, (3, (), ()), ())
    >>> tree_adjoin(7, tree_adjoin(7, EMPTY))
    (7, (), ())
    """
    "*** YOUR CODE HERE ***"


def tree_elements(t):
    """Return the list of the elements of the binary search tree t, in
    increasing order.

    >>> small = make_tree(7, make_tree(3, EMPTY, EMPTY), make_tree(9, EMPTY, EMPTY))
    >>> tree_elements(small)
    [3, 7, 9]
    >>> tree_elements(EMPTY)
    []
    """
    "*** YOUR CODE HERE ***"
```

---

## P14. The Code of Every Symbol

*Intermediate · about 18 minutes · [`p14_the_code_of_every_symbol.py`](p14_the_code_of_every_symbol.py)*

`encode_symbol` of the lecture finds the bits of one symbol. At every node
it asks which branch holds the symbol, and the answer takes a search
through the symbols of a branch. For a long message it is better to walk
through the tree once and to write down the code of every symbol on the
way.

The code trees of the lecture are given: `make_leaf`, `make_code_tree`,
`symbols`, `weight`, `left_branch`, `right_branch`, and `is_leaf`. Write
two functions above this barrier.

- `code_table(t)` returns the code of the tree `t` as an association list:
  the list of the pairs `(symbol, bits)` for all the leaves of `t`, from
  left to right. A step to the left branch is the bit `"0"`, and a step to
  the right branch is the bit `"1"`.
- `total_bits(t)` returns the number of bits of a message in which every
  symbol occurs as often as its weight says: the sum, over all the leaves,
  of the weight of the leaf times the number of bits of its symbol.

For the sample tree of the lecture the table is
`[("A", "0"), ("B", "10"), ("D", "110"), ("C", "111")]`, and the total is
4 * 1 + 2 * 2 + 1 * 3 + 1 * 3 = 14 bits.

Plan a helper function with a second parameter, which says how the walk
came from the root to the tree that the helper works on. If the whole tree
is one leaf, the code of its symbol is the empty string.

Some of the hidden tests replace the seven given functions by functions
that store a code tree in another way. The trees of the hidden tests have
at most 200 leaves, and no leaf is more than 60 steps below the root.

**Restrictions**

- Respect the abstraction barrier: only `make_leaf`, `symbols`, `weight`, `make_code_tree`, `left_branch`, and `right_branch` may use `tree`, `label`, or `branches`.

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


def code_table(t):
    """Return the list of the pairs (symbol, bits) for the leaves of the code
    tree t, from left to right.

    >>> low = make_code_tree(make_leaf("D", 1), make_leaf("C", 1))
    >>> sample = make_code_tree(make_leaf("A", 4),
    ...                         make_code_tree(make_leaf("B", 2), low))
    >>> code_table(sample)
    [('A', '0'), ('B', '10'), ('D', '110'), ('C', '111')]
    >>> code_table(low)
    [('D', '0'), ('C', '1')]
    """
    "*** YOUR CODE HERE ***"


def total_bits(t):
    """Return the sum, over the leaves of the code tree t, of the weight
    times the number of bits of the symbol.

    >>> low = make_code_tree(make_leaf("D", 1), make_leaf("C", 1))
    >>> sample = make_code_tree(make_leaf("A", 4),
    ...                         make_code_tree(make_leaf("B", 2), low))
    >>> total_bits(sample)
    14
    >>> total_bits(low)
    2
    """
    "*** YOUR CODE HERE ***"


# Define your helper functions here.
```

---

## P15. The Coefficients of a Polynomial

*Challenging · about 30 minutes · [`p15_the_coefficients_of_a_polynomial.py`](p15_the_coefficients_of_a_polynomial.py)*

The hour on differentiation left a question open: when are two formulas
the same? `make_sum` could not say. For polynomials in one variable there
is an answer. Multiply everything out and collect the powers of the
variable; two expressions are the same polynomial exactly if they have the
same coefficients.

Write `coefficients(e)`. The expression `e` is built from integers, one
variable, and four kinds of compound expression: sums `("+", a, b)`,
differences `("-", a, b)`, products `("*", a, b)`, and powers
`("**", a, n)`, where the exponent `n` is a non-negative integer and not an
expression. The function returns the list of the coefficients of the
polynomial that `e` stands for. The constant comes first and the
coefficient of the highest power last, so x² + 3x + 2 is `[2, 3, 1]`. The
last number of the list is not 0, with one exception: the list of the
polynomial 0 is `[0]`.

```text
(x + 1) * (x + 2)        [2, 3, 1]
(x + 1) ** 3             [1, 3, 3, 1]
x * x - x ** 2           [0]
```

Plan before you write. The coefficients of a sum come from the coefficients
of its two terms, and the coefficients of a product from those of its two
factors. A power is a product that is repeated. So the problem needs
functions that add and multiply lists of coefficients, and one that removes
zeros from the end of a list.

The functions of the lecture are given. Every variable in `e` has the same
name. In the hidden tests no polynomial has a degree above 40, and no
expression has more than 200 numbers and variables.

**Restrictions**

- Your solution must be recursive.
- Do not import anything.

```python
def is_number(e):
    """Return True if the expression e is a number."""
    return isinstance(e, (int, float))


def is_variable(e):
    """Return True if the expression e is a variable."""
    return isinstance(e, str)


def operator(e):
    """Return the operator of the compound expression e."""
    return e[0]


def operands(e):
    """Return the tuple of the operands of the compound expression e."""
    return e[1:]


def coefficients(e):
    """Return the list of the coefficients of the polynomial that the
    expression e stands for, the constant first.

    >>> coefficients(("*", ("+", "x", 1), ("+", "x", 2)))
    [2, 3, 1]
    >>> coefficients(("**", ("+", "x", 1), 3))
    [1, 3, 3, 1]
    >>> coefficients(("-", ("*", "x", "x"), ("**", "x", 2)))
    [0]
    >>> coefficients(7)
    [7]
    """
    "*** YOUR CODE HERE ***"


# Define your helper functions here.
```

---

## P16. Formulas as People Write Them

*Challenging · about 30 minutes · [`p16_formulas_as_people_write_them.py`](p16_formulas_as_people_write_them.py)*

Section 9 of the lecture moved the operator into the middle,
`("x", "+", 3)`, and the programs above the barrier did not notice. But
every compound expression still had two operands and a tuple of its own:
`(("x", "*", "y"), "+", 3)`. People write less than that. They write
`x * y + 3` and trust the reader to know two rules.

- `*` and `/` are applied before `+` and `-`.
- Operators of the same rank are applied from left to right:
  `a - b - c` means `(a - b) - c`.

In this problem an expression is written as people write it. A compound
expression is a tuple in which operands and operators take turns, such as
`("x", "*", "y", "+", 3)`. It begins and ends with an operand, and it has
at least one operator. An operand is a number, a variable, or a tuple
again, which is read as an expression in parentheses:
`("x", "*", ("y", "+", 3))`. The operators are `"+"`, `"-"`, `"*"`, and
`"/"`.

Write the three functions below the barrier.

- `operator(e)` returns the operator of `e` that is applied last. In
  `("x", "*", "y", "+", 3)` that is `"+"`.
- `operands(e)` returns a tuple of two expressions: what stands in front
  of that operator, and what stands behind it. One item alone is the
  operand itself. Several items are an expression of their own, the tuple
  of these items. So the operands of `("x", "*", "y", "+", 3)` are
  `("x", "*", "y")` and `3`.
- `compound(op, a, b)` returns the expression that applies the operator
  `op` to the expressions `a` and `b`. An operand that is a number or a
  variable becomes one item of the result. An operand that is a tuple
  stays a tuple of its own only if the two rules need parentheses around
  it; otherwise its items go into the result one by one. So
  `compound("+", ("x", "*", "y"), 3)` is `("x", "*", "y", "+", 3)`, but
  `compound("*", ("x", "+", "y"), 3)` is `(("x", "+", "y"), "*", 3)`.

The three functions belong together: `operator` and `operands` must find
`op`, `a`, and `b` again in `compound(op, a, b)`.

Everything else is given, and it is the code of the lecture, word for
word. With your functions it reads and writes the formulas of people:

```text
evaluate(("x", "*", "y", "+", 3), env)           13, for x = 5 and y = 2
to_lisp(("x", "*", "y", "+", 3))                 '(+ (* x y) 3)'
deriv(("x", "*", "x", "+", 3, "*", "x"), "x")    ('x', '+', 'x', '+', 3)
```

`deriv` has rules for sums and products only, as in the lecture.

Plan before you write. Which operator of `a - b * c - d` is applied last,
and how can a program find it? When does an operand of a product need
parentheses, and when does the second operand of a difference?

In the hidden tests, the operands that `compound` is given have no
parentheses that the rules make unnecessary. A tuple has at most 100
operators, and tuples are nested at most 30 deep.

```python
from operator import add, sub, mul, truediv


def error(message):
    """Stop the program with the given message."""
    assert False, message


def is_number(e):
    """Return True if the expression e is a number."""
    return isinstance(e, (int, float))


def is_variable(e):
    """Return True if the expression e is a variable."""
    return isinstance(e, str)


def is_compound(e):
    """Return True if the expression e is a compound expression."""
    return isinstance(e, tuple)


def operator(e):
    """Return the operator of the compound expression e that is applied last.

    >>> operator(("x", "*", "y", "+", 3))
    '+'
    >>> operator(("a", "-", "b", "*", "c"))
    '-'
    >>> operator(("a", "*", ("b", "+", "c")))
    '*'
    """
    "*** YOUR CODE HERE ***"


def operands(e):
    """Return the tuple of the two operands of the operator of e.

    >>> operands(("x", "*", "y", "+", 3))
    (('x', '*', 'y'), 3)
    >>> operands(("a", "-", "b", "-", "c"))
    (('a', '-', 'b'), 'c')
    >>> operands(("a", "*", ("b", "+", "c")))
    ('a', ('b', '+', 'c'))
    """
    "*** YOUR CODE HERE ***"


def compound(op, a, b):
    """Return the expression that applies the operator op to a and b, with
    parentheses only where the rules need them.

    >>> compound("+", ("x", "*", "y"), 3)
    ('x', '*', 'y', '+', 3)
    >>> compound("*", ("x", "+", "y"), 3)
    (('x', '+', 'y'), '*', 3)
    >>> compound("-", "a", ("b", "-", "c"))
    ('a', '-', ('b', '-', 'c'))
    """
    "*** YOUR CODE HERE ***"


# Define your helper functions here.


def lookup(key, table):
    """Return the value that the association list table gives for key.

    If no pair of the table has the key, return None.
    """
    for k, value in table:
        if k == key:
            return value
    return None


OPERATORS = [("+", add), ("-", sub), ("*", mul), ("/", truediv)]


def evaluate(e, env):
    """Return the value of the expression e.

    The association list env gives the values of the variables of e.

    >>> evaluate(("x", "*", "y", "+", 3), [("x", 5), ("y", 2)])
    13
    >>> evaluate((24, "/", 4, "/", 3), [])
    2.0
    """
    if is_number(e):
        return e
    if is_variable(e):
        return lookup(e, env)
    function = lookup(operator(e), OPERATORS)
    arguments = [evaluate(part, env) for part in operands(e)]
    return function(*arguments)


def to_lisp(e):
    """Return the expression e as a string in the notation of Lisp.

    >>> to_lisp(("x", "*", "y", "+", 3))
    '(+ (* x y) 3)'
    >>> to_lisp(("a", "-", "b", "-", "c"))
    '(- (- a b) c)'
    """
    if is_number(e) or is_variable(e):
        return str(e)
    parts = [operator(e)] + [to_lisp(part) for part in operands(e)]
    return "(" + " ".join(parts) + ")"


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
    """Return the sum of the expressions a and b, in a simple form."""
    if a == 0:
        return b
    if b == 0:
        return a
    if is_number(a) and is_number(b):
        return a + b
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
    """Return the product of the expressions a and b, in a simple form."""
    if a == 0 or b == 0:
        return 0
    if a == 1:
        return b
    if b == 1:
        return a
    if is_number(a) and is_number(b):
        return a * b
    return compound("*", a, b)


def deriv(e, var):
    """Return the derivative of the expression e with respect to the variable var.

    >>> deriv(("x", "*", "x", "+", 3, "*", "x"), "x")
    ('x', '+', 'x', '+', 3)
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
    return error(f"deriv has no rule for {e}")
```

---

## P17. Write the Tests: Removing from an Ordered Set

*Standard · about 15 minutes · [`p17_write_the_tests_removing_from_an_ordered_set.py`](p17_write_the_tests_removing_from_an_ordered_set.py)*

A set of integers is stored as an *ordered set*, as in the lecture: a list
of its elements in increasing order, in which no element stands twice.

Somebody has written a function `remove_ordered(x, s)`. It takes an
integer `x` and an ordered set `s`, and it should return the ordered set
of the elements of `s` without `x`. If `x` is not an element of `s`, the
result has the elements of `s`. You do not see this function, and you do
not write it. You write the tests that decide whether it is right.

One test is one call of the given function `expect`. The call
`expect(3, [1, 3, 5], [1, 5])` says: "for the integer 3 and the set
`[1, 3, 5]`, the right result is `[1, 5]`". Write your tests in the body
of `my_tests`, at most 7 of them.

The hidden tests try your tests on several versions of `remove_ordered`.
All of them are wrong: each returns a wrong result, or stops with an
error, for at least one integer and one set. Your tests *catch* a wrong
version if one of them asks for arguments at which the version is wrong.
You earn points for every wrong version that your tests catch.

So do not ask which arguments are typical. Ask where somebody who writes
this function could make a mistake, and put your tests there. The set is
in order: think of the places at which `x` can stand in this order, and
of the sets that the function must be able to take.

- The first argument of `expect` is an integer. The second is an ordered
  set of at most 6 integers, which may be empty, and the third is the
  right result for these two arguments. A test that expects a wrong
  result catches nothing and costs points: it would reject a function
  that is right.
- Only your first 7 tests count. Of two tests with the same integer and
  the same set, only the first counts.

```python
def expect(x, s, result):
    """Say that remove_ordered(x, s) should return result. (Given.)

    Here the function only displays the test. The hidden tests replace it
    by a function that collects your tests.

    >>> expect(3, [1, 3, 5], [1, 5])
    without 3 the set [1, 3, 5] should give [1, 5]
    >>> expect(6, [2, 4, 6, 8], [2, 4, 8])
    without 6 the set [2, 4, 6, 8] should give [2, 4, 8]
    """
    print("without", x, "the set", s, "should give", result)


def my_tests():
    """Test remove_ordered: call expect once for each test, at most 7 times."""
    "*** YOUR CODE HERE ***"
```

---

## P18. Read and Rewrite: A Puzzle on Expressions

*Intermediate · about 25 minutes · [`p18_read_and_rewrite_a_puzzle_on_expressions.py`](p18_read_and_rewrite_a_puzzle_on_expressions.py)*

An expression is a number, a variable, or a compound expression, as in
the lecture. The file below defines a function `puzzle` on expressions.
It is correct, but neither its name nor its docstring says what it
computes. It is also written for one representation only: it takes the
tuples apart with indexes and slices, and it puts new tuples together by
hand.

Read it first. Trace `puzzle(("+", ("+", "a", "b"), "c"))` by hand. Then
ask what the function does with other operators, and with expressions
that are nested more deeply, and say in two sentences what it computes.

Then write `puzzle_above(e)`. It returns the same expression as
`puzzle(e)` for every expression `e`, but it stays above the abstraction
barrier. It tells the kinds of expression apart with `is_number`,
`is_variable`, and `is_compound`, it takes a compound expression apart
with `operator` and `operands`, and it makes every compound expression
with `compound`. Your function has no index and no slice, and it does
not call `puzzle`.

Most of the hidden tests replace the six given functions by those of
another representation, in which a compound expression is not a tuple,
and they look at your result there. `operands` returns a tuple of
the operands in both representations.

The operators of the hidden tests are `+`, `*`, `-`, `/`, and `max`, and
every operation has one operand or more. The expressions are nested at
most 40 deep.

**Restrictions**

- Do not use indexing or slicing.
- Do not use `puzzle`.

```python
def is_number(e):
    """Return True if the expression e is a number."""
    return isinstance(e, (int, float))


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


def puzzle(e):
    """Return an expression that is computed from the expression e.

    >>> puzzle(("+", ("+", "a", "b"), "c"))
    ('+', 'a', 'b', 'c')
    >>> puzzle(("*", 2, ("+", "x", 1)))
    ('*', 2, ('+', 'x', 1))
    """
    if not isinstance(e, tuple):
        return e
    result = e[:1]
    rest = e[1:]
    while rest != ():
        first = puzzle(rest[0])
        rest = rest[1:]
        if e[0] in ("+", "*") and isinstance(first, tuple) and first[0] == e[0]:
            result = result + first[1:]
        else:
            result = result + (first,)
    return result


def puzzle_above(e):
    """Return the expression that puzzle(e) returns, and stay above the barrier.

    >>> puzzle_above(("+", ("+", "a", "b"), "c"))
    ('+', 'a', 'b', 'c')
    >>> puzzle_above(("*", 2, ("+", "x", 1)))
    ('*', 2, ('+', 'x', 1))
    """
    "*** YOUR CODE HERE ***"
```

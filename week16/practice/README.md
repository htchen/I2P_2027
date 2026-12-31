# Week 16 Practice — Review

16 ungraded problems. Work on as many as you can; the examinations use problems of the same style and the same four levels.

## How to work on a problem

1. Open the starter file and read the statement at the top.
2. Replace `"*** YOUR CODE HERE ***"` with your own code. Use only the Python features introduced in the lectures so far.
3. Run the examples in the docstrings:

   ```sh
   python3 -m doctest p01_smallest_multiple.py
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
| 1 | [Smallest Multiple](#p01-smallest-multiple) | Fundamental | 8 | [`p01_smallest_multiple.py`](p01_smallest_multiple.py) |
| 2 | [Abundant, Perfect, or Deficient](#p02-abundant-perfect-or-deficient) | Fundamental | 8 | [`p02_abundant_perfect_or_deficient.py`](p02_abundant_perfect_or_deficient.py) |
| 3 | [The Ruler](#p03-the-ruler) | Fundamental | 8 | [`p03_the_ruler.py`](p03_the_ruler.py) |
| 4 | [The Inverse of a Function](#p04-the-inverse-of-a-function) | Fundamental | 10 | [`p04_the_inverse_of_a_function.py`](p04_the_inverse_of_a_function.py) |
| 5 | [Fix the Flattening](#p05-fix-the-flattening) | Fundamental | 10 | [`p05_fix_the_flattening.py`](p05_fix_the_flattening.py) |
| 6 | [Always True](#p06-always-true) | Standard | 15 | [`p06_always_true.py`](p06_always_true.py) |
| 7 | [Polynomials as Values](#p07-polynomials-as-values) | Standard | 20 | [`p07_polynomials_as_values.py`](p07_polynomials_as_values.py) |
| 8 | [A Spiral Without End](#p08-a-spiral-without-end) | Standard | 15 | [`p08_a_spiral_without_end.py`](p08_a_spiral_without_end.py) |
| 9 | [Fill in the Template](#p09-fill-in-the-template) | Standard | 15 | [`p09_fill_in_the_template.py`](p09_fill_in_the_template.py) |
| 10 | [Find and Fix: A Promise That Works Twice](#p10-find-and-fix-a-promise-that-works-twice) | Standard | 15 | [`p10_find_and_fix_a_promise.py`](p10_find_and_fix_a_promise.py) |
| 11 | [A Pattern Inside Itself](#p11-a-pattern-inside-itself) | Intermediate | 20 | [`p11_a_pattern_inside_itself.py`](p11_a_pattern_inside_itself.py) |
| 12 | [Three New Rules](#p12-three-new-rules) | Intermediate | 20 | [`p12_three_new_rules.py`](p12_three_new_rules.py) |
| 13 | [From an Outline to a Tree](#p13-from-an-outline-to-a-tree) | Intermediate | 25 | [`p13_from_an_outline_to_a_tree.py`](p13_from_an_outline_to_a_tree.py) |
| 14 | [Rows by a Rule](#p14-rows-by-a-rule) | Intermediate | 25 | [`p14_rows_by_a_rule.py`](p14_rows_by_a_rule.py) |
| 15 | [A Language for the Turtle](#p15-a-language-for-the-turtle) | Challenging | 35 | [`p15_a_language_for_the_turtle.py`](p15_a_language_for_the_turtle.py) |
| 16 | [A Compiler for a Small Machine](#p16-a-compiler-for-a-small-machine) | Challenging | 35 | [`p16_a_compiler_for_a_small_machine.py`](p16_a_compiler_for_a_small_machine.py) |

---

## P01. Smallest Multiple

*Fundamental · about 8 minutes · [`p01_smallest_multiple.py`](p01_smallest_multiple.py)*

2520 is the smallest positive integer that each of the numbers 1, 2, ..., 10
divides without a remainder.

Write `smallest_multiple(n)`. It returns the smallest positive integer
that every integer from 1 to `n` divides. `n` is a positive integer.

Trying 1, 2, 3, ... until a number fits is far too slow: the answer for
`n` = 40 has 16 digits. Build the answer step by step, as the loops of
Week 3 do. Suppose that `m` is the answer for the numbers from 1 to
`k` - 1. Then the answer for the numbers from 1 to `k` is the smallest
common multiple of `m` and `k`, and that is the product of the two
numbers divided by their greatest common divisor.

Write the function for the greatest common divisor yourself: it is
Euclid's algorithm of Week 3.

**Restrictions**

- Do not import anything.

```python
def smallest_multiple(n):
    """Return the smallest positive integer that every integer from 1 to n divides.

    >>> smallest_multiple(10)
    2520
    >>> smallest_multiple(6)
    60
    >>> smallest_multiple(1)
    1
    >>> smallest_multiple(40)
    5342931457063200
    """
    "*** YOUR CODE HERE ***"
```

---

## P02. Abundant, Perfect, or Deficient

*Fundamental · about 8 minutes · [`p02_abundant_perfect_or_deficient.py`](p02_abundant_perfect_or_deficient.py)*

The *proper divisors* of a positive integer `n` are the positive integers
that are smaller than `n` and divide `n` without a remainder. The proper
divisors of 12 are 1, 2, 3, 4, and 6.

Since antiquity, numbers have been sorted into three kinds by the sum of
their proper divisors.

- A number is **perfect** if the sum is equal to the number:
  6 = 1 + 2 + 3.
- It is **abundant** if the sum is larger than the number:
  for 12 the sum is 16.
- It is **deficient** if the sum is smaller than the number:
  for 8 the sum is 1 + 2 + 4 = 7.

Write `kind_of(n)`, which returns the string `"perfect"`, `"abundant"`,
or `"deficient"` for a positive integer `n`. The number 1 has no proper
divisor, so its sum is 0.

The numbers of the tests are at most 100000.

**Restrictions**

- Do not import anything.

```python
def kind_of(n):
    """Return "perfect", "abundant", or "deficient" for the positive integer n.

    >>> kind_of(6)
    'perfect'
    >>> kind_of(12)
    'abundant'
    >>> kind_of(8)
    'deficient'
    >>> kind_of(1)
    'deficient'
    """
    "*** YOUR CODE HERE ***"
```

---

## P03. The Ruler

*Fundamental · about 8 minutes · [`p03_the_ruler.py`](p03_the_ruler.py)*

Look at the marks of a ruler. The shortest marks stand at every second
place. Between them stand marks of the next length, at every second place
that is left, and so on:

```text
1 2 1 3 1 2 1 4 1 2 1 3 1 2 1
```

The pattern contains itself. The row for the length 4 is the row for the
length 3, then a 4, and then the row for the length 3 once more.

Write the recursive function `ruler(n)`, which returns the row for the
length `n` as a string of digits, without spaces. `n` is an integer from
0 to 9. The row for the length 0 is the empty string.

The function needs the row for `n` - 1 twice. Do not compute it twice:
call once and name the value, as the lecture does with `small`.

**Restrictions**

- Your solution must be recursive.
- Do not import anything.

```python
def ruler(n):
    """Return the marks of a ruler up to the length n, as a string of digits.

    >>> ruler(1)
    '1'
    >>> ruler(2)
    '121'
    >>> ruler(3)
    '1213121'
    >>> ruler(4)
    '121312141213121'
    >>> ruler(0)
    ''
    """
    "*** YOUR CODE HERE ***"
```

---

## P04. The Inverse of a Function

*Fundamental · about 10 minutes · [`p04_the_inverse_of_a_function.py`](p04_the_inverse_of_a_function.py)*

The function `square` takes 5 to 25. The question in the other direction
is: which number does `square` take to 25? A function that answers such
questions for a function `f` is an *inverse* of `f`.

Write `inverse(f)`. `f` is a function that takes an integer that is not
negative and returns a number. It never goes down: `f(0)` <= `f(1)` <=
`f(2)` <= ..., and it grows beyond every number.

`inverse(f)` returns a function of one argument `y`. That function
returns the smallest integer `x` >= 0 for which `f(x)` >= `y`.

For `square`, the inverse takes 25 to 5. It takes 26 to 6, because
`square(5)` is still smaller than 26. So it is the square root, rounded
up.

`inverse(f)` itself must not call `f`: the work begins when the function
that it returns is called. In the tests the answer `x` is at most 100000,
so the search may try 0, 1, 2, ... one after the other.

**Restrictions**

- Do not import anything.

```python
def inverse(f):
    """Return the function that takes y to the smallest x >= 0 with f(x) >= y.

    >>> root = inverse(lambda x: x * x)
    >>> root(25)
    5
    >>> root(26)
    6
    >>> root(0)
    0
    >>> inverse(lambda x: 2 ** x)(1000)
    10
    >>> inverse(lambda x: 3 * x + 1)(10)
    3
    """
    "*** YOUR CODE HERE ***"
```

---

## P05. Fix the Flattening

*Fundamental · about 10 minutes · [`p05_fix_the_flattening.py`](p05_fix_the_flattening.py)*

The items of a *nested list* are atoms and nested lists. An atom is any
value that is not a list: a number, a string, a tuple.

`flatten(x)` should return the list of the atoms of the nested list `x`,
from left to right, whatever their depth. For
`[1, [2, [3, 4]], 5]` that is `[1, 2, 3, 4, 5]`. The result is a new
list, and `x` is not changed.

The function below is written in the style of Week 8: look at the first
item, and call the function for the rest. It stops with an error for
every list, and that is not its only mistake. Find the mistakes and
repair them.

The lists of the tests have at most 300 items each, and they are nested
at most 100 deep.

```python
def flatten(x):
    """Return the list of the atoms of the nested list x, from left to right.

    >>> flatten([1, [2, [3, 4]], 5])
    [1, 2, 3, 4, 5]
    >>> flatten([[1, 2], [3, 4]])
    [1, 2, 3, 4]
    >>> flatten([])
    []
    >>> flatten(["ab", ["cd"]])
    ['ab', 'cd']
    """
    if not isinstance(x[0], list):
        return [x[0]] + flatten(x[1:])
    return [flatten(x[0])] + flatten(x[1:])
```

---

## P06. Always True

*Standard · about 15 minutes · [`p06_always_true.py`](p06_always_true.py)*

"It rains or it does not rain" is true whatever the weather is. A
sentence of logic that is true in every case is called a *tautology*.

An expression of logic is written as in Week 9. It is

- `True` or `False`;
- a string, which is a name that stands for a truth value;
- `("not", a)`, which is true if `a` is false;
- `("and", a, b)`, which is true if both `a` and `b` are true;
- `("or", a, b)`, which is true if at least one of `a` and `b` is true;
- `("implies", a, b)`, which is false only if `a` is true and `b` is
  false;
- `("same", a, b)`, which is true if `a` and `b` have the same truth
  value.

Here `a` and `b` are expressions again.

Write `always_true(e, names)`. `e` is an expression, and `names` is a list
of different names. Every name of `e` is in the list, and the list may
hold names that `e` does not use. The function returns `True` if `e` is
true for every way of giving each name the value `True` or `False`, and
`False` otherwise.

With `n` names there are `2 ** n` ways. The tests have at most 10 names.

Two ideas of the course meet here. Finding the truth value of an
expression, when the values of its names are known, is the evaluator of
Week 9. Going through all the ways is the tree recursion of Week 8: the
first name is true or it is false, and in both cases the same question is
left for the other names.

**Restrictions**

- Do not import anything.

```python
def always_true(e, names):
    """Return True if the expression e is true for all truth values of the names.

    >>> always_true(("or", "rain", ("not", "rain")), ["rain"])
    True
    >>> always_true(("or", "p", "q"), ["p", "q"])
    False
    >>> always_true(("implies", ("and", "p", "q"), "p"), ["p", "q"])
    True
    >>> left = ("not", ("and", "p", "q"))
    >>> right = ("or", ("not", "p"), ("not", "q"))
    >>> always_true(("same", left, right), ["p", "q"])
    True
    >>> always_true(("implies", "p", "q"), ["p", "q"])
    False
    """
    "*** YOUR CODE HERE ***"
```

---

## P07. Polynomials as Values

*Standard · about 20 minutes · [`p07_polynomials_as_values.py`](p07_polynomials_as_values.py)*

A polynomial is written down by its coefficients. The list `[3, 0, 2]`
stands for `3 + 0 * x + 2 * x ** 2`: item `k` is the coefficient of
`x ** k`. Write the class `Polynomial`.

- `Polynomial(coefficients)` takes a list of integers. Zeros at the end
  of the list say nothing: `[3, 0, 2, 0, 0]` stands for the same
  polynomial as `[3, 0, 2]`. The constructor keeps the **invariant** of
  the class: the attribute `coefficients` is a list whose last item is
  not 0. For the polynomial zero it is the empty list.
- The object has a list of its own. If the list that was given to the
  constructor is changed later, the polynomial stays as it is.
- The display is the expression that makes the polynomial from its
  attribute, as in `Polynomial([3, 0, 2])`.
- `p.degree()` returns the highest power whose coefficient is not 0,
  and -1 for the polynomial zero.
- `p.value(x)` returns the value of the polynomial for the number `x`.
- Two polynomials are equal if they have the same coefficients.
- `p + q` and `p * q` are the sum and the product. Each returns a new
  polynomial, and `p` and `q` stay as they are.

A polynomial is a value, as a picture is in the lecture: no method
changes one. The invariant is what makes the short test for equality
right, and every method may rely on it, because the constructor is the
only place where the attribute is set.

**Restrictions**

- Do not import anything.

```python
class Polynomial:
    """A polynomial with integer coefficients.

    >>> p = Polynomial([1, 2])
    >>> q = Polynomial([1, -2, 0])
    >>> q
    Polynomial([1, -2])
    >>> p * q
    Polynomial([1, 0, -4])
    >>> p + q
    Polynomial([2])
    >>> (p * q).degree(), (p + q).degree()
    (2, 0)
    >>> Polynomial([3, 0, 2]).value(10)
    203
    >>> p + Polynomial([-1, -2]) == Polynomial([])
    True
    """

    def __init__(self, coefficients):
        "*** YOUR CODE HERE ***"

    def __repr__(self):
        "*** YOUR CODE HERE ***"

    def degree(self):
        """Return the highest power whose coefficient is not 0, or -1."""
        "*** YOUR CODE HERE ***"

    def value(self, x):
        """Return the value of the polynomial for the number x."""
        "*** YOUR CODE HERE ***"

    def __eq__(self, other):
        "*** YOUR CODE HERE ***"

    def __add__(self, other):
        "*** YOUR CODE HERE ***"

    def __mul__(self, other):
        "*** YOUR CODE HERE ***"
```

---

## P08. A Spiral Without End

*Standard · about 15 minutes · [`p08_a_spiral_without_end.py`](p08_a_spiral_without_end.py)*

The turtle of the lecture walks a spiral that never ends. It starts on
the square (0, 0) and looks to the right. It walks 1 square and turns
right, walks 1 square and turns right, then 2 squares and a turn, 2
squares and a turn, then 3 and 3, 4 and 4, and so on:

```text
  (-1,-1)  ( 0,-1)  ( 1,-1)  ( 2,-1)          7 --- 8 --- 9 --- 10
  (-1, 0)  ( 0, 0)  ( 1, 0)  ( 2, 0)          |                  |
  (-1, 1)  ( 0, 1)  ( 1, 1)  ( 2, 1)          6     1 --- 2     11
                                              |           |      |
                                              5 --- 4 --- 3     12
```

As in the lecture, `x` grows to the right and `y` grows downwards, and a
turn to the right takes the direction `(dx, dy)` to `(-dy, dx)`.

Write the generator function `spiral()`. It yields every square that the
turtle stands on, as a tuple `(x, y)`, in the order of the walk. The
first one is `(0, 0)`. The walk has no end, so the generator has none.

The turtle of the lecture keeps a set of all its marks. Do not do that
here: a generator that has no end must not keep what it has yielded. A
few numbers are all the state that the walk needs.

The file gives you `take`, to look at the beginning of the walk.

**Restrictions**

- Do not import anything.
- Do not use the class statement.

```python
def take(n, iterable):
    """Return a list of the first n items of the iterable. (Given.)"""
    return [item for _, item in zip(range(n), iterable)]


def spiral():
    """Yield the squares of an endless spiral around (0, 0), as tuples (x, y).

    >>> take(4, spiral())
    [(0, 0), (1, 0), (1, 1), (0, 1)]
    >>> take(12, spiral())[4:]
    [(-1, 1), (-1, 0), (-1, -1), (0, -1), (1, -1), (2, -1), (2, 0), (2, 1)]
    >>> walk = spiral()
    >>> next(walk), next(walk)
    ((0, 0), (1, 0))
    """
    "*** YOUR CODE HERE ***"
```

---

## P09. Fill in the Template

*Standard · about 15 minutes · [`p09_fill_in_the_template.py`](p09_fill_in_the_template.py)*

A *template* is a text with gaps. A gap is a name in braces:

```text
Dear {name}, your train leaves at {time} from platform {platform}.
```

Write `fill(template, values)`. `values` is a dictionary. The function
returns the text of the template in which every gap is replaced by
`str(values[name])`, where `name` is the text between the two braces.
Everything outside the gaps stays as it is.

The template is a small language, and `fill` is its interpreter. Its
rules:

- The template is read once, from left to right. What has been filled in
  is not read again: a value may contain braces, and they are kept as
  they are.
- The name of a gap is everything between its braces, spaces included.
- A name that is no key of the dictionary is a mistake of the caller.
  The `KeyError` of the dictionary is the right exception for it: do not
  handle it.
- The braces must match. A `{` inside a gap, a `}` outside a gap, and a
  gap that is still open at the end of the text are mistakes of the
  template. For each of them, raise a `ValueError` with the message
  `"braces do not match"`.

No template of the tests has mistakes of both kinds. The dictionary is
not changed.

**Restrictions**

- Do not import anything.

```python
def fill(template, values):
    """Return the text of the template with every gap {name} filled in.

    >>> fill("Dear {name}, you owe {amount} dollars.", {"name": "Ada", "amount": 5})
    'Dear Ada, you owe 5 dollars.'
    >>> fill("{x} + {x} = {sum}", {"x": 2, "sum": 4})
    '2 + 2 = 4'
    >>> fill("no gaps here", {})
    'no gaps here'
    >>> fill("{a}", {"a": "{b}", "b": "never"})
    '{b}'
    >>> fill("{a", {"a": 1})
    Traceback (most recent call last):
      ...
    ValueError: braces do not match
    """
    "*** YOUR CODE HERE ***"
```

---

## P10. Find and Fix: A Promise That Works Twice

*Standard · about 15 minutes · [`p10_find_and_fix_a_promise.py`](p10_find_and_fix_a_promise.py)*

A promise computes its value when the value is needed for the first
time, and never again (Week 13). `make_promise(compute)` is supposed to
return the promise as a function without parameters. Its first call
returns `compute()`, and every later call returns that same value and
calls nothing.

The version of the lecture has two state variables. Somebody found that
one is enough:

```python
def make_promise(compute):
    value = None

    def force():
        nonlocal value
        if not value:
            value = compute()
        return value

    return force
```

For many functions `compute` this promise is right. For others it does
the work again at every call. Do two things.

1. Bind the name `counterexample` to a function without parameters for
   which the promise is wrong: if the promise of
   `make_promise(counterexample)` is called three times, `counterexample`
   is called more than once. Your function returns the same value at
   every call, and it does nothing else: it prints nothing and changes
   nothing.
2. Write `fixed_make_promise(compute)`, which is right for every function
   `compute`, whatever value it returns.

**Restrictions**

- Do not import anything.

```python
counterexample = lambda: 6 * 7


def fixed_make_promise(compute):
    """Return a function without parameters. Its first call returns compute(), and
    every later call returns that same value and calls nothing.

    >>> def loud():
    ...     print("working")
    ...     return 0
    >>> p = fixed_make_promise(loud)
    >>> p()
    working
    0
    >>> p()
    0
    >>> fixed_make_promise(lambda: [1, 2])()
    [1, 2]
    """
    "*** YOUR CODE HERE ***"
```

---

## P11. A Pattern Inside Itself

*Intermediate · about 20 minutes · [`p11_a_pattern_inside_itself.py`](p11_a_pattern_inside_itself.py)*

The triangle and the carpet of the lecture follow one plan. Take a small
pattern, and put a copy of the whole picture into every place of the
pattern that is marked. Then do the same with the result.

Write `fractal(pattern, n)`. `pattern` is a list of strings of the same
length, the rows of the pattern. A character that is not a space marks a
place. `n` is an integer that is not negative.

- `fractal(pattern, 0)` is the picture of one character, `picture("#")`.
- For `n` > 0, let `small` be `fractal(pattern, n - 1)`. The result has
  one part for every character of the pattern, in the arrangement of the
  pattern: the picture `small` for a place that is marked, and a blank
  picture of the size of `small` for a space.

The pattern `["###", "# #", "###"]` gives the carpet of the lecture, and
`["# ", "##"]` gives a triangle:

```text
fractal(["# ", "##"], 1)     fractal(["# ", "##"], 2)     fractal(["# ", "##"], 3)

#                            #                            #
##                           ##                           ##
                             # #                          # #
                             ####                         ####
                                                          #   #
                                                          ##  ##
                                                          # # # #
                                                          ########
```

The file gives you the pictures of the first hour of the lecture. Stay
above their barrier: make and combine pictures with `picture`, `blank`,
`width`, `height`, `beside`, and `above`, and do not look inside a
picture. The pattern is not a picture. It is a list of strings, and you
may go through it as you like.

The hidden tests also run your function with the second representation
of the lecture, in which a picture is a rule. There a picture can be
larger than any memory: the tests go up to `n` = 30. So call
`fractal(pattern, n - 1)` once, and name its value.

```python
def picture(*lines):
    """Return the picture with these lines, from top to bottom. (Given.)"""
    longest = max([len(line) for line in lines])
    return tuple([line + " " * (longest - len(line)) for line in lines])


def blank(w, h):
    """Return a picture of w columns and h rows that shows nothing. (Given.)"""
    return tuple([" " * w for _ in range(h)])


def width(p):
    """Return the number of columns of the picture p. (Given.)"""
    return len(p[0])


def height(p):
    """Return the number of rows of the picture p. (Given.)"""
    return len(p)


def beside(p, q):
    """Return the picture with p on the left and q on the right. The tops are level.
    (Given.)"""
    h = max(height(p), height(q))
    left = p + blank(width(p), h - height(p))
    right = q + blank(width(q), h - height(q))
    return tuple([a + b for a, b in zip(left, right)])


def above(p, q):
    """Return the picture with p on top of q. The left sides are level. (Given.)"""
    w = max(width(p), width(q))
    return tuple([row + " " * (w - len(row)) for row in p + q])


def show(p):
    """Print the picture p. (Given.)"""
    for row in p:
        print(row.rstrip())


def fractal(pattern, n):
    """Return the picture that has the pattern inside itself, n levels deep.

    >>> fractal(["###", "# #", "###"], 1)
    ('###', '# #', '###')
    >>> fractal(["# ", "##"], 2)
    ('#   ', '##  ', '# # ', '####')
    >>> fractal(["# #"], 2)
    ('# #   # #',)
    >>> fractal(["###", "# #", "###"], 0)
    ('#',)
    >>> show(fractal([" # ", "###", " # "], 2))
        #
       ###
        #
     #  #  #
    #########
     #  #  #
        #
       ###
        #
    """
    "*** YOUR CODE HERE ***"
```

---

## P12. Three New Rules

*Intermediate · about 20 minutes · [`p12_three_new_rules.py`](p12_three_new_rules.py)*

In the second representation of the lecture a picture is a tuple of
three things: its width, its height, and a rule. The rule is a function
of a column `x` and a row `y`, counted from 0 from the top left corner,
and it returns the character that stands there. The file gives you this
representation. Nothing is computed when such a picture is made, so a
picture may be far larger than the memory of the computer.

Add three functions to the data type. Each takes pictures and returns a
picture, and each makes a new rule that asks the old ones with
`char_at`.

- `scaled(p, k)` returns `p` enlarged `k` times: every character of `p`
  becomes a square of `k` columns and `k` rows of that character. `k` is
  a positive integer.
- `quarter_turn(p)` returns `p` turned by a quarter of a circle to the
  right, as the hand of a clock turns. The left column of `p`, read from
  the bottom to the top, becomes the top row of the result.
- `overlay(p, q)` returns `q` laid on top of `p`, with the top left
  corners together. It shows the character of `q` wherever `q` has a
  character that is not a space, and the character of `p` everywhere
  else. It is as wide as the wider of the two pictures and as high as the
  higher one.

```text
p            scaled(p, 2)     quarter_turn(p)     overlay(p, picture(" X", "Y"))

ab           aabb             eca                 aX
cd           aabb             fdb                 Yd
ef           ccdd                                 ef
             ccdd
             eeff
             eeff
```

Two things to take care of:

- Do not make the rows of a picture in these functions. The pictures of
  the tests have up to two thousand million columns, and a function that
  calls `rows` for one of them never comes to an end.
- For one character, a new rule asks each of the old pictures at most
  once. A rule that asks twice doubles the work with every layer of
  pictures, as a function does that makes the same recursive call twice.

**Restrictions**

- Do not import anything.

```python
def picture(*lines):
    """Return the picture with these lines, from top to bottom. (Given.)"""
    longest = max([len(line) for line in lines])

    def at(x, y):
        if x < len(lines[y]):
            return lines[y][x]
        return " "
    return (longest, len(lines), at)


def blank(w, h):
    """Return a picture of w columns and h rows that shows nothing. (Given.)"""
    return (w, h, lambda x, y: " ")


def width(p):
    """Return the number of columns of the picture p. (Given.)"""
    return p[0]


def height(p):
    """Return the number of rows of the picture p. (Given.)"""
    return p[1]


def char_at(p, x, y):
    """Return the character of p in column x of row y, and a space outside p.
    (Given.)"""
    if 0 <= x < width(p) and 0 <= y < height(p):
        return p[2](x, y)
    return " "


def beside(p, q):
    """Return the picture with p on the left and q on the right. (Given.)"""
    w = width(p)

    def at(x, y):
        if x < w:
            return char_at(p, x, y)
        return char_at(q, x - w, y)
    return (w + width(q), max(height(p), height(q)), at)


def above(p, q):
    """Return the picture with p on top of q. (Given.)"""
    h = height(p)

    def at(x, y):
        if y < h:
            return char_at(p, x, y)
        return char_at(q, x, y - h)
    return (max(width(p), width(q)), h + height(q), at)


def window(p, left, top, w, h):
    """Return the part of p that is w columns wide and h rows high and whose top left
    corner is in column left of row top. (Given.)"""
    return (w, h, lambda x, y: char_at(p, left + x, top + y))


def rows(p):
    """Return the rows of the picture p, from top to bottom, as a tuple of strings.
    (Given.)"""
    return tuple(["".join([char_at(p, x, y) for x in range(width(p))])
                  for y in range(height(p))])


def show(p):
    """Print the picture p. (Given.)"""
    for row in rows(p):
        print(row.rstrip())


def scaled(p, k):
    """Return the picture p enlarged k times.

    >>> rows(scaled(picture("ab", "c"), 2))
    ('aabb', 'aabb', 'cc  ', 'cc  ')
    >>> width(scaled(picture("ab", "c"), 3)), height(scaled(picture("ab", "c"), 3))
    (6, 6)
    """
    "*** YOUR CODE HERE ***"


def quarter_turn(p):
    """Return the picture p turned by a quarter of a circle to the right.

    >>> rows(quarter_turn(picture("ab", "cd", "ef")))
    ('eca', 'fdb')
    >>> rows(quarter_turn(quarter_turn(picture("ab", "cd", "ef"))))
    ('fe', 'dc', 'ba')
    """
    "*** YOUR CODE HERE ***"


def overlay(p, q):
    """Return the picture q laid on top of the picture p.

    >>> rows(overlay(picture("ab", "cd", "ef"), picture(" X", "Y")))
    ('aX', 'Yd', 'ef')
    >>> rows(overlay(picture("ab"), picture("  X", " Y")))
    ('abX', ' Y ')
    """
    "*** YOUR CODE HERE ***"
```

---

## P13. From an Outline to a Tree

*Intermediate · about 25 minutes · [`p13_from_an_outline_to_a_tree.py`](p13_from_an_outline_to_a_tree.py)*

`outline` of the lecture turns a tree into a picture: every label on a
row of its own, and every branch two columns further to the right than
its tree.

```text
Ada
  Ben
    Dan
    Eve
  Cy
    Fay
```

This problem goes the other way. Write `tree_from_outline(lines)`.
`lines` is a list of strings, the rows of such an outline from top to
bottom, without the spaces at their ends. The function returns the tree,
made with `tree` of the module `sicp`. Every label of the tree is a
string.

- The first row holds the label of the root and does not begin with a
  space.
- A row that begins with two spaces more than the row of a tree is a
  branch of that tree, if no row between them begins with as few spaces
  as the tree, or with fewer.
- A label is not empty, and it has no space at its beginning or at its
  end. It may have spaces inside.

Every list of the tests is a correct outline of one tree. A tree may
have a few thousand branches, and its labels may be up to 150 levels
deep.

Turning a text that shows a structure into the structure itself is what
`read_from` did in Week 14. There the parentheses said where a part
begins and ends. Here the spaces at the beginning of a row say it, as
they do in a Python program.

```python
from sicp import tree, label, branches, is_leaf


def tree_from_outline(lines):
    """Return the tree that the rows of the outline describe.

    >>> tree_from_outline(["Ada", "  Ben", "  Cy"])
    tree('Ada', [tree('Ben'), tree('Cy')])
    >>> lines = ["Ada", "  Ben", "    Dan", "    Eve", "  Cy", "    Fay"]
    >>> staff = tree_from_outline(lines)
    >>> staff
    tree('Ada', [tree('Ben', [tree('Dan'), tree('Eve')]), tree('Cy', [tree('Fay')])])
    >>> [label(b) for b in branches(staff)]
    ['Ben', 'Cy']
    >>> tree_from_outline(["alone"])
    tree('alone')
    """
    "*** YOUR CODE HERE ***"
```

---

## P14. Rows by a Rule

*Intermediate · about 25 minutes · [`p14_rows_by_a_rule.py`](p14_rows_by_a_rule.py)*

In section 9 of the lecture a generator made the rows of a triangle from
the top down: every row came from the row above it. Here the rule that
makes a row is a parameter.

A row is a string of stars and spaces. In the next row, what stands at a
place depends on three places of the row above: the place to the left,
the place straight above, and the place to the right. A place outside
the row counts as a space. Three places that are a star or a space make
eight cases, and a rule says for each case whether the new place gets a
star.

A rule is given as one integer from 0 to 255. Read the three places as a
number in binary notation, with 1 for a star: the left place counts 4,
the place above counts 2, and the right place counts 1. This number `k`
is from 0 to 7. The new place gets a star if digit number `k` of the
rule, in binary notation, is 1: that is, if `rule // 2 ** k % 2` is 1.

For example, the rule 90 is 01011010 in binary notation. Its digits 1,
3, 4, and 6 are 1, and these are the cases in which exactly one of the
places to the left and to the right has a star.

```text
left, above, right    * * *   * * .   * . *   * . .   . * *   . * .   . . *   . . .
k                       7       6       5       4       3       2       1       0
rule 90                 .       *       .       *       *       .       *       .
```

Write the generator function `automaton(rule, first)`. `first` is the
first row, a string of stars and spaces that is not empty. The generator
yields `first`, then the row that the rule makes from it, then the row
that the rule makes from that one, and so on without end. Every row is
as long as the first.

The file gives you `take`, to look at the first rows.

**Restrictions**

- Do not import anything.

```python
def take(n, iterable):
    """Return a list of the first n items of the iterable. (Given.)"""
    return [item for _, item in zip(range(n), iterable)]


def automaton(rule, first):
    """Yield the row first, and then without end the row that the rule makes from the
    row before.

    >>> take(4, automaton(90, "   *   "))
    ['   *   ', '  * *  ', ' *   * ', '* * * *']
    >>> take(3, automaton(254, "  *  "))
    ['  *  ', ' *** ', '*****']
    >>> for row in take(5, automaton(30, "    *    ")):
    ...     print(row.rstrip())
        *
       ***
      **  *
     ** ****
    **  *   *
    """
    "*** YOUR CODE HERE ***"
```

---

## P15. A Language for the Turtle

*Challenging · about 35 minutes · [`p15_a_language_for_the_turtle.py`](p15_a_language_for_the_turtle.py)*

The turtle of the lecture gets a language of its own. A program is a
text of words. Spaces and new lines separate the words. The brackets `[`
and `]` are words too, also when no space stands next to them.

- `forward` N: walk N squares in the direction of the turtle. N is a whole
  number that is not negative.
- `right` and `left`: turn by a quarter of a circle.
- `up` and `down`: lift the pen, or put it down. With the pen up the turtle
  walks without marking. Putting the pen down marks nothing by itself.
- `repeat` N `[` ... `]`: run the commands between the brackets N times.
- `to` NAME `[` ... `]`: define a command. From now on the word NAME runs
  the commands between the brackets.
- NAME: run the commands of the definition of that name.

The commands between two brackets are a *block*. A block may hold every
command except `to`, also `repeat` with a block of its own, to any
depth. A definition stands outside all blocks. A name is looked up when
its command is run, not when the block that holds it is read. So a block
may use a name that is defined later in the text, and a new definition of
a name replaces the old one for every command that runs afterwards.

Write `draw(program)`. It runs the program with a new turtle and returns
the picture of its marks, `marked(turtle.marks)`. The file gives you the
class `Turtle` and the function `marked`. A new turtle stands on the
square (0, 0), looks to the right, has its pen down, and has marked the
square on which it stands.

Every program of the tests is correct, and no command of a program runs
itself. Blocks are nested at most 50 deep.

This is an interpreter, and it has the two parts of Week 14. A reader
turns the words into a structure in which every block is one thing, and
an evaluator walks over that structure. The reader of Week 14 will tell
you how to find the end of a block that has blocks inside.

**Restrictions**

- Do not import anything.

```python
class Turtle:
    """A turtle on squared paper. It marks the squares that it walks onto while its
    pen is down. (Given.)"""

    def __init__(self):
        self.x, self.y = 0, 0
        self.dx, self.dy = 1, 0
        self.pen = True
        self.marks = {(0, 0)}

    def forward(self, steps):
        """Walk the number of steps in the direction of the turtle."""
        for _ in range(steps):
            self.x = self.x + self.dx
            self.y = self.y + self.dy
            if self.pen:
                self.marks.add((self.x, self.y))

    def turn_right(self):
        """Turn the turtle by a quarter of a circle to the right."""
        self.dx, self.dy = -self.dy, self.dx

    def turn_left(self):
        """Turn the turtle by a quarter of a circle to the left."""
        self.dx, self.dy = self.dy, -self.dx


def marked(squares):
    """Return the picture of a set of squares (x, y), as a tuple of rows: a star for
    every square of the set, in the smallest rectangle that holds them all. (Given.)"""
    xs = [x for x, y in squares]
    ys = [y for x, y in squares]
    return tuple(["".join(["*" if (x, y) in squares else " "
                           for x in range(min(xs), max(xs) + 1)])
                  for y in range(min(ys), max(ys) + 1)])


def show(p):
    """Print the picture p. (Given.)"""
    for row in p:
        print(row.rstrip())


def draw(program):
    """Run the program for the turtle, and return the picture of its marks.

    >>> draw("forward 2 right forward 1")
    ('***', '  *')
    >>> draw("repeat 4 [ forward 2 right ]")
    ('***', '* *', '***')
    >>> show(draw("repeat 3 [forward 2 right forward 2 left]"))
    ***
      *
      ***
        *
        ***
          *
          *
    >>> show(draw("to side [ forward 3 right ]  to box [ repeat 4 [ side ] ]  box"))
    ****
    *  *
    *  *
    ****
    >>> draw("up forward 2 down forward 2")
    ('*  **',)
    """
    "*** YOUR CODE HERE ***"
```

---

## P16. A Compiler for a Small Machine

*Challenging · about 35 minutes · [`p16_a_compiler_for_a_small_machine.py`](p16_a_compiler_for_a_small_machine.py)*

An interpreter walks over the tree of an expression every time the
expression is evaluated. A *compiler* walks over the tree once. It
writes a program for a simpler machine, and that machine does the rest,
as often as one likes. This is the last step of the course, and the
first step of the next one.

**The machine.** The file gives you `run_machine(program, memory)`. A
program is a list of instructions, and an instruction is a tuple. The
machine has a stack of numbers, which is empty at the beginning, and it
carries out the instructions one after the other. `memory` is a
dictionary that gives the values of names.

- `("push", n)` puts the number `n` on the stack.
- `("load", name)` puts the value of the name on the stack.
- `("add",)`, `("sub",)`, and `("mul",)` take two numbers from the stack
  and put their sum, their difference, or their product there. The number
  that was put on the stack first is the left operand.
- `("less",)` takes two numbers in the same way. It puts 1 there if the
  left one is smaller than the right one, and 0 otherwise.
- `("skip", k)` leaves out the next `k` instructions.
- `("skip-if-zero", k)` takes one number from the stack. If it is 0, the
  machine leaves out the next `k` instructions.

At the end, one number must be left on the stack. It is the result.

**The expressions** are those of Week 14, with names:

- an integer, or a string, which is a name;
- `("+", a, b)`, `("-", a, b)`, `("*", a, b)`, `("<", a, b)`, with two
  operands each. `("<", a, b)` has the value 1 if `a` is smaller than
  `b`, and 0 otherwise.
- `("if", test, yes, no)`. If the value of `test` is not 0, the value is
  that of `yes`, and `no` is not evaluated. If it is 0, the value is
  that of `no`, and `yes` is not evaluated.
- `("and", a, b)`, which means the same as `("if", a, b, 0)`, and
  `("or", a, b)`, which means the same as `("if", a, 1, b)`.

Write `compile_expression(e)`. It returns a program, a list of
instructions. For every memory that gives a value to the names that are
needed, `run_machine` returns the value of `e` for this program.

For a number, a name, and the four operators, the program is the
expression in postfix notation (Week 14, practice problems 7 and 12):
first the program of the left operand, then the program of the right
one, then one instruction. `if` is the new part. The machine has no
instruction that chooses. It can only leave instructions out, so the
program of an `if` has this form, and your task is to find the two
numbers:

```text
program of test
("skip-if-zero", ?)
program of yes
("skip", ?)
program of no
```

A part that is not evaluated must not run: in the tests it may hold a
name that the memory does not have. And every part of `e` is compiled
once: the program of an expression is never longer than three
instructions for each of its numbers, names, and operators.

**Restrictions**

- Do not import anything.

```python
class MachineError(Exception):
    """A program that the machine cannot run. (Given.)"""


def run_machine(program, memory):
    """Run the program, a list of instructions, with the values of the dictionary
    memory, and return the number that is left on the stack. (Given.)"""
    stack = []
    at = 0
    while at < len(program):
        instruction = program[at]
        at = at + 1
        name = instruction[0]
        if name == "push":
            stack.append(instruction[1])
        elif name == "load":
            if instruction[1] not in memory:
                raise MachineError("unknown name: " + str(instruction[1]))
            stack.append(memory[instruction[1]])
        elif name == "skip" or name == "skip-if-zero":
            if name == "skip-if-zero" and len(stack) == 0:
                raise MachineError("the stack is empty")
            if instruction[1] < 0 or at + instruction[1] > len(program):
                raise MachineError("a skip leaves the program")
            if name == "skip" or stack.pop() == 0:
                at = at + instruction[1]
        elif name in ["add", "sub", "mul", "less"]:
            if len(stack) < 2:
                raise MachineError("the stack is empty")
            right = stack.pop()
            left = stack.pop()
            if name == "add":
                stack.append(left + right)
            elif name == "sub":
                stack.append(left - right)
            elif name == "mul":
                stack.append(left * right)
            elif left < right:
                stack.append(1)
            else:
                stack.append(0)
        else:
            raise MachineError("unknown instruction: " + str(name))
    if len(stack) != 1:
        raise MachineError(f"{len(stack)} numbers are on the stack at the end")
    return stack[0]


def compile_expression(e):
    """Return a program for the machine that computes the value of the expression e.

    >>> compile_expression(("+", 1, ("*", "x", 3)))
    [('push', 1), ('load', 'x'), ('push', 3), ('mul',), ('add',)]
    >>> run_machine(compile_expression(("+", 1, ("*", "x", 3))), {"x": 5})
    16
    >>> absolute = compile_expression(("if", ("<", "x", 0), ("-", 0, "x"), "x"))
    >>> run_machine(absolute, {"x": -7}), run_machine(absolute, {"x": 7})
    (7, 7)
    >>> run_machine(compile_expression(("or", "x", "y")), {"x": 2})
    1
    >>> run_machine(compile_expression(("and", "x", "y")), {"x": 2, "y": 9})
    9
    """
    "*** YOUR CODE HERE ***"
```

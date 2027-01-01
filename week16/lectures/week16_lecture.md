# Week 16 Lecture Notes — Review

> Parts I–V · Review · Reading: *SICP* 2.2.4 (a picture language); the
> summaries of the notes of Weeks 1–15

---

## Student route

- **Core:** name the three kinds of abstraction of this course, and say
  what each one hides; describe a layer of a program by its primitives,
  its means of combination, and its means of abstraction; write functions
  that combine values of one type into values of the same type; change a
  representation and leave the programs above it as they are; give an
  interpreter new primitives.
- **Practice:** work through the [Week 16 practice problems](../practice/README.md).
  Problems 1–10 look back at the five parts of the course, two problems for
  each part. Problems 11–16 continue this lecture: more pictures, rows on
  demand, a language for the turtle, and a compiler for a small machine. The
  levels are the usual ones: problems 1–5 are Fundamental, 6–10 Standard,
  11–14 Intermediate, and 15–16 Challenging. The [examples](../examples/)
  are complete programs that you can run and change.
- **Supporting ideas:** the turtle of section 8 and the C programs of
  section 13 are good to have seen. The idea behind the whole lecture
  matters more: a large program is built in layers, and every layer is a
  small language.
- **Lisp connection:** boxes marked *Lisp connection* show the picture
  language of SICP section 2.2.4, which this lecture builds again with
  characters. The boxes are not examined.

**Examinations.** Exam 10 takes place this week. It covers Weeks 14 and
15: the calculator, exceptions, and the interpreter. Section 10 of this
note shows that interpreter once more, on one page. The lecture has no
new material for an examination.

---

## Learning objectives

By the end of this lecture, you should be able to:

1. Name the three kinds of abstraction of the course, say what each one
   hides, and place every week of the course under one of them.
2. Describe a layer of a program as a language: its primitives, its
   means of combination, and its means of abstraction.
3. Combine values of a data type with functions that return values of
   the same type, and use recursion and higher-order functions on them.
4. Find the functions that depend on a representation, and change the
   representation without changing the programs above them.
5. Choose between a value and an object with state, and between a list
   and a generator, and give the reason.
6. Give the interpreter of Week 15 a new kind of value by adding
   primitives, and say why the evaluator stays as it is.
7. Say what Python has done for you that a program in C must do itself.

---

## Three-hour plan

| Hour | Main question | In-class production |
|------|---------------|---------------------|
| 1 | What does a function hide? | Build pictures out of characters with functions, recursion, and higher-order functions |
| 2 | What does a data type hide? | Change the representation of pictures, draw trees, and compare values with objects and lists with generators |
| 3 | What does a language hide? | Run a language of pictures on the interpreter of Week 15, and look at what lies below Python |

As before, each hour has short **Try it now** exercises. Predict on paper
first, then run the code. Open **Reveal solution** only after an attempt.

---

## Hour 1 — Abstraction with functions

### 1. One idea, three times

Fifteen lectures lie behind you. They had many topics and one subject:
how to write a program that is too large to keep in your head all at
once. The answer was the same every time. Build a part. Give it a name.
From then on, use the part by its name, and do not think about how it is
made. This is **abstraction**, and the course showed three kinds of it.

| Kind of abstraction | Weeks | What gets a name | What its user need not know |
|---|---|---|---|
| Functions | 1–5 | a computation | how the value is computed |
| Data | 6–13 | a kind of value | how a value is represented, when it is computed, and where its state is kept |
| Languages | 14–15 | a way of describing computations | how a description is carried out |

Here is the whole course in one table. Read the last column slowly: if a
name there says nothing to you, the note of that week is the place to
go back to.

| Week | Lecture | The idea in one sentence | Programs to remember |
|---|---|---|---|
| 1 | Expressions and Functions | An expression has a value, and a function gives a computation a name. | `square`, `sum_squares` |
| 2 | Conditional Computation | A case analysis chooses, and `if`, `and`, and `or` are special forms. | `absolute_value`, `is_leap_year` |
| 3 | Iteration | A loop is a rule that updates state variables. | `fact_iter`, `gcd`, `is_prime` |
| 4 | Recursion | A function may call itself for a smaller problem, and the shape of the process tells what it costs. | `factorial`, `fast_expt` |
| 5 | Higher-Order Functions | A function is a value: it can be passed, returned, and made without a name. | `summation`, `make_adder`, `compose` |
| 6 | Data Abstraction | A constructor and selectors form a barrier around a representation. | `make_rat`, `numer`, `denom` |
| 7 | Sequence Processing | Sequences are the interface between the stages of a computation: map, filter, reduce. | `length`, `append`, `sum_odd_squares` |
| 8 | Tree Recursion | A choice makes a tree of calls, and a tree is data with the same shape. | `count_change`, `subsets`, `count_leaves` |
| 9 | Symbolic Computation | Expressions are data that a program can evaluate and transform. | `evaluate`, `deriv` |
| 10 | State and Mutation | A value that changes makes time a part of the program. | `make_withdraw`, `memo` |
| 11 | Objects and Closures | An object is state together with the operations on it. | `Account`, `Rational`, `Link` |
| 12 | Iterators and Generators | A series can be produced one item at a time, on demand. | `countdown`, `naturals`, `take` |
| 13 | Lazy Evaluation | A delayed expression separates the description of a series from its use. | `make_promise`, `integers`, `sieve` |
| 14 | Interpretation of Programs I | A reader turns a text into a tree, and an evaluator gives the tree a value. | `read_from`, `calc_eval`, `calc_apply` |
| 15 | Interpretation of Programs II | With frames, the evaluator becomes a language with names and functions. | `Frame`, `lisp_eval`, `lisp_apply` |

The example program `one_task_many_ways.py` takes one name of this
table, `sum_odd_squares` of Week 7, and writes the function ten times:
twice in the style of each of the five parts of the course.

A table is a list of topics. It does not show how the topics work
*together*, and no single week could show that. So this lecture builds
one small system from the beginning, three times: with functions in the
first hour, with data in the second, and with a language in the third.
Every week of the table will pass by on the way.

In Week 1 you met a test that a language has to pass, and we will use it
in every hour.

> **The three mechanisms** (Week 1, section 5)
>
> - **Primitive expressions:** the simplest things the language knows.
> - **Means of combination:** ways to build compound things from simpler
>   ones.
> - **Means of abstraction:** ways to name a compound thing and then use
>   it as one unit.

### 2. Pictures made of characters

The system is a way to make pictures. A **picture** is a rectangle of
characters: some rows, one below the other, and all of the same length.

```python
def picture(*lines):
    """Return the picture with these lines, from top to bottom.

    Lines that are shorter than the longest one are filled with spaces.
    """
    longest = max([len(line) for line in lines])
    return tuple([line + " " * (longest - len(line)) for line in lines])

def blank(w, h):
    """Return a picture of w columns and h rows that shows nothing."""
    return tuple([" " * w for _ in range(h)])

def width(p):
    """Return the number of columns of the picture p."""
    return len(p[0])

def height(p):
    """Return the number of rows of the picture p."""
    return len(p)

def show(p):
    """Print the picture p."""
    for row in p:
        print(row.rstrip())
```

`picture` takes any number of arguments (`*lines`, Week 9). `rstrip` is a
method of strings, as `upper` and `split` are (Week 7): it returns the
string without the spaces at its end, so that `show` prints no spaces
that nobody can see.

```python
>>> star = picture("*")
>>> space = picture(" ")
>>> tile = picture("*", "**", "***")
>>> tile
('*  ', '** ', '***')
>>> show(tile)
*
**
***
>>> width(tile), height(tile)
(3, 3)
```

A picture is a tuple of strings, and the rows of `tile` show that
`picture` has made a rectangle of it. Remember this sentence for the
second hour: *so far, five functions know that a picture is a tuple of
strings.*

These five are the primitives. Now the means of combination: functions
that take pictures and return a picture.

```python
def beside(p, q):
    """Return the picture with p on the left and q on the right.

    The tops are level. The shorter picture gets empty rows below it.
    """
    h = max(height(p), height(q))
    left = p + blank(width(p), h - height(p))
    right = q + blank(width(q), h - height(q))
    return tuple([a + b for a, b in zip(left, right)])

def above(p, q):
    """Return the picture with p on top of q.

    The left sides are level. The narrower picture gets spaces on its right.
    """
    w = max(width(p), width(q))
    return tuple([row + " " * (w - len(row)) for row in p + q])

def flip(p):
    """Return the mirror image of p: left and right change places."""
    return tuple([row[::-1] for row in p])

def upside_down(p):
    """Return p with its top at the bottom."""
    return p[::-1]
```

```python
>>> show(beside(tile, flip(tile)))
*    *
**  **
******
>>> show(above(tile, upside_down(tile)))
*
**
***
***
**
*
>>> show(beside(tile, beside(space, star)))
*   *
**
***
```

Nine functions, none longer than five lines, and each one is a review:
a comprehension that maps (Week 7), `zip` for two sequences side by side
(Week 7), a slice with a step of -1 (Week 7), `max` to take the larger
of two numbers (Week 1). The case "the two pictures do not have the same
height" needs no `if` (Week 2), because a picture that is tall enough
gets zero empty rows.

Look at the last example again. The second argument of the outer
`beside` is itself a call of `beside`. That works because of one
property of these functions:

> **The closure property**
>
> A means of combination has the **closure property** if what it builds
> can itself be combined in the same way. `beside` takes pictures and
> returns a picture, so its result can go into `beside` and `above`
> again, to any depth.

You have relied on this property all semester without its name. The sum
of two numbers is a number, so sums nest (Week 1). A pair can hold a
pair, so pairs make lists and trees (Weeks 6 to 8). An expression can be
an operand of an expression (Weeks 9 and 14). Whenever combinations can
be combined again, small programs can describe large things. The word
"closure" has a second meaning, the function with its environment of
Week 5; that one returns in sections 4 and 6.

**Return, do not print.** One rule of Week 1 carries this whole
lecture. `beside` returns a picture, so its value can be used again.
`show` prints and returns `None`, so it comes last and only once.

```python
>>> result = show(star)
*
>>> print(result)
None
```

```python skip
beside(show(star), show(star))     # TypeError: beside gets None twice
```

#### Try it now [Core live] — values and displays (4 minutes)

Predict what each line displays. One of them prints two lines.

```text
1.  width(beside(tile, tile)), height(beside(tile, tile))
2.  width(above(star, tile)), height(above(star, tile))
3.  above(picture("ab"), star)
4.  flip(picture("ab", "c"))
5.  show(beside(star, above(star, star)))
6.  height(beside(blank(2, 5), tile)) == height(above(blank(2, 2), tile))
```

<details>
<summary>Reveal solution</summary>

```python
>>> width(beside(tile, tile)), height(beside(tile, tile))
(6, 3)
>>> width(above(star, tile)), height(above(star, tile))
(3, 4)
>>> above(picture("ab"), star)
('ab', '* ')
>>> flip(picture("ab", "c"))
('ba', ' c')
>>> show(beside(star, above(star, star)))
**
 *
>>> height(beside(blank(2, 5), tile)) == height(above(blank(2, 2), tile))
True
```

Lines 3 and 4 show the rectangle: the star gets a space on its right,
and the row `"c"` is `"c "` before it is mirrored. In line 5 the single
star on the left gets an empty row below it, and `show` prints that row
as a space and a star. Both pictures of line 6 are five rows high: the
taller part decides in `beside`, and the heights add up in `above`.

</details>

### 3. Pictures that contain themselves

Means of abstraction come from Python itself: a `def` statement gives a
way of combining pictures a name. With that, a picture can be described
by a rule, and the rule may use itself.

The **Sierpinski triangle** of order 0 is one star. The triangle of
order `n` is three triangles of order `n` - 1: one on top, and two side
by side below it.

```python
def triangle(n):
    """Return the Sierpinski triangle of order n."""
    if n == 0:
        return star
    margin = blank(2 ** (n - 1), 1)
    return above(beside(margin, triangle(n - 1)),
                 beside(triangle(n - 1), beside(space, triangle(n - 1))))
```

```python
>>> show(triangle(1))
 *
* *
>>> show(triangle(3))
       *
      * *
     *   *
    * * * *
   *       *
  * *     * *
 *   *   *   *
* * * * * * * *
```

This is the recipe of Week 4. There is a base case, which is answered at
once. The recursive case calls the function for a smaller problem, and
it trusts the answer: *assume that `triangle(n - 1)` is right*, and
check only that the three copies are put together in the right way. The
copy on top stands in the middle, so it needs a margin on its left. A
triangle of order `n` - 1 is `2 ** n - 1` characters wide: 1, 3, 7, 15.
The two copies below it, with the space between them, are one more than
twice as wide. Half of the difference is `2 ** (n - 1)`.

The function works, and it has the mistake of Week 4, section 16, and of
Week 8, section 2: it asks for the same triangle three times. The tree
of its calls shows the price.

```text
                       triangle(2)
           /                |                \
     triangle(1)       triangle(1)       triangle(1)
      /   |   \         /   |   \         /   |   \
    (0)  (0)  (0)     (0)  (0)  (0)     (0)  (0)  (0)
```

To find the size of such a tree, write the same recursion with numbers
in place of the pictures. `cost` makes the three recursive calls that
`triangle` makes, and it counts where `triangle` combines:

```python
def cost(n):
    """Return the number of calls of triangle that triangle(n) leads to."""
    if n == 0:
        return 1
    return 1 + cost(n - 1) + cost(n - 1) + cost(n - 1)
```

```python
>>> cost(2), cost(3), cost(8)
(13, 40, 9841)
```

<!-- figure: trace
view: tree
function: cost
run: cost(2)
run: cost(3)
-->

The tree of the calls of `cost` is the tree of the calls of `triangle`,
and the number in a box is the size of the part of the tree that
begins at this box, the box itself included. Every call makes three
calls, so the levels have 1, 3, 9, …, `3 ** n` calls: 13 in all for
`n` = 2, 40 for `n` = 3, and 9841 for `n` = 8. The rule of Week 4
repairs it: *do not make the same recursive call twice; call once and
name the value.*

```python
def triangle(n):
    """Return the Sierpinski triangle of order n."""
    if n == 0:
        return star
    small = triangle(n - 1)
    margin = blank((width(small) + 1) // 2, 1)
    return above(beside(margin, small), beside(small, beside(space, small)))
```

```python
>>> show(triangle(2))
   *
  * *
 *   *
* * * *
>>> width(triangle(8)), height(triangle(8))
(511, 256)
```

Now `triangle(8)` makes nine calls, a chain and not a tree. The picture
still has `3 ** 8` = 6561 stars, and it still holds three copies:
`small` is computed once and used three times. Using one value in three
places is safe, because no function of this hour ever changes a picture
(section 8 comes back to this). The margin needs no formula any more
either. The two copies below with their space are one more than twice
as wide as `small`, so `width(small) + 1` columns are left over, and
half of them stand on the left.

> **Lisp connection.** The picture language of SICP draws with lines
> inside a frame, and a picture, which the book calls a *painter*, fits
> itself to the frame that it gets. Its first recursive figure has the
> same form as `triangle`:
>
> ```scheme
> (define (right-split painter n)
>   (if (= n 0)
>       painter
>       (let ((smaller (right-split painter (- n 1))))
>         (beside painter (below smaller smaller)))))
> ```
>
> `let` names the smaller figure, as `small = ...` does. `(below a b)`
> puts `a` below `b`, so SICP's `below` is our `above` with the
> arguments exchanged. Painters stretch and shrink, and characters
> cannot: that is why our pictures grow with `n` and SICP's keep their
> size.

#### Try it now [Core live] — a carpet (6 minutes)

The **carpet** of order 0 is the picture `picture("#")`. The carpet of
order `n` is a square of three rows of three parts. Eight parts are
carpets of order `n` - 1, and the part in the middle is empty.

Write `carpet(n)`. Call `carpet(n - 1)` once.

<details>
<summary>Reveal solution</summary>

```python
def carpet(n):
    """Return the carpet of order n."""
    if n == 0:
        return picture("#")
    small = carpet(n - 1)
    hole = blank(width(small), height(small))
    full = beside(small, beside(small, small))
    return above(full, above(beside(small, beside(hole, small)), full))
```

```python
>>> show(carpet(1))
###
# #
###
>>> show(carpet(2))
#########
# ## ## #
#########
###   ###
# #   # #
###   ###
#########
# ## ## #
#########
>>> width(carpet(4)), height(carpet(4))
(81, 81)
```

The hole is a blank picture of the size of the small carpet, so the
function has to ask for that size and need not compute it. `full` is
named once and used twice, for the same reason as `small`.

</details>

### 4. Functions that take and make functions

In Week 5 a function became a value: it could be passed to a function,
returned from one, and made without a name. Two functions of that week
are all that this section needs.

```python
def compose(f, g):
    """Return the function that maps x to f(g(x))."""
    return lambda x: f(g(x))

def repeated(f, n):
    """Return the function that applies f n times."""
    if n == 0:
        return lambda x: x
    return compose(f, repeated(f, n - 1))
```

`flip` and `upside_down` take one picture and return one picture. So
does every function that `compose` and `repeated` make from them, and
so does this one, which puts a border around a picture:

```python
def framed(p):
    """Return p with a border around it."""
    edge = picture("+" + "-" * width(p) + "+")
    side = picture(*["|" for _ in range(height(p))])
    return above(edge, above(beside(side, beside(p, side)), edge))
```

```python
>>> show(framed(triangle(2)))
+-------+
|   *   |
|  * *  |
| *   * |
|* * * *|
+-------+
>>> show(repeated(framed, 3)(picture("hi")))
+------+
|+----+|
||+--+||
|||hi|||
||+--+||
|+----+|
+------+
>>> show(compose(flip, upside_down)(tile))
***
 **
  *
```

`repeated(framed, 3)` is a function, and the second pair of parentheses
calls it. `repeated` knows nothing about pictures, and `framed` knows
nothing about repetition. They fit because each keeps to a simple
agreement: one argument in, one value of the same kind out.

Now a function that takes four functions and returns a fifth.

```python
def identity(x):
    return x

def four(top_left, top_right, bottom_left, bottom_right):
    """Return a function that makes one picture of four changed copies of a picture."""
    def combined(p):
        top = beside(top_left(p), top_right(p))
        bottom = beside(bottom_left(p), bottom_right(p))
        return above(top, bottom)
    return combined
```

```python
>>> turned = compose(flip, upside_down)
>>> mirrored = four(identity, flip, upside_down, turned)
>>> show(mirrored(tile))
*    *
**  **
******
******
**  **
*    *
>>> show(repeated(mirrored, 2)(tile))
*    **    *
**  ****  **
************
************
**  ****  **
*    **    *
*    **    *
**  ****  **
************
************
**  ****  **
*    **    *
```

Where does `mirrored` keep its four functions? The call of `four` made a
frame that binds `top_left`, `top_right`, `bottom_left`, and
`bottom_right`. The function `combined` was created in that frame, so
the frame is its parent, and it lives on after `four` has returned
(Week 5, section 9). `mirrored` is a closure: a function together with
the environment in which it was created.

`four` is the pattern "arrange four versions of one picture", with the
versions as parameters. In Week 5 the rule was: when several functions
have the same shape, write the shape once, and make the part that varies
a parameter. If the part that varies is a computation, the parameter is
a function.

> **Lisp connection.** SICP calls the same function `square-of-four`:
>
> ```scheme
> (define (square-of-four tl tr bl br)
>   (lambda (painter)
>     (let ((top (beside (tl painter) (tr painter)))
>           (bottom (beside (bl painter) (br painter))))
>       (below bottom top))))
> ```
>
> The inner `lambda` is our inner `def`. SICP then points out what made
> this so easy. The language of pictures has primitives (the painters)
> and means of combination (`beside` and `below`), and it needed no
> means of abstraction of its own: painters are combined by ordinary
> procedures, so every tool for abstracting procedures works on
> painters as well.

#### Try it now [Core live] — two functions side by side (5 minutes)

Write `both(f, g)`. It takes two functions that each take a picture and
return a picture. It returns a function of a picture `p` that returns
the picture of `f(p)` with the picture of `g(p)` on its right.

Then use it to define `twin`, which puts a picture and its mirror image
side by side. What does `repeated(twin, 3)(star)` show, and how wide is
`repeated(twin, 5)(tile)`?

<details>
<summary>Reveal solution</summary>

```python
def both(f, g):
    """Return the function that maps p to f(p) with g(p) on its right."""
    return lambda p: beside(f(p), g(p))

twin = both(identity, flip)
```

```python
>>> show(twin(tile))
*    *
**  **
******
>>> show(repeated(twin, 3)(star))
********
>>> width(repeated(twin, 5)(tile))
96
>>> show(both(framed, compose(framed, framed))(star))
+-++---+
|*||+-+|
+-+||*||
   |+-+|
   +---+
```

`twin` doubles the width, so three applications give `2 ** 3` = 8 stars,
and five applications make `tile` 3 · 32 = 96 columns wide. `both` is `four`
with two parts. The lambda expression keeps `f` and `g` in the frame of
the call of `both`, as `combined` keeps its four functions.

</details>

**What the first hour showed.** Five primitives and four means of
combination made a small language of pictures, and Python's `def` and
`lambda` were its means of abstraction. A function hides *how*: whoever
calls `triangle(5)` does not think about margins, and whoever calls
`beside` does not think about rows. That was the subject of Weeks 1 to
5.

---

## Hour 2 — Abstraction with data

### 5. The barrier that was already there

Which functions of the first hour know that a picture is a tuple of
strings? Go through them and look for an index, a slice, `len`, `zip`,
or a `for` over the rows.

```text
   triangle   carpet   framed   four   both   twin        programs that use pictures
 ------------------------------------------------------
   picture   blank   width   height   show
   beside   above   flip   upside_down                    pictures as a data type
 ------------------------------------------------------
   tuples of strings                                      the representation
```

Nine functions know it, and no other. `triangle` never looks inside a
picture: it calls `beside`, `above`, `blank`, and `width`. `framed` does
the same, and `four` does not even know that its arguments have to do
with pictures. The nine functions form an **abstraction barrier**
(Week 6). We did not plan it in the first hour. It came from the habit
of building with small functions and using what was there.

In Week 6 the barrier of the rational numbers had three functions, a
constructor and two selectors, and `add_rat` and `mul_rat` stood above
it. Here the means of combination, `beside` and `above`, belong to the
barrier too. Where a barrier stands is a decision, and it decides how
much freedom is left below it. With `beside` and `above` inside, a
picture does not even have to *have* rows.

What a user may rely on is not the tuple. It is what the nine functions
promise (Week 6, section 10: a type is what its functions promise):

- `height(picture(a, b, c))` is 3, and its width is the length of the
  longest line.
- `width(beside(p, q))` is `width(p) + width(q)`, and its height is the
  larger of the two heights.
- `height(above(p, q))` is `height(p) + height(q)`, and its width is the
  larger of the two widths.
- `show` prints what the picture shows, and `flip(flip(p))` shows what
  `p` shows.

Any representation that keeps these promises is a correct one.

### 6. A second representation

A picture can be stored as its rows. It can also be stored as a
**rule**: a function that tells, for a column `x` and a row `y`, which
character stands there. Columns and rows are counted from 0, from the
top left corner. Data that is represented by a function is the idea of
Week 6, section 11, where a pair was a function.

In the new representation a picture is a tuple of three things: its
width, its height, and its rule.

```python
def picture(*lines):
    """Return the picture with these lines, from top to bottom."""
    longest = max([len(line) for line in lines])
    def at(x, y):
        if x < len(lines[y]):
            return lines[y][x]
        return " "
    return (longest, len(lines), at)

def blank(w, h):
    """Return a picture of w columns and h rows that shows nothing."""
    return (w, h, lambda x, y: " ")

def width(p):
    """Return the number of columns of the picture p."""
    return p[0]

def height(p):
    """Return the number of rows of the picture p."""
    return p[1]

def char_at(p, x, y):
    """Return the character of p in column x of row y, and a space outside p."""
    if 0 <= x < width(p) and 0 <= y < height(p):
        return p[2](x, y)
    return " "
```

`char_at` is the one function that calls a rule. It answers with a space
for every place outside the picture, so no rule has to think about its
edges. Now the combinations. `beside` does not build rows. It builds a
new rule, which decides by the column whether to ask `p` or `q`:

```python
def beside(p, q):
    """Return the picture with p on the left and q on the right."""
    w = width(p)
    def at(x, y):
        if x < w:
            return char_at(p, x, y)
        return char_at(q, x - w, y)
    return (w + width(q), max(height(p), height(q)), at)

def above(p, q):
    """Return the picture with p on top of q."""
    h = height(p)
    def at(x, y):
        if y < h:
            return char_at(p, x, y)
        return char_at(q, x, y - h)
    return (max(width(p), width(q)), h + height(q), at)

def rows(p):
    """Return the rows of the picture p, from top to bottom, as a tuple of strings."""
    return tuple(["".join([char_at(p, x, y) for x in range(width(p))])
                  for y in range(height(p))])

def show(p):
    """Print the picture p."""
    for row in rows(p):
        print(row.rstrip())
```

The empty rows below a short picture, which `beside` had to add in the
first hour, need no line here: the short picture is asked for a place
below its last row, and `char_at` answers with a space. Only `rows`
makes strings, and only `show` calls it.

#### Try it now [Core live] — the other two (5 minutes)

Write `flip(p)` and `upside_down(p)` for the new representation. Each
returns a tuple of a width, a height, and a rule, and its rule asks `p`
for one character.

<details>
<summary>Reveal solution</summary>

```python
def flip(p):
    """Return the mirror image of p: left and right change places."""
    w = width(p)
    return (w, height(p), lambda x, y: char_at(p, w - 1 - x, y))

def upside_down(p):
    """Return p with its top at the bottom."""
    h = height(p)
    return (width(p), h, lambda x, y: char_at(p, x, h - 1 - y))
```

```python
>>> rows(flip(picture("abc", "d")))
('cba', '  d')
>>> rows(upside_down(picture("abc", "d")))
('d  ', 'abc')
>>> rows(flip(flip(picture("abc", "d")))) == rows(picture("abc", "d"))
True
```

The last column of a picture of width `w` is column `w` - 1, so the
mirror image has in column `x` what `p` has in column `w - 1 - x`. Off
by one is the mistake to look for (Week 3): with `w - x`, column 0 would
ask for column `w`, which is outside `p`, and the picture would lose a
column on one side.

</details>

All nine functions are defined again. Three names are still bound to
tuples of strings, because an assignment binds a name to a value and not
to an expression (Week 1): `star`, `space`, and `tile` hold what the old
`picture` returned. `mirrored` holds the old `flip` in the frame of
`four`. Make them again:

```python
star, space = picture("*"), picture(" ")
tile = picture("*", "**", "***")
turned = compose(flip, upside_down)
mirrored = four(identity, flip, upside_down, turned)
```

And now the test. Nothing above the barrier has been typed again:

```python
>>> show(triangle(2))
   *
  * *
 *   *
* * * *
>>> show(mirrored(tile))
*    *
**  **
******
******
**  **
*    *
>>> show(repeated(framed, 2)(carpet(1)))
+-----+
|+---+|
||###||
||# #||
||###||
|+---+|
+-----+
```

`triangle`, `carpet`, `framed`, `four`, `repeated`, and `compose` are the
functions of the first hour, untouched. They work because a function
looks up the names in its body when it is *called* (Week 5): `triangle`
finds the name `beside` in the global frame, and the name is bound to
the new function now.

The picture below shows what a picture is in the new representation.
`pair` is a tuple with a function in it. That function was created in
the frame of the call of `beside`, so that frame lives on, and it holds
`p`, `q`, and `w`. A picture is a closure that asks other closures.

```text
Global frame
    star  →  (1, 1, function at)
    pair  →  (2, 1, function at)

f1: picture("*")  [parent=Global]              (returned)
    lines    ("*",)
    longest  1
    at  →  function at(x, y)  [parent=f1]

f2: beside(star, star)  [parent=Global]        (returned)
    p   (1, 1, function at)
    q   (1, 1, function at)
    w   1
    at  →  function at(x, y)  [parent=f2]
```

<!-- figure: trace
function: picture
function: width
function: height
function: char_at
function: beside
given: width, height
program:
    star = picture("*")
    pair = beside(star, star)
    print(char_at(pair, 1, 0))
start: 19
-->

Step through the figure to its end. The question `char_at(pair, 1, 0)`
goes to the rule of `pair`, whose parent is `f2`. That rule sees that
column 1 belongs to `q`, and asks `q` for its column 0. The rule of `q`
has the parent `f1`, where the line `"*"` is kept.

**What the new representation can do.** Building a picture is now
cheap, whatever its size: `beside` makes one tuple and one function.
The first representation copied every row.

```python
>>> big = triangle(30)
>>> width(big), height(big)
(2147483647, 1073741824)
```

More than two thousand million columns and a thousand million rows,
made in 31 calls. As rows this picture would need about two million
million million characters, far more than any computer holds. As a rule
it needs a few small tuples for each of its thirty levels, because
`small` is one value that is used three times at every level. Nobody
can print this picture, but anybody can look at a part of it:

```python
def window(p, left, top, w, h):
    """Return the part of p that is w columns wide and h rows high and
    whose top left corner is in column left of row top."""
    return (w, h, lambda x, y: char_at(p, left + x, top + y))
```

```python
>>> show(window(big, width(big) // 2 - 7, 0, 15, 8))
       *
      * *
     *   *
    * * * *
   *       *
  * *     * *
 *   *   *   *
* * * * * * * *
>>> show(window(big, 0, height(big) - 4, 24, 4))
   *       *       *
  * *     * *     * *
 *   *   *   *   *   *
* * * * * * * * * * * *
```

The first window shows the top of the triangle, and the second its
bottom left corner, a thousand million rows further down. `window`
takes one line in this representation. The program above the barrier,
`triangle`, is the same that made rows of characters in the first hour.

**What it costs.** A rule computes its character every time it is
asked. `show(triangle(5))` asks for 2016 characters, and each question
leads to about seven calls of `char_at` and almost as many calls of
rules. The first representation computed every character once and kept
it. A rule that is evaluated at every use is the thunk of Week 13, and
a stored row is its value. Neither representation is better: one
stores, and the other computes. The barrier is what lets a program
have either.

> **Lisp connection.** In SICP a painter is a procedure too. It takes a
> frame, a part of the screen, and draws itself into it, stretched to
> fit. `beside` makes a painter that hands the left half of its frame
> to one painter and the right half to the other. Our rule takes a
> place and returns a character, and SICP's painter takes a frame and
> draws: both are "data as a procedure", and in both the means of
> combination build new procedures and compute nothing until somebody
> wants to see the picture.

### 7. Pictures of data

In Week 8 you printed a tree as an outline, each branch below its label
and two spaces further to the right:

```python
from functools import reduce
from sicp import tree, label, branches, is_leaf

def print_tree(t, indent=0):
    """Print the labels of t, one on a line, each branch below its tree
    and two spaces further to the right."""
    print("  " * indent + str(label(t)))
    for b in branches(t):
        print_tree(b, indent + 1)
```

`print_tree` prints, so its outline is gone as soon as it is on the
screen. With pictures, the outline can be a value:

```python
def outline(t):
    """Return a picture of the tree t: every branch stands below the label
    of its tree and two columns further to the right."""
    top = picture(str(label(t)))
    if is_leaf(t):
        return top
    below = reduce(above, [outline(b) for b in branches(t)])
    return above(top, beside(blank(2, 1), below))
```

```python
>>> staff = tree("Ada", [tree("Ben", [tree("Dan"), tree("Eve")]),
...                      tree("Cy", [tree("Fay")])])
>>> show(outline(staff))
Ada
  Ben
    Dan
    Eve
  Cy
    Fay
>>> show(beside(framed(outline(staff)), framed(flip(outline(staff)))))
+-------++-------+
|Ada    ||    adA|
|  Ben  ||  neB  |
|    Dan||naD    |
|    Eve||evE    |
|  Cy   ||   yC  |
|    Fay||yaF    |
+-------++-------+
```

Read `outline` as a summary of three weeks. Its shape is the recursion
on trees of Week 8: handle the label, call the function for every
branch, and combine the answers. The comprehension is the *map* of
Week 7 and `reduce` is its *reduce*: `reduce(above, pictures)` puts the
first picture above the second, the result above the third, and so on.
The function has no parameter `indent`, as `print_tree` has. It does
not need to know how deep it is, because the picture of a branch is
complete in itself, and moving it to the right is one call of `beside`.
That is the closure property at work.

The expressions of Weeks 9 and 14 are trees as well: an operator with
its operands. One small function turns an expression into a tree, and
then every function on trees works on expressions.

#### Try it now [Core live] — the tree of an expression (5 minutes)

An expression is a number, a string, or a tuple of an operator and its
operands, as in Week 9: `("+", 1, ("*", 2, 3))`. Write `as_tree(e)`.
It returns the tree whose label is the operator and whose branches are
the trees of the operands. A number or a string becomes a leaf.

<details>
<summary>Reveal solution</summary>

```python
def as_tree(e):
    """Return the tree of the expression e."""
    if not isinstance(e, tuple):
        return tree(e)
    return tree(e[0], [as_tree(operand) for operand in e[1:]])
```

```python
>>> as_tree(("+", 1, ("*", 2, 3)))
tree('+', [tree(1), tree('*', [tree(2), tree(3)])])
>>> show(outline(as_tree(("+", 1, ("*", 2, 3)))))
+
  1
  *
    2
    3
>>> show(framed(outline(as_tree(("*", ("+", "x", 3), ("-", "y", 1))))))
+-----+
|*    |
|  +  |
|    x|
|    3|
|  -  |
|    y|
|    1|
+-----+
```

The function has the two cases of every function on expressions: an
expression that is no tuple is a leaf, and a compound expression hands
its operands to the recursion. This is the tree that the notes have
drawn by hand since Week 1. From now on a program can draw it.

</details>

### 8. Values and objects

Everything so far was a **value**. No function of this lecture changes
a picture: `beside(p, q)` leaves `p` and `q` as they were and returns a
new picture. That is why `small` could stand in three places, and why
`outline(staff)` could be used twice in one expression.

Some things are easier to describe as something that *changes*. Here is
one: a turtle that walks over squared paper and marks every square that
it visits. It has a place and a direction, and both change as it moves.
State together with the operations on it is an object (Week 11).

```python
class Turtle:
    """A turtle that walks over squared paper and marks the squares it visits."""

    def __init__(self):
        self.x, self.y = 0, 0
        self.dx, self.dy = 1, 0
        self.marks = {(0, 0)}

    def forward(self, steps):
        """Walk the number of steps in the direction of the turtle."""
        for _ in range(steps):
            self.x = self.x + self.dx
            self.y = self.y + self.dy
            self.marks.add((self.x, self.y))

    def turn_right(self):
        """Turn the turtle by a quarter of a circle to the right."""
        self.dx, self.dy = -self.dy, self.dx

def marked(squares):
    """Return the picture that has a star on every square (x, y) of the set."""
    xs = [x for x, y in squares]
    ys = [y for x, y in squares]
    lines = ["".join(["*" if (x, y) in squares else " "
                      for x in range(min(xs), max(xs) + 1)])
             for y in range(min(ys), max(ys) + 1)]
    return picture(*lines)
```

The turtle starts at the square (0, 0) and looks to the right. `x`
grows to the right and `y` grows downwards, as the rows of a picture
do. Its marks are a set of pairs of numbers (Week 10): a set finds an
item fast, and a square that is visited twice is still one item.

```python
>>> t = Turtle()
>>> for side in [8, 6, 6, 4, 4, 2, 2]:
...     t.forward(side)
...     t.turn_right()
>>> show(marked(t.marks))
*********
        *
  ***** *
  *   * *
  * *** *
  *     *
  *******
>>> t.x, t.y, len(t.marks)
(4, 4, 33)
```

Seven walks and seven turns draw a spiral. With `beside` and `above`
the same picture would need a plan for every row. The turtle needs
none, because it remembers where it is.

```text
t ─────┐
       ├──►  Turtle   x 2   y 1   dx 0   dy 1
same ──┘              marks {(0, 0), (1, 0), (2, 0), (2, 1)}
```

<!-- figure: trace
objects: yes
class: Turtle
given: Turtle.__init__
program:
    t = Turtle()
    t.forward(2)
    t.turn_right()
    same = t
    same.forward(1)
    print(t.x, t.y, len(t.marks))
start: 3
-->

**What state costs** (Week 10, section 6). Step through the figure.

- *Time matters.* `t.forward(2)` followed by `t.turn_right()` is not
  the same as the two calls in the other order. For `beside` and
  `above` there is no "before": a picture is what its expression says.
- *The same expression has different values.* `t.x` is 0, then 2. So
  the substitution model of Week 1 cannot explain a turtle, and the
  environment model is needed.
- *Sharing shows.* `same = t` copies nothing (Week 10): both names are
  bound to one turtle, and a walk through one name moves the other.
  Pictures were shared all the time, and it never mattered, because
  nothing changed them.

The usual advice follows from this list: keep most of a program in
functions that return values, and put state where the problem itself
has state. `marked` is where the two styles meet. It takes the marks as
they are at one moment and returns a picture, which is a value again
and can go into `framed` or `beside`.

### 9. All at once, or on demand

A tuple of rows holds a whole picture at once. Weeks 12 and 13 showed
another way to have a series of things: produce them one at a time,
when somebody asks.

There is a second rule for the triangle of section 3, and it makes the
rows from the top down. Start with one star. In the next row a square
gets a star if exactly one of the two squares above it, the one
straight above and the one to its left, has a star. These are the rows
of Pascal's triangle with a star for every odd number.

```python
def triangle_rows():
    """Yield the rows of the triangle without end, from the top."""
    row = [1]
    while True:
        yield "".join(["*" if cell == 1 else " " for cell in row])
        middle = [(row[k] + row[k + 1]) % 2 for k in range(len(row) - 1)]
        row = [1] + middle + [1]

def take(n, iterable):
    """Return a list of the first n items of the iterable."""
    return [item for _, item in zip(range(n), iterable)]
```

`triangle_rows` is a generator function (Week 12): a call of it runs
nothing, and each request runs the body to the next `yield`, where the
frame waits with its names and its place. The loop `while True` has no
end, and that is no mistake. `take` asks for `n` items and stops
asking: `zip` ends with its shorter argument, and the range is the
shorter one.

```python
>>> show(picture(*take(8, triangle_rows())))
*
**
* *
****
*   *
**  **
* * * *
********
>>> show(flip(picture(*take(4, triangle_rows()))))
   *
  **
 * *
****
```

It is the triangle of section 3 again, leaning to the left, from a
program that has nothing in common with the first one. The generator
knows nothing about pictures, and `picture` knows nothing about
generators. They meet at a sequence of strings: the **conventional
interface** of Week 7.

```text
Global frame
    g       →  generator triangle_rows()
    first   '*'
    second  '**'
    third   '* *'

triangle_rows()                                (waits at the yield)
    row     [1, 0, 1]
    middle  [0]
```

<!-- figure: trace
function: triangle_rows
program:
    g = triangle_rows()
    first = next(g)
    second = next(g)
    third = next(g)
    print(first, second, third)
start: 9
-->

The course showed three ways to hold a series. Choose by what the
program needs.

| | A list or a tuple | A generator | A stream |
|---|---|---|---|
| When are the items computed? | all at once, before the first use | each one when it is asked for | each one when it is asked for |
| Can the series be without end? | no | yes | yes |
| Can it be read twice? | yes | no: it is used once | yes: a computed item is kept |
| What does it keep? | every item | its place, and no item | every item that has been computed |
| Week | 7 | 12 | 13 |

The rule of section 6 belongs in this table too. A picture that is a
rule is computed on demand, one character at a time, and it keeps
nothing.

#### Try it now [Core live] — one turtle, one generator (4 minutes)

Predict what each numbered line displays.

```text
a = Turtle()
b = a
c = Turtle()
a.forward(3)
b.turn_right()
b.forward(1)
c.forward(1)

1.  a.x, a.y, b.x, b.y, c.x
2.  len(a.marks), len(c.marks), a.marks is b.marks
3.  a.marks == c.marks, {(0, 0), (1, 0)} == c.marks

g = triangle_rows()
h = g

4.  next(g), next(h), next(g)
5.  take(2, g)
6.  [len(row) for row in take(3, triangle_rows())]
```

<details>
<summary>Reveal solution</summary>

```python
>>> a = Turtle()
>>> b = a
>>> c = Turtle()
>>> a.forward(3)
>>> b.turn_right()
>>> b.forward(1)
>>> c.forward(1)
>>> a.x, a.y, b.x, b.y, c.x
(3, 1, 3, 1, 1)
>>> len(a.marks), len(c.marks), a.marks is b.marks
(5, 2, True)
>>> a.marks == c.marks, {(0, 0), (1, 0)} == c.marks
(False, True)
>>> g = triangle_rows()
>>> h = g
>>> next(g), next(h), next(g)
('*', '**', '* *')
>>> take(2, g)
['****', '*   *']
>>> [len(row) for row in take(3, triangle_rows())]
[1, 2, 3]
```

`a` and `b` are two names of one turtle, so the turn through `b` changes
the walk through `a`. `c` is another object, made by another call of
the class. Its set of marks is equal to a set with the same items and
is not the same object as any other (`==` and `is`, Week 10).

`g` and `h` are two names of one generator, and a generator has one
place: the three requests of line 4 get three rows, and `take(2, g)`
goes on from there. The call `triangle_rows()` in line 6 makes a new
generator, which starts at the top.

</details>

**What the second hour showed.** A data type hides *what a value is
made of*. The pictures changed from rows to rules, and the programs
above the barrier stayed as they were. The same idea carried Weeks 6 to
13: a rational number was a pair or a function, a sequence was a linked
list or a Python list, a set was an unordered or an ordered list, and a
series was a list, a generator, or a stream. A data type can also hide
*when* a value is computed, and an object hides *where its state is
kept*.

---

## Hour 3 — Abstraction with languages

### 10. The interpreter on one page

The first two hours used Python to describe pictures. The third kind of
abstraction goes one step further: it makes a *language* in which
pictures are described, and a program that carries the descriptions
out. You built such a program in Weeks 14 and 15. Here it is again,
without its checks, with whole numbers only, and with `+`, `-`, and `*`
for two numbers. It fits on one page, and it is what Exam 10 is about.

**The reader** (Week 14) turns a text into a tree of nested tuples.

```python
class LispError(Exception):
    """A mistake in a program of the small Lisp."""

def tokenize(text):
    """Return the list of the tokens of the string text."""
    return text.replace("(", " ( ").replace(")", " ) ").split()

def atom(token):
    """Return the whole number that the token shows, or the token itself."""
    try:
        return int(token)
    except ValueError:
        return token

def read_from(tokens):
    """Take one expression from the front of the list of tokens, and return it."""
    token = tokens.pop(0)
    if token == "(":
        parts = []
        while tokens[0] != ")":
            parts.append(read_from(tokens))
        tokens.pop(0)
        return tuple(parts)
    return atom(token)
```

**Frames and functions** (Week 15) are the environment model of Week 5
as two classes.

```python
class Frame:
    """A frame of an environment: bindings of names to values, and a parent frame."""

    def __init__(self, parent):
        self.bindings = {}
        self.parent = parent

    def define(self, name, value):
        """Bind the name to the value in this frame."""
        self.bindings[name] = value

    def lookup(self, name):
        """Return the value of the name in the environment that begins at this frame."""
        if name in self.bindings:
            return self.bindings[name]
        if self.parent is None:
            raise LispError("unknown name: " + name)
        return self.parent.lookup(name)

class Function:
    """A function of the small Lisp: its parameters, its body, and its environment."""

    def __init__(self, parameters, body, env):
        self.parameters = parameters
        self.body = body
        self.env = env
```

**The evaluator** has three special forms, and two functions that call
each other.

```python
def eval_define(e, env):
    """Evaluate (define name expression) or (define (name parameter ...) body)."""
    name, expression = e[1], e[2]
    if isinstance(name, tuple):
        name, expression = name[0], ("lambda", name[1:], expression)
    env.define(name, lisp_eval(expression, env))
    return name

def eval_if(e, env):
    """Evaluate (if test yes no). Every value except false is true."""
    if lisp_eval(e[1], env) is not False:
        return lisp_eval(e[2], env)
    return lisp_eval(e[3], env)

def eval_lambda(e, env):
    """Evaluate (lambda (parameter ...) body): make a function."""
    return Function(e[1], e[2], env)

SPECIAL_FORMS = {"define": eval_define, "if": eval_if, "lambda": eval_lambda}

def lisp_eval(e, env):
    """Return the value of the expression e in the environment env."""
    if isinstance(e, int):
        return e
    if isinstance(e, str):
        return env.lookup(e)
    if e[0] in SPECIAL_FORMS:
        return SPECIAL_FORMS[e[0]](e, env)
    function = lisp_eval(e[0], env)
    arguments = [lisp_eval(operand, env) for operand in e[1:]]
    return lisp_apply(function, arguments)

def lisp_apply(function, arguments):
    """Apply the function to the list of arguments, and return the result."""
    if isinstance(function, Function):
        frame = Frame(function.env)
        for name, value in zip(function.parameters, arguments):
            frame.define(name, value)
        return lisp_eval(function.body, frame)
    return function(arguments)
```

**The primitives** are functions of Python that take the list of their
arguments. `exactly` makes one from a function with a fixed number of
parameters.

```python
def exactly(count, function):
    """Return a primitive that calls function with exactly count arguments."""
    def primitive(arguments):
        if len(arguments) != count:
            raise LispError("wrong number of arguments")
        return function(*arguments)
    return primitive

BUILT_IN = {
    "true": True,
    "false": False,
    "+": exactly(2, lambda a, b: a + b),
    "-": exactly(2, lambda a, b: a - b),
    "*": exactly(2, lambda a, b: a * b),
    "quotient": exactly(2, lambda a, b: a // b),
    "=": exactly(2, lambda a, b: a == b),
    "<": exactly(2, lambda a, b: a < b),
}

def global_frame():
    """Return a new global frame that binds the names of the table BUILT_IN."""
    frame = Frame(None)
    for name in BUILT_IN:
        frame.define(name, BUILT_IN[name])
    return frame

def run(program, env):
    """Evaluate every expression of the text program in env; return the last value."""
    tokens = tokenize(program)
    value = None
    while len(tokens) > 0:
        value = lisp_eval(read_from(tokens), env)
    return value
```

```python
>>> env = global_frame()
>>> run("(define (fact n) (if (= n 0) 1 (* n (fact (- n 1)))))", env)
'fact'
>>> run("(fact 10)", env)
3628800
>>> run("(define (make-adder n) (lambda (k) (+ k n)))", env)
'make-adder'
>>> run("((make-adder 3) 4)", env)
7
```

A recursive function and a function that returns a function, in about
a hundred lines. Every rule that you learned for Python in the first
five weeks has a place on this page:

| The rule | You met it in | Where it is on the page |
|---|---|---|
| A text is cut into tokens, and the tokens become a tree. | Week 14 | `tokenize` and `read_from` |
| A number is its own value. | Week 1 | the first case of `lisp_eval` |
| A name is looked up in the current frame, then in its parent, and so on. | Weeks 1 and 5 | `Frame.lookup` |
| To evaluate a combination, evaluate the operator and the operands, and apply the function to the arguments. | Week 1 | the last three lines of `lisp_eval` |
| A special form decides which of its parts are evaluated. | Week 2 | `SPECIAL_FORMS`, asked before anything is evaluated |
| A definition binds a name in the current frame. | Week 1 | `eval_define` |
| A function keeps the environment in which it was created. | Week 5 | `eval_lambda` |
| A call makes a new frame whose parent is the environment of the function, and evaluates the body there. | Week 5 | `Frame(function.env)` in `lisp_apply` |
| A mistake of the user is an exception with a class of its own. | Week 14 | `raise LispError(...)` |

The version of Week 15 has more: `check_form` and `numeric`, which
report a program that is written wrongly, numbers with a point,
arithmetic with any number of operands, `quote`, `begin`, and lists.
The examination asks about that version. This page is its skeleton.

### 11. A language of pictures

Look for the line of `lisp_eval` or `lisp_apply` that knows what a
number is. There is the first case of `lisp_eval`, which lets a number
stand in a program. And that is all: the evaluator never adds and never
compares. It hands values from one primitive to the next, and only the
primitives look inside them.

So the evaluator can work with a kind of value that it has never heard
of. Give it the pictures of the first two hours:

```python
PICTURES = {
    "star": picture("*"),
    "hash": picture("#"),
    "space": picture(" "),
    "blank": exactly(2, blank),
    "beside": exactly(2, beside),
    "above": exactly(2, above),
    "flip": exactly(1, flip),
    "width": exactly(1, width),
    "height": exactly(1, height),
}

def picture_frame():
    """Return a new global frame that also binds the names of the table PICTURES."""
    frame = global_frame()
    for name in PICTURES:
        frame.define(name, PICTURES[name])
    return frame
```

```python
>>> env = picture_frame()
>>> show(run("(beside star (above star star))", env))
**
 *
>>> show(run("(beside (flip (above star (beside star star))) hash)", env))
 *#
**
```

That is a language of pictures. Nothing of the interpreter was
changed: no line of the reader, of `lisp_eval`, or of `lisp_apply`.
A table of nine entries was added. This is the growth by addition of
Week 11: the interpreter is written against two tables, the special
forms and the primitives, so a new language is a matter of new entries.
And because the interpreter already has `define`, `if`, and `lambda`,
the new language has names, case analysis, recursion, and functions that
return functions from its first minute:

```python
TRIANGLE = """
(define (grow small)
  (above (beside (blank (quotient (+ (width small) 1) 2) 1) small)
         (beside small (beside space small))))

(define (triangle n)
  (if (= n 0)
      star
      (grow (triangle (- n 1)))))
"""
```

```python
>>> run(TRIANGLE, env)
'triangle'
>>> show(run("(triangle 3)", env))
       *
      * *
     *   *
    * * * *
   *       *
  * *     * *
 *   *   *   *
* * * * * * * *
>>> deep = run("(triangle 30)", env)
>>> width(deep), height(deep)
(2147483647, 1073741824)
```

`grow` does the work of the name `small` in section 3: its parameter
names the smaller triangle, so that the triangle is computed once and
used three times. A call that exists to give a value a name is what
`let` stands for in Lisp (Week 15, practice problem 4). The last two
lines show the layers at work: the program is written in the small
Lisp, the interpreter that runs it is written in Python, and the
picture that comes out is the rule of section 6, which a picture made
of rows could never hold.

Functions that take and return functions came with the interpreter too:

```python
>>> run("""
... (define (repeated f n)
...   (if (= n 0)
...       (lambda (p) p)
...       (lambda (p) (f ((repeated f (- n 1)) p)))))
... (define (twin p) (beside p (flip p)))
... """, env)
'twin'
>>> show(run("((repeated grow 2) star)", env))
   *
  * *
 *   *
* * * *
>>> show(run("((repeated twin 2) (triangle 1))", env))
 *  *  *  *
* ** ** ** *
```

A mistake in a program of the new language is reported in the words of
that language, by the two `raise` statements that were there already:

```python
>>> run("(besides star star)", env)
Traceback (most recent call last):
  ...
LispError: unknown name: besides
>>> run("(beside star)", env)
Traceback (most recent call last):
  ...
LispError: wrong number of arguments
```

> **Lisp connection.** This is how Lisp has been used since the
> beginning: not as one language, but as a material for making
> languages. A new field gets its own primitives, and the means of
> combination and of abstraction are there already. SICP calls it
> **metalinguistic abstraction**, and says about the evaluator: "The
> evaluator, which determines the meaning of expressions in a
> programming language, is just another program." The teams of the
> hackathon in Week 14 did the same thing in one day.

#### Try it now [Core live] — a carpet in the language of pictures (6 minutes)

Write the carpet of section 3 in the language of pictures: `(carpet n)`
is the picture `hash` for `n` = 0. Define a function `(ring small)`
first, which puts eight copies of `small` around a hole, so that
`(carpet (- n 1))` is evaluated once.

<details>
<summary>Reveal solution</summary>

```python
CARPET = """
(define (three a b c) (beside a (beside b c)))

(define (ring small)
  (above (three small small small)
         (above (three small (blank (width small) (height small)) small)
                (three small small small))))

(define (carpet n)
  (if (= n 0)
      hash
      (ring (carpet (- n 1)))))
"""
```

```python
>>> env = picture_frame()
>>> run(CARPET, env)
'carpet'
>>> show(run("(carpet 1)", env))
###
# #
###
>>> show(run("(carpet 2)", env))
#########
# ## ## #
#########
###   ###
# #   # #
###   ###
#########
# ## ## #
#########
>>> width(run("(carpet 5)", env))
243
```

`three` is a means of abstraction of the new language, written in the
new language. The program has the same parts as the Python function
`carpet`, in the same order. What `hole`, `full`, and `small` were
there, the parameters of `three` and `ring` are here.

</details>

### 12. Layers

Put the three hours on top of each other.

```text
   (define (triangle n) ...)              a program in the language of pictures
 ----------------------------------------
   star  hash  space  blank
   beside  above  flip  width  height     the names of its global frame
 ========================================
   tokenize  read_from  lisp_eval
   lisp_apply  Frame  Function            the interpreter
 ========================================
   picture  blank  width  height  show
   beside  above  flip  upside_down       pictures as a data type
 ----------------------------------------
   tuples, strings, functions             Python
```

Each layer is a small language, and each passes the test of Week 1.

| Layer | Primitives | Means of combination | Means of abstraction |
|---|---|---|---|
| Python | numbers, strings, built-in functions | expressions, calls, tuples | `def`, `lambda`, `class` |
| Pictures in Python | `picture`, `blank` | `beside`, `above`, `flip`, `upside_down` | those of Python |
| The language of pictures | `star`, `hash`, `space`, numbers | combinations such as `(beside a b)` | `define`, `lambda` |

SICP has a name for a system that is built in this way, **stratified
design**, and one sentence for it: "The language used at each level of
a stratified design has primitives, means of combination, and means of
abstraction appropriate to that level of detail."

The lines between the layers are barriers, and each one was crossed in
this lecture *from one side only*:

- The representation of pictures changed in section 6, and `triangle`
  did not notice.
- The interpreter got a new kind of value in section 11, and the
  pictures did not notice: `beside` is the function of section 6.
- A program in the language of pictures does not notice whether its
  pictures are rows or rules, or whether its interpreter is the page of
  section 10 or the full one of Week 15.

A change that stays inside its layer is a small change. That is the
practical reason for all three kinds of abstraction: they decide in
advance where a change can stop.

#### Try it now [Core live] — which layer? (4 minutes)

For each wish, name the layer that has to change, and say what stays
as it is.

1. `beside` should leave one empty column between its two pictures.
2. A picture should be stored by its columns, not by its rows.
3. The language of pictures should have `let`.
4. The language of pictures should have a primitive `frame` that puts
   a border around a picture.
5. `(triangle 3)` should stand on its tip.

<details>
<summary>Reveal solution</summary>

1. The data type of pictures: the function `beside`, in whichever
   representation is used. The interpreter stays, and so does every
   program, but every picture that was made with `beside` now looks
   different, in Python and in the language of pictures. A change of a
   promise, unlike a change of a representation, reaches everything
   above it.
2. The nine functions below the barrier, and nothing else. This is the
   change of section 6 once more.
3. The interpreter: one more function `eval_let` and one more entry of
   `SPECIAL_FORMS`. `lisp_eval`, `lisp_apply`, and the pictures stay.
4. The table `PICTURES`: one entry, `"frame": exactly(1, framed)`. The
   function `framed` exists already and is written with the nine
   functions, so not even the data type changes.
5. The program in the language of pictures. `flip` does not help,
   because it exchanges left and right. Either the program is written
   again with the two triangles on top, or the table `PICTURES` gets
   one more entry for `upside_down`, which exists.

</details>

### 13. Below Python

The picture of section 12 ends with a line "Python". Below that line
the layers go on. The Python that ran all your programs is itself an
interpreter: a reader, frames, and a function that evaluates, as on the
page of section 10, only much larger. It is written in the language
**C**. A program in C is not interpreted. Another program, a
**compiler**, translates it once into the instructions of the machine,
and then the machine runs it. The course that follows this one teaches
C and then C++. Here is a first look at what changes and what does not.

**What does not change.** This is Euclid's algorithm of Week 3 in
Python and in C.

```python
def gcd(a, b):
    while b != 0:
        a, b = b, a % b
    return a
```

```c
int gcd(int a, int b) {
    while (b != 0) {
        int r = a % b;
        a = b;
        b = r;
    }
    return a;
}
```

The state variables, the condition, the update, the invariant, and the
proof that the loop ends are the same. What you learned about this
function in Week 3 is true of both programs. The differences are in
the notation: braces where Python has a colon and an indented suite, a
semicolon after every statement, and three assignments where Python
rebinds two names at once.

**What changes: types.** The word `int` stands in front of every name
of the C program. In Python a *value* has a type, and a name may be
bound to a number now and to a string later. In C a *name* has a type
that is fixed when the program is written, and the compiler refuses a
program that uses a name against its type, before the program has run
once. An `int` is also not the integer of Python. It has a fixed size,
on most computers 32 bits, and its largest value is 2147483647. That
is exactly the width of `triangle(30)` in section 6: Python computed it
without a thought, and the width of `triangle(31)` would not fit into
an `int`. When a computation leaves the range of `int`, C reports
nothing, and the result is not defined.

**What changes: memory.** Here is the pair of Week 6 in C, and the sum
of a linked list of Week 7.

```c
struct pair {
    int first;
    struct pair *rest;
};

struct pair *make_pair(int first, struct pair *rest) {
    struct pair *p = malloc(sizeof(struct pair));
    p->first = first;
    p->rest = rest;
    return p;
}

int total(struct pair *s) {
    if (s == NULL) {
        return 0;
    }
    return s->first + total(s->rest);
}
```

A `struct pair` is a box with two parts, and `struct pair *` is a
**pointer**: the place in the memory where such a box is. The
box-and-pointer diagrams that you have drawn since Week 6 are an exact
picture of this program. `NULL` is the empty list, and `total` has the
two cases that it had in Week 7. The new word is `malloc`. It asks for
the memory of one box, and from then on the box belongs to the program
until the program gives it back:

```c
void free_list(struct pair *s) {
    while (s != NULL) {
        struct pair *next = s->rest;
        free(s);
        s = next;
    }
}
```

In Python you never wrote such a function. Python keeps an object as
long as a name or another object refers to it, and frees it afterwards
(Week 15, section 13). In C the program decides. If it frees a box too
early, a pointer leads to memory that is used for something else. If
it never frees the box, the memory is lost. Even the small loop above
has to read `s->rest` *before* it frees `s`. Deciding which part of a
program is responsible for which piece of memory is called
**ownership**, and it is a main subject of the next course.

**What comes back in C++.** C++ adds to C most of what Part IV of this
course was about, with the control over memory of C.

| In this course | In C | In C++ |
|---|---|---|
| A name can be bound to a value of any type (Week 1) | every name has a fixed type | the same |
| Integers of any size (Week 1) | `int`, with a fixed number of bits | the same |
| The frame of a call (Weeks 1 and 5) | memory of the call, gone when the call returns | the same |
| A frame that lives on: closures (Weeks 5 and 10) | not available | lambda expressions |
| Pairs and linked lists (Weeks 6 and 7) | `struct`, pointers, `malloc`, and `free` | classes that free their own memory |
| Lists that grow (Weeks 7 and 10) | arrays of a fixed size | `std::vector` |
| Dictionaries and sets (Week 10) | written by hand | `std::map`, `std::set` |
| Classes and special methods (Week 11) | `struct` and functions | classes and operators |
| Iterators and the `for` statement (Week 12) | a loop over positions or pointers | iterators and a `for` over a container |
| Exceptions (Week 14) | return values that report an error | exceptions |
| A reader, a tree, an evaluator (Weeks 14 and 15) | the same design | the same design |
| Python frees what nobody refers to (Week 15) | the program frees | objects free what they own when they go away |

Here is the sum of the odd squares of Week 7 in C++, as a taste. A
`std::vector<int>` is a list whose items are all of the type `int`.

```cpp
std::vector<int> squares;
for (int k = 1; k <= 5; k++) {
    squares.push_back(k * k);
}
int total = 0;
for (int x : squares) {
    if (x % 2 == 1) {
        total = total + x;
    }
}
```

The last line of the table means that you already know the plan of the
largest program of the next course: a reader that turns a text into a
tree, and a recursive function that walks over the tree.

> **Supporting.** An interpreter walks over the tree of a program every
> time the program runs. A compiler walks over it once and writes
> instructions for a simpler machine, and that machine does the rest.
> The example program `machine.py` shows such a machine, with a stack
> and eight instructions, and practice problem 16 asks for the
> compiler: a function that turns an expression of Week 14 into a
> program for it.

### 14. What you can do now

The first lecture began with a question: why learn to program when an
AI system writes a program in seconds? The answer named three things
that remain. Look at them again, with the tools that you have now.

| What remains | Tools of this course |
|---|---|
| **Saying exactly what you want** | a docstring with examples (Week 1); a case analysis that leaves nothing out (Week 2); the promises of a data type and its invariant (Week 6); the syntax and the meaning of a language (Week 14) |
| **Judging whether the result is right** | the substitution model (Week 1) and the environment model (Weeks 5 and 10); the state table and the invariant of a loop (Week 3); the leap of faith (Week 4); tests on both sides of every boundary (Week 2); orders of growth (Week 4); the question what is shared and in which orders its users can act (Weeks 10 and 13) |
| **Taking a large problem apart** | functions as black boxes (Week 1); higher-order functions (Week 5); abstraction barriers (Week 6); sequences as interfaces (Week 7); objects and tables of operations (Week 11); generators and streams (Weeks 12 and 13); languages (Weeks 14 and 15) |

None of these tools is a part of Python. Python was the notation in
which you learned them, and they will be the same in C, in C++, and in
whatever comes after. The book behind this course says it in its
preface: "First, we want to establish the idea that a computer language
is not just a way of getting a computer to perform operations but
rather that it is a novel formal medium for expressing ideas about
methodology. Thus, programs must be written for people to read, and
only incidentally for machines to execute." The second sentence stood
in the first lecture. You can now read the first one as well.

---

## Summary

- The course showed three kinds of **abstraction**. A function hides
  how a value is computed (Weeks 1 to 5). A data type hides how a value
  is represented, when it is computed, and where its state is kept
  (Weeks 6 to 13). A language hides how a description is carried out
  (Weeks 14 and 15).
- Every layer of a program is a small language with **primitives**,
  **means of combination**, and **means of abstraction**.
- A means of combination has the **closure property** if its results
  can be combined in the same way: pictures made of pictures, pairs of
  pairs, expressions inside expressions.
- Functions that **return** values can be combined, and a function that
  prints can only come last.
- Do not make the same recursive call twice: **name the value**. One
  value may stand in many places as long as nothing changes it.
- The functions that know a representation form an **abstraction
  barrier**. A representation may change below it, even from stored
  rows to a rule that computes, and the programs above it stay as they
  are, because a type is what its functions promise.
- A **value** never changes and can be shared without care. An
  **object** with state makes some problems simple, and it makes time
  and sharing a part of the program.
- A **list** holds all its items, a **generator** produces them once on
  demand, and a **stream** produces them on demand and keeps them.
- An **evaluator** passes values from primitive to primitive and does
  not look inside them. So a language gets a new kind of value by new
  primitives alone, and keeps its names, its special forms, and its
  functions.
- A system built in layers is a **stratified design**: a change stays
  inside one layer.
- Below Python is an interpreter written in **C**. C fixes the type of
  every name and leaves the memory to the program; **C++** adds classes,
  containers, and objects that free what they own. The ideas of this
  course are the same there.

---

## Self-check: what would Python display?

Predict the display of each numbered item, then open the answers. Each item
starts in a fresh interpreter. The items go through the course from
Week 1 to Week 15.

**1.**

```python
seen = []

def note(x):
    seen.append(x)
    return x

value = note(0) and note(1)
other = note(2) or note(3)
print(value, other, seen)
```

**2.**

```python
def collapse(n):
    if n < 10:
        return n
    return collapse(n // 10 + n % 10)

steps = 0
m = 987
while m >= 10:
    m = m // 10 + m % 10
    steps += 1
print(collapse(987), m, steps)
```

**3.**

```python
def make_scaler(k):
    return lambda x: x * k

def twice(f):
    return lambda x: f(f(x))

k = 100
triple = make_scaler(3)
print(triple(2), twice(triple)(2), twice(twice)(triple)(1))
```

**4.**

```python
from functools import reduce

words = ["data", "is", "a", "kind", "of", "value"]
lengths = [len(w) for w in words if len(w) > 1]
longest = reduce(lambda a, b: a if len(a) >= len(b) else b, words)
print(lengths, longest, words[1:3] + words[-1:], "".join([w[0] for w in words]))
```

**5.**

```python
def size(e):
    if not isinstance(e, tuple):
        return 1
    return sum([size(part) for part in e[1:]])

def worth(e):
    if not isinstance(e, tuple):
        return e
    numbers = [worth(part) for part in e[1:]]
    if e[0] == "+":
        return sum(numbers)
    return max(numbers)

e = ("+", 1, ("max", 2, ("+", 3, 4), 5), ("+", 6))
print(size(e), worth(e), size(("+",)), worth(("+",)))
```

**6.**

```python
class Counter:
    total = 0

    def __init__(self):
        self.items = []

    def add(self, x):
        self.items.append(x)
        Counter.total += 1

first = Counter()
second = Counter()
alias = first
first.add("a")
alias.add("b")
second.add("c")
copy = first.items[:]
copy.append("d")
print(first.items, second.items, Counter.total, alias is first, len(copy))
```

**7.**

```python
def evens():
    k = 0
    while True:
        yield k
        k += 2

gen = evens()
head = [next(gen), next(gen)]
later = [x for _, x in zip(range(2), gen)]
thunks = []
for k in range(3):
    thunks.append(lambda: k * 10)
print(head, later, [thunk() for thunk in thunks])
```

**8.**

```python
def evaluate(e, env):
    if isinstance(e, str):
        return env[e]
    if not isinstance(e, tuple):
        return e
    if e[0] == "let":
        inner = dict(env)
        inner[e[1]] = evaluate(e[2], env)
        return evaluate(e[3], inner)
    return sum([evaluate(part, env) for part in e[1:]])

tests = [("let", "x", 5, ("+", "x", "y")), ("+", "x", "z"),
         ("let", "y", "x", ("+", "y", "y"))]
outcomes = []
for test in tests:
    try:
        outcomes.append(evaluate(test, {"x": 1, "y": 2}))
    except KeyError:
        outcomes.append("unknown name")
print(outcomes)
```

<details>
<summary>Reveal answers</summary>

```python
>>> print(value, other, seen)
0 2 [0, 2]
>>> print(collapse(987), m, steps)
6 6 3
>>> print(triple(2), twice(triple)(2), twice(twice)(triple)(1))
6 18 81
>>> print(lengths, longest, words[1:3] + words[-1:], "".join([w[0] for w in words]))
[4, 2, 4, 2, 5] value ['is', 'a', 'value'] diakov
>>> print(size(e), worth(e), size(("+",)), worth(("+",)))
6 14 0 0
>>> print(first.items, second.items, Counter.total, alias is first, len(copy))
['a', 'b'] ['c'] 3 True 3
>>> print(head, later, [thunk() for thunk in thunks])
[0, 2] [4, 6] [20, 20, 20]
>>> print(outcomes)
[7, 'unknown name', 2]
```

- Item 1 (Weeks 1 and 2): `and` stops at the first false operand and
  returns it, so `note(1)` is never called. `or` stops at the first
  true operand. The list shows which calls were made.
- Item 2 (Weeks 3 and 4): the recursive call of `collapse` is a tail
  call, so the function describes an iterative process, and the loop
  is the same process with `m` as its state variable: 987, 105, 15, 6.
- Item 3 (Week 5): the `k` in the lambda expression is the parameter
  of `make_scaler`, not the global `k`. `twice(twice)` applies `twice`
  to the result of `twice`, so `triple` is applied four times.
- Item 4 (Weeks 6 and 7): the comprehension filters and maps. `reduce`
  keeps the earlier word when two are equally long, so `"data"` wins
  against `"kind"` and loses against `"value"`. The slices make new
  lists.
- Item 5 (Weeks 8 and 9): both functions have the two cases of a
  function on expressions. `size` counts the leaves, and `worth`
  adds or takes the largest. For an operator without operands both
  sums are over an empty list.
- Item 6 (Weeks 10 and 11): `alias` is a second name of the first
  object. `total` is an attribute of the class, one value for all
  instances. The slice copies the list, so `"d"` goes into the copy
  alone.
- Item 7 (Weeks 12 and 13): a generator has one place, and the
  comprehension goes on where the two calls of `next` stopped. The
  three thunks share the one name `k` of the loop, and they look it
  up when they are called, when it is 2.
- Item 8 (Weeks 14 and 15): `let` evaluates its expression in the
  outer environment and its body in a copy with one more binding.
  The unknown name raises a `KeyError`, and the `try` statement
  turns it into an answer for that test and goes on with the next.

</details>

---

## Looking ahead

This was the last lecture of the course. The course on C and C++ comes
next. It starts from what you know and takes away one comfort after
the other: first the types that Python found out by itself, then the
memory that Python managed. The pairs, the trees, the reader, and the
evaluator will all be there again.

If you want to read on in the meantime, SICP has much that this course
left out: the tools for programs that run at the same time (section
3.4, where Week 13 stopped at the question), an evaluator with lazy
evaluation (4.2), one that searches for answers (4.3), a language of
logic (4.4), and in Chapter 5 the machine below the evaluator and a
compiler for it. You have every tool that those chapters need.

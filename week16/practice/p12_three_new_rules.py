# Week 16 Practice - Problem 12 - Intermediate (about 20 minutes)
# Check the examples:  python3 -m doctest p12_three_new_rules.py

"""
# Three New Rules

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

## Restrictions

- Do not import anything.
"""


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

"""Week 16 example: a second representation of pictures.

In pictures.py a picture is a tuple of strings. Here a picture is a tuple
(width, height, rule), and the rule is a function: rule(x, y) returns the
character in column x of row y. Nothing is stored. A picture computes a
character when somebody asks for it.

The file has two parts.

- Below the barrier: the nine functions of pictures.py, written again for
  the new representation, and three more: char_at, rows, window.
- Above the barrier: triangle, carpet, framed, four. Their statements are
  copied from pictures.py, and not one character of them is changed (only
  some examples in the docstrings are other ones). They never look inside
  a picture, so they cannot notice that a picture is something else now.

Why are they copied, and not imported? A function looks up the names of
its body in the global frame of the file in which it was defined. The
triangle of pictures.py would find the beside of pictures.py. The
functions compose, identity, and repeated use no name of the picture
layer at all, so this file imports them.

Run this file:    python3 rule_pictures.py

Before you run it: triangle(30) has more than two thousand million
columns. How many calls of triangle make it? Can this program show the
last four rows of it?
"""

from pictures import compose, identity, repeated


# ---------------------------------------------------------------------------
# Below the barrier: a picture is (width, height, rule).
# ---------------------------------------------------------------------------

def picture(*lines):
    """Return the picture with these lines, from top to bottom.

    >>> p = picture("*", "**", "***")
    >>> width(p), height(p), char_at(p, 1, 2), char_at(p, 1, 0)
    (3, 3, '*', ' ')
    """
    longest = max([len(line) for line in lines])

    def at(x, y):
        if x < len(lines[y]):
            return lines[y][x]
        return " "
    return (longest, len(lines), at)


def blank(w, h):
    """Return a picture of w columns and h rows that shows nothing.

    >>> rows(blank(2, 3))
    ('  ', '  ', '  ')
    """
    return (w, h, lambda x, y: " ")


def width(p):
    """Return the number of columns of the picture p."""
    return p[0]


def height(p):
    """Return the number of rows of the picture p."""
    return p[1]


def char_at(p, x, y):
    """Return the character of p in column x of row y, and a space outside p.

    >>> p = picture("ab", "cd")
    >>> char_at(p, 0, 0), char_at(p, 1, 1), char_at(p, 2, 0), char_at(p, 0, -1)
    ('a', 'd', ' ', ' ')
    """
    if 0 <= x < width(p) and 0 <= y < height(p):
        return p[2](x, y)
    return " "


def beside(p, q):
    """Return the picture with p on the left and q on the right.

    >>> rows(beside(picture("ab", "cd"), picture("x")))
    ('abx', 'cd ')
    """
    w = width(p)

    def at(x, y):
        if x < w:
            return char_at(p, x, y)
        return char_at(q, x - w, y)
    return (w + width(q), max(height(p), height(q)), at)


def above(p, q):
    """Return the picture with p on top of q.

    >>> rows(above(picture("ab"), picture("*")))
    ('ab', '* ')
    """
    h = height(p)

    def at(x, y):
        if y < h:
            return char_at(p, x, y)
        return char_at(q, x, y - h)
    return (max(width(p), width(q)), h + height(q), at)


def flip(p):
    """Return the mirror image of p: left and right change places.

    >>> rows(flip(picture("ab", "c")))
    ('ba', ' c')
    """
    w = width(p)
    return (w, height(p), lambda x, y: char_at(p, w - 1 - x, y))


def upside_down(p):
    """Return p with its top at the bottom.

    >>> rows(upside_down(picture("ab", "c")))
    ('c ', 'ab')
    """
    h = height(p)
    return (width(p), h, lambda x, y: char_at(p, x, h - 1 - y))


def rows(p):
    """Return the rows of the picture p, from top to bottom, as a tuple of strings.

    The result is a picture in the representation of pictures.py.

    >>> rows(picture("*", "**", "***"))
    ('*  ', '** ', '***')
    """
    return tuple(["".join([char_at(p, x, y) for x in range(width(p))])
                  for y in range(height(p))])


def show(p):
    """Print the picture p, without the spaces at the ends of its rows.

    >>> show(picture("*", "**", "***"))
    *
    **
    ***
    """
    for row in rows(p):
        print(row.rstrip())


def window(p, left, top, w, h):
    """Return the part of p that is w columns wide and h rows high and
    whose top left corner is in column left of row top.

    >>> rows(window(picture("abcd", "efgh", "ijkl"), 1, 1, 2, 2))
    ('fg', 'jk')
    """
    return (w, h, lambda x, y: char_at(p, left + x, top + y))


# Three variations that only this representation makes easy.

def checks(w, h):
    """Return a picture of w columns and h rows with the pattern of a chessboard.

    No row of it is written anywhere: the rule is a formula.

    >>> rows(checks(5, 2))
    ('# # #', ' # # ')
    """
    return (w, h, lambda x, y: "#" if (x + y) % 2 == 0 else " ")


def disc(radius):
    """Return a picture of a filled circle.

    >>> show(disc(2))
      o
     ooo
    ooooo
     ooo
      o
    """
    size = 2 * radius + 1

    def at(x, y):
        if (x - radius) ** 2 + (y - radius) ** 2 <= radius * radius:
            return "o"
        return " "
    return (size, size, at)


def watched(p, asked):
    """Return a picture that looks like p, and that appends (x, y) to the list
    asked every time it is asked for a character.

    >>> asked = []
    >>> p = watched(picture("ab"), asked)
    >>> char_at(beside(p, p), 3, 0), asked
    ('b', [(1, 0)])
    """
    def at(x, y):
        asked.append((x, y))
        return char_at(p, x, y)
    return (width(p), height(p), at)


# ---------------------------------------------------------------------------
# Above the barrier: the statements of pictures.py, copied without a change.
# ---------------------------------------------------------------------------

star = picture("*")
space = picture(" ")
tile = picture("*", "**", "***")


def indented(p):
    """Return p with a margin of four columns on its left.

    >>> rows(indented(picture("ab", "c")))
    ('    ab', '    c ')
    """
    return beside(blank(4, 1), p)


def triangle(n):
    """Return the Sierpinski triangle of order n.

    >>> rows(triangle(2))
    ('   *   ', '  * *  ', ' *   * ', '* * * *')
    >>> width(triangle(30)), height(triangle(30))
    (2147483647, 1073741824)
    """
    if n == 0:
        return star
    small = triangle(n - 1)
    margin = blank((width(small) + 1) // 2, 1)
    return above(beside(margin, small), beside(small, beside(space, small)))


def carpet(n):
    """Return the carpet of order n.

    >>> show(carpet(1))
    ###
    # #
    ###
    """
    if n == 0:
        return picture("#")
    small = carpet(n - 1)
    hole = blank(width(small), height(small))
    full = beside(small, beside(small, small))
    return above(full, above(beside(small, beside(hole, small)), full))


def framed(p):
    """Return p with a border around it.

    >>> show(framed(picture("hi")))
    +--+
    |hi|
    +--+
    """
    edge = picture("+" + "-" * width(p) + "+")
    side = picture(*["|" for _ in range(height(p))])
    return above(edge, above(beside(side, beside(p, side)), edge))


def four(top_left, top_right, bottom_left, bottom_right):
    """Return a function that makes one picture of four changed copies of a picture.

    >>> show(four(identity, flip, upside_down, turned)(tile))
    *    *
    **  **
    ******
    ******
    **  **
    *    *
    """
    def combined(p):
        top = beside(top_left(p), top_right(p))
        bottom = beside(bottom_left(p), bottom_right(p))
        return above(top, bottom)
    return combined


turned = compose(flip, upside_down)
mirrored = four(identity, flip, upside_down, turned)


# The example picture_language.py imports this file, so the demonstration
# runs only when the file itself is the program (see the end of pictures.py).
if __name__ == "__main__":
    print("1. The programs of the first hour, with pictures that are rules")
    print("    tile is the value (3, 3, function): no row is stored in it.")
    print("    Is tile[2] a function?", callable(tile[2]))
    print("    rows(tile) computes the rows:", rows(tile))
    print("    triangle(3), from the text that pictures.py has:")
    show(indented(triangle(3)))
    print("    repeated(framed, 2)(carpet(1)):")
    show(indented(repeated(framed, 2)(carpet(1))))

    print()
    print("2. A picture that is too large to store")
    big = triangle(30)
    print(f"    triangle(30) has {width(big)} columns and {height(big)} rows.")
    print("    31 calls of triangle made it. Its top, through a window:")
    show(indented(window(big, width(big) // 2 - 7, 0, 15, 8)))
    print("    Its bottom left corner, a thousand million rows further down:")
    show(indented(window(big, 0, height(big) - 4, 24, 4)))

    print()
    print("3. Pictures from a formula")
    board = checks(10 ** 9, 10 ** 9)
    print("    checks(10 ** 9, 10 ** 9), a window in the middle, with a frame:")
    show(indented(framed(window(board, 5 * 10 ** 8, 5 * 10 ** 8, 12, 3))))
    print("    beside(disc(3), beside(space, flip(triangle(2)))):")
    show(indented(beside(disc(3), beside(space, flip(triangle(2))))))

    print()
    print("4. What it costs: a rule computes its character at every question")
    asked = []
    one = watched(star, asked)
    line = repeated(lambda q: beside(one, q), 9)(one)
    print("    line is ten watched stars side by side:", rows(line))
    print("    Questions to the star for these rows:", len(asked))
    rows(line)
    rows(line)
    print("    After two more calls of rows(line):", len(asked))
    stored = picture(*rows(line))
    before = len(asked)
    rows(stored)
    rows(stored)
    print("    stored = picture(*rows(line)) keeps the characters.")
    print("    Questions to the star for two calls of rows(stored):",
          len(asked) - before)

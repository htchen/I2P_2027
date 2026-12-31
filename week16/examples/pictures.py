"""Week 16 example: pictures made of characters.

A picture is a rectangle of characters. This file is the first layer of
the lecture, and it has the three parts that every layer has.

- The primitives: picture, blank, width, height, show.
- The means of combination: beside, above, flip, upside_down. They take
  pictures and return a picture, so their results can be combined again.
- The means of abstraction: def. With it the file names larger pictures
  (triangle, carpet) and functions that take and make functions on
  pictures (framed, repeated, four, both).

Only the first nine functions know that a picture is a tuple of strings.
Everything below the line "Above the barrier" reaches a picture through
these nine names. The example rule_pictures.py runs the same text with
another representation.

Three other examples of this week import this file. So its demonstration
stands at the end under `if __name__ == "__main__":`, as in lisp.py of
Week 15.

Run this file:    python3 pictures.py

Before you run it: triangle(3) has 8 rows and 15 columns. How many rows
and columns has triangle(10)? The function below is called 11 times to
make it. How often would the first version of the lecture be called, the
one with three recursive calls in its last line?
"""


# ---------------------------------------------------------------------------
# Below the barrier: the nine functions that know what a picture is.
# ---------------------------------------------------------------------------

def picture(*lines):
    """Return the picture with these lines, from top to bottom.

    Lines that are shorter than the longest one are filled with spaces.

    >>> picture("*", "**", "***")
    ('*  ', '** ', '***')
    """
    longest = max([len(line) for line in lines])
    return tuple([line + " " * (longest - len(line)) for line in lines])


def blank(w, h):
    """Return a picture of w columns and h rows that shows nothing.

    >>> blank(2, 3)
    ('  ', '  ', '  ')
    """
    return tuple([" " * w for _ in range(h)])


def width(p):
    """Return the number of columns of the picture p.

    >>> width(picture("*", "**", "***")), width(blank(5, 2))
    (3, 5)
    """
    return len(p[0])


def height(p):
    """Return the number of rows of the picture p.

    >>> height(picture("*", "**", "***")), height(blank(5, 2))
    (3, 2)
    """
    return len(p)


def show(p):
    """Print the picture p, without the spaces at the ends of its rows.

    >>> show(picture("*", "**", "***"))
    *
    **
    ***
    >>> print(show(picture("*")))
    *
    None
    """
    for row in p:
        print(row.rstrip())


def beside(p, q):
    """Return the picture with p on the left and q on the right.

    The tops are level. The shorter picture gets empty rows below it.

    >>> beside(picture("ab", "cd"), picture("x"))
    ('abx', 'cd ')
    """
    h = max(height(p), height(q))
    left = p + blank(width(p), h - height(p))
    right = q + blank(width(q), h - height(q))
    return tuple([a + b for a, b in zip(left, right)])


def above(p, q):
    """Return the picture with p on top of q.

    The left sides are level. The narrower picture gets spaces on its right.

    >>> above(picture("ab"), picture("*"))
    ('ab', '* ')
    """
    w = max(width(p), width(q))
    return tuple([row + " " * (w - len(row)) for row in p + q])


def flip(p):
    """Return the mirror image of p: left and right change places.

    >>> flip(picture("ab", "c"))
    ('ba', ' c')
    """
    return tuple([row[::-1] for row in p])


def upside_down(p):
    """Return p with its top at the bottom.

    >>> upside_down(picture("ab", "c"))
    ('c ', 'ab')
    """
    return p[::-1]


# ---------------------------------------------------------------------------
# Above the barrier: no function from here on looks inside a picture.
# ---------------------------------------------------------------------------

star = picture("*")
space = picture(" ")
tile = picture("*", "**", "***")


def indented(p):
    """Return p with a margin of four columns on its left.

    The demonstrations use it. The margin is a picture too.

    >>> indented(picture("ab", "c"))
    ('    ab', '    c ')
    """
    return beside(blank(4, 1), p)


def cost(n):
    """Return the number of calls of triangle that triangle(n) leads to,
    if triangle has three recursive calls in its last line.

    >>> cost(2), cost(3), cost(8)
    (13, 40, 9841)
    """
    if n == 0:
        return 1
    return 1 + cost(n - 1) + cost(n - 1) + cost(n - 1)


def triangle(n):
    """Return the Sierpinski triangle of order n.

    The recursive call stands once, and its value has a name.

    >>> show(triangle(2))
       *
      * *
     *   *
    * * * *
    >>> width(triangle(3)), height(triangle(3))
    (15, 8)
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
    >>> width(carpet(3)), height(carpet(3))
    (27, 27)
    """
    if n == 0:
        return picture("#")
    small = carpet(n - 1)
    hole = blank(width(small), height(small))
    full = beside(small, beside(small, small))
    return above(full, above(beside(small, beside(hole, small)), full))


def compose(f, g):
    """Return the function that maps x to f(g(x)).

    >>> compose(flip, upside_down)(picture("ab", "c"))
    (' c', 'ba')
    """
    return lambda x: f(g(x))


def identity(x):
    """Return x.

    >>> identity(star)
    ('*',)
    """
    return x


def repeated(f, n):
    """Return the function that applies f n times.

    >>> repeated(lambda x: 2 * x, 10)(1)
    1024
    >>> repeated(flip, 2)(tile) == tile
    True
    """
    if n == 0:
        return identity
    return compose(f, repeated(f, n - 1))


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


def both(f, g):
    """Return the function that maps p to f(p) with g(p) on its right.

    >>> show(both(identity, flip)(tile))
    *    *
    **  **
    ******
    """
    return lambda p: beside(f(p), g(p))


turned = compose(flip, upside_down)
mirrored = four(identity, flip, upside_down, turned)
twin = both(identity, flip)


# Three variations. They are built from repeated, and so they show that a
# function on pictures can be made by a function, without a def of its own.

def row_of(p, n):
    """Return n copies of the picture p side by side. n is at least 1.

    >>> row_of(picture("ab"), 3)
    ('ababab',)
    """
    return repeated(lambda q: beside(p, q), n - 1)(p)


def stack_of(p, n):
    """Return n copies of the picture p, one above the other. n is at least 1.

    >>> stack_of(picture("ab"), 2)
    ('ab', 'ab')
    """
    return repeated(lambda q: above(p, q), n - 1)(p)


def grid(p, across, down):
    """Return a picture of `down` rows, each with `across` copies of p.

    >>> show(grid(picture("+-", "| "), 3, 2))
    +-+-+-
    | | |
    +-+-+-
    | | |
    """
    return stack_of(row_of(p, across), down)


# Python binds the name __name__ to "__main__" in the file that is run as a
# program, and to the name of the module in a file that is imported. So the
# demonstration runs with `python3 pictures.py`, and it does not run when
# another example says `from pictures import ...`.
if __name__ == "__main__":
    print("1. Primitives, and the means of combination")
    print("    tile is the value", tile)
    print("    show(tile), with a margin that is a picture too:")
    show(indented(tile))
    print("    beside(tile, flip(tile)):")
    show(indented(beside(tile, flip(tile))))
    print("    above(tile, upside_down(tile)):")
    show(indented(above(tile, upside_down(tile))))

    print()
    print("2. The closure property: a combination can be combined again")
    roof = beside(tile, flip(tile))
    house = above(roof, framed(blank(4, 2)))
    print("    house = above(roof, framed(blank(4, 2))):")
    show(indented(house))
    print("    row_of(house, 3):")
    show(indented(row_of(house, 3)))
    result = show(indented(star))
    print("    show printed that star and returned", result)

    print()
    print("3. Pictures that contain themselves")
    print("    triangle(3):")
    show(indented(triangle(3)))
    for n in [3, 10]:
        big = triangle(n)
        print(f"    triangle({n}) has {height(big)} rows and {width(big)} columns.")
    print("    With one recursive call, triangle(10) leads to 11 calls.")
    print("    With three recursive calls it leads to", cost(10), "calls.")
    print("    carpet(2):")
    show(indented(carpet(2)))

    print()
    print("4. Functions that take and make functions")
    print("    repeated(framed, 3)(star):")
    show(indented(repeated(framed, 3)(star)))
    print("    mirrored = four(identity, flip, upside_down, turned)")
    print("    beside(mirrored(tile), beside(space, mirrored(mirrored(tile)))):")
    show(indented(beside(mirrored(tile), beside(space, mirrored(mirrored(tile))))))
    print("    grid(framed(twin(tile)), 3, 2):")
    show(indented(grid(framed(twin(tile)), 3, 2)))

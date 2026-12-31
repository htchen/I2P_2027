"""Week 16 example: a turtle that changes, and rows on demand.

The pictures of this week are values: no function changes a picture. This
file has the two other ways of the course to describe something.

- An object with state (Weeks 10 and 11): a turtle that walks over squared
  paper and marks the squares it visits. Its place and its direction
  change with every call of a method.
- A series on demand (Weeks 12 and 13): the rows of a triangle from a
  generator without end, and the same rows as a stream.

Both meet the pictures at a plain value. marked(t.marks) takes the marks
of a turtle, as they are at one moment, and returns a picture.
picture(*rows) makes a picture of a list of strings, wherever the list
came from.

Run this file:    python3 turtle_and_rows.py

Before you run it: two turtles get the same three commands in a different
order. The first one does forward(3), turn_right(), forward(1). The
second one does turn_right(), forward(3), forward(1). Do they mark the
same squares? And if g is a generator of rows, what does the second of
two calls take(3, g) return: the same three rows, or the next three?
"""

from pictures import beside, flip, framed, indented, picture, show, space
from sicp import empty_stream, stream, stream_first, stream_rest


# ---------------------------------------------------------------------------
# An object with state: the turtle.
# ---------------------------------------------------------------------------

class Turtle:
    """A turtle that walks over squared paper and marks the squares it visits.

    x grows to the right and y grows downwards, as the rows of a picture do.

    >>> t = Turtle()
    >>> t.forward(2)
    >>> t.turn_right()
    >>> t.forward(1)
    >>> t.x, t.y, sorted(t.marks)
    (2, 1, [(0, 0), (1, 0), (2, 0), (2, 1)])
    """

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
    """Return the picture that has a star on every square (x, y) of the set.

    >>> marked({(0, 0), (1, 0), (2, 0), (2, 1)})
    ('***', '  *')
    >>> marked({(5, -3)})
    ('*',)
    """
    xs = [x for x, y in squares]
    ys = [y for x, y in squares]
    lines = ["".join(["*" if (x, y) in squares else " "
                      for x in range(min(xs), max(xs) + 1)])
             for y in range(min(ys), max(ys) + 1)]
    return picture(*lines)


def turn_left(t):
    """Turn the turtle t by a quarter of a circle to the left.

    The class has no method for it. Three turns to the right do the same,
    so the new operation needs no change of the class.

    >>> t = Turtle()
    >>> turn_left(t)
    >>> t.dx, t.dy
    (0, -1)
    """
    for _ in range(3):
        t.turn_right()


def walk(t, sides):
    """Let the turtle t walk each of the sides, with a turn to the right
    after each. The function changes the turtle and returns nothing.

    >>> t = Turtle()
    >>> walk(t, [8, 6, 6, 4, 4, 2, 2])
    >>> t.x, t.y, len(t.marks)
    (4, 4, 33)
    """
    for side in sides:
        t.forward(side)
        t.turn_right()


def stairs(n):
    """Return the picture of a staircase with n steps.

    The function makes a turtle, uses it, and returns a picture. Nobody
    outside can see the turtle, so stairs is a function like triangle: the
    same argument always gives the same value.

    >>> show(stairs(3))
    ***
      ***
        ***
          *
    """
    t = Turtle()
    for _ in range(n):
        t.forward(2)
        t.turn_right()
        t.forward(1)
        turn_left(t)
    return marked(t.marks)


# ---------------------------------------------------------------------------
# A series on demand: a generator, a pipeline of generators, a stream.
# ---------------------------------------------------------------------------

def triangle_rows():
    """Yield the rows of the triangle without end, from the top.

    >>> take(4, triangle_rows())
    ['*', '**', '* *', '****']
    """
    row = [1]
    while True:
        yield "".join(["*" if cell == 1 else " " for cell in row])
        middle = [(row[k] + row[k + 1]) % 2 for k in range(len(row) - 1)]
        row = [1] + middle + [1]


def take(n, iterable):
    """Return a list of the first n items of the iterable.

    >>> take(3, [5, 6, 7, 8, 9]), take(3, "ab")
    ([5, 6, 7], ['a', 'b'])
    """
    return [item for _, item in zip(range(n), iterable)]


def below(row):
    """Return the row of Pascal's triangle that stands below the row.

    >>> below([1, 3, 3, 1])
    [1, 4, 6, 4, 1]
    """
    return [1] + [row[k] + row[k + 1] for k in range(len(row) - 1)] + [1]


def marks(row):
    """Return a string for the row of numbers: a star for every odd number,
    and a space for every even one.

    >>> marks([1, 4, 6, 4, 1])
    '*   *'
    """
    return "".join(["*" if number % 2 == 1 else " " for number in row])


def pascal_rows():
    """Yield the rows of Pascal's triangle without end, each as a list.

    >>> take(5, pascal_rows())
    [[1], [1, 1], [1, 2, 1], [1, 3, 3, 1], [1, 4, 6, 4, 1]]
    """
    row = [1]
    while True:
        yield row
        row = below(row)


def odd_marks(number_rows):
    """Yield the string marks(row) for every row of the iterable.

    >>> take(4, odd_marks(pascal_rows()))
    ['*', '**', '* *', '****']
    """
    for row in number_rows:
        yield marks(row)


def row_stream(row, made):
    """Return the stream of the strings of the rows of Pascal's triangle,
    from the given row on. Every row that is made is noted in the list made.

    >>> made = []
    >>> s = row_stream([1], made)
    >>> stream_take(s, 3), made
    (['*', '**', '* *'], [1, 2, 3])
    """
    made.append(len(row))
    return stream(marks(row), lambda: row_stream(below(row), made))


def stream_take(s, n):
    """Return the list of the first n items of the stream s, or of all its
    items if it has fewer than n. This is the take of Week 13.

    >>> stream_take(stream(1, lambda: stream(2, lambda: empty_stream)), 5)
    [1, 2]
    """
    items = []
    while n > 0 and s is not empty_stream:
        items.append(stream_first(s))
        n = n - 1
        if n > 0:
            s = stream_rest(s)
    return items


print("1. The turtle of the lecture")
t = Turtle()
walk(t, [8, 6, 6, 4, 4, 2, 2])
print("    walk(t, [8, 6, 6, 4, 4, 2, 2]), then marked(t.marks):")
show(indented(marked(t.marks)))
print("    The turtle stands on", (t.x, t.y), "and has marked", len(t.marks),
      "squares.")

print()
print("2. What state costs")
first = Turtle()
first.forward(3)
first.turn_right()
first.forward(1)
second = Turtle()
second.turn_right()
second.forward(3)
second.forward(1)
print("    Left:  forward(3), turn_right(), forward(1)")
print("    Right: turn_right(), forward(3), forward(1)")
show(indented(beside(framed(marked(first.marks)), framed(marked(second.marks)))))
print("    Time matters: the order of the commands is part of the program.")
same = first
same.forward(2)
print("    same = first, then same.forward(2). Now first.y is", first.y)
print("    Sharing shows: is same the turtle first?", same is first)

print()
print("3. State inside a function, a value outside")
print("    beside(stairs(3), beside(space, flip(stairs(3)))):")
show(indented(beside(stairs(3), beside(space, flip(stairs(3))))))
print("    stairs(3) == stairs(3):", stairs(3) == stairs(3))

print()
print("4. Rows on demand: a generator")
print("    picture(*take(8, triangle_rows())), and its mirror image:")
rows = picture(*take(8, triangle_rows()))
show(indented(beside(rows, beside(space, flip(rows)))))
g = triangle_rows()
print("    g = triangle_rows()")
print("    take(3, g):", take(3, g))
print("    take(3, g):", take(3, g))
print("    The second call got the next three rows. A generator does not")
print("    begin again.")

print()
print("5. A pipeline of two generators")
print("    take(5, pascal_rows()):", take(5, pascal_rows()))
print("    take(5, odd_marks(pascal_rows())):", take(5, odd_marks(pascal_rows())))
same_rows = take(64, odd_marks(pascal_rows())) == take(64, triangle_rows())
print("    The first 64 rows are those of triangle_rows():", same_rows)

print()
print("6. The same rows as a stream")
made = []
s = row_stream([1], made)
print("    s = row_stream([1], made)")
print("    stream_take(s, 4):", stream_take(s, 4), " rows made so far:", len(made))
print("    stream_take(s, 4):", stream_take(s, 4), " rows made so far:", len(made))
print("    stream_take(s, 6)[4:]:", stream_take(s, 6)[4:],
      " rows made so far:", len(made))
print("    A stream can be read again, and it computes every row once.")

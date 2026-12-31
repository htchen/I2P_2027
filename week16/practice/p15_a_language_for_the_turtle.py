# Week 16 Practice - Problem 15 - Challenging (about 35 minutes)
# Check the examples:  python3 -m doctest p15_a_language_for_the_turtle.py

"""
# A Language for the Turtle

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

## Restrictions

- Do not import anything.
"""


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

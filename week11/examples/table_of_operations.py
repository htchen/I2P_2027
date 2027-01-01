"""Week 11 example: a table of operations.

A function with a case analysis knows every kind of data. An object that
dispatches knows every operation. This file keeps the functions in a table
instead: a dictionary whose keys are pairs of an operation and a kind of
data. Every value carries a tag, and apply_generic finds the function that
belongs to the tag.

Each kind of shape is entered by a function of its own, a package, and so
is the operation "scaled". When a package is added, nothing that is there
has to change.

Run this file:    python3 table_of_operations.py

Before you run it: the file enters circles, rectangles, and triangles, and
then the operation "scaled" for circles and rectangles only. Which calls
work for a triangle, and which stop? The function holes answers without
running into the hole.
"""
from math import pi, sqrt


OPERATIONS = {}


def put(operation, tag, function):
    """Enter the function for an operation and a kind of data into the table."""
    OPERATIONS[(operation, tag)] = function


def get(operation, tag):
    """Return the function for an operation and a kind of data."""
    return OPERATIONS[(operation, tag)]


def attach_tag(tag, contents):
    """Return a tagged value: the tag, and the contents behind it.

    >>> attach_tag("circle", 2)
    ('circle', 2)
    """
    return (tag, contents)


def type_tag(datum):
    """Return the tag of a tagged value.

    >>> type_tag(attach_tag("circle", 2))
    'circle'
    """
    return datum[0]


def contents(datum):
    """Return the contents of a tagged value.

    >>> contents(attach_tag("rectangle", (3, 4)))
    (3, 4)
    """
    return datum[1]


def apply_generic(operation, datum, *args):
    """Apply an operation to a tagged value: find the function for its kind
    in the table, and call it with the contents and the other arguments.

    >>> apply_generic("area", attach_tag("rectangle", (3, 4)))
    12
    >>> apply_generic("scaled", attach_tag("rectangle", (3, 4)), 2)
    ('rectangle', (6, 8))
    """
    function = get(operation, type_tag(datum))
    return function(contents(datum), *args)


# Three packages. Each one enters the functions for one kind of shape. The
# names area and perimeter are used three times. They do not get in each
# other's way, because each is local to the function that defines it.

def install_circles():
    """Enter the operations on circles. The contents of a circle is its radius."""
    def area(radius):
        return pi * radius * radius
    def perimeter(radius):
        return 2 * pi * radius
    put("area", "circle", area)
    put("perimeter", "circle", perimeter)


def install_rectangles():
    """Enter the operations on rectangles. The contents of a rectangle is the
    pair of its width and its height."""
    def area(sides):
        return sides[0] * sides[1]
    def perimeter(sides):
        return 2 * (sides[0] + sides[1])
    put("area", "rectangle", area)
    put("perimeter", "rectangle", perimeter)


def install_triangles():
    """Enter the operations on triangles. The contents of a triangle is the
    tuple of its three sides."""
    def perimeter(sides):
        return sum(sides)
    def area(sides):
        half = perimeter(sides) / 2
        product = half
        for side in sides:
            product = product * (half - side)
        return sqrt(product)
    put("area", "triangle", area)
    put("perimeter", "triangle", perimeter)


def make_circle(radius):
    """Return a circle with the given radius."""
    return attach_tag("circle", radius)


def make_rectangle(width, height):
    """Return a rectangle with the given width and height."""
    return attach_tag("rectangle", (width, height))


def make_triangle(a, b, c):
    """Return a triangle with the sides a, b, and c."""
    return attach_tag("triangle", (a, b, c))


# The operations that the rest of a program uses. They have no cases, and
# they do not change when a kind of shape is added.

def area(shape):
    """Return the area of a shape of any kind.

    >>> area(make_rectangle(3, 4))
    12
    >>> area(make_triangle(3, 4, 5))
    6.0
    """
    return apply_generic("area", shape)


def perimeter(shape):
    """Return the perimeter of a shape of any kind.

    >>> perimeter(make_rectangle(3, 4))
    14
    >>> perimeter(make_triangle(3, 4, 5))
    12
    """
    return apply_generic("perimeter", shape)


def total_area(shapes):
    """Return the sum of the areas of the shapes.

    >>> total_area([make_rectangle(2, 3), make_triangle(3, 4, 5)])
    12.0
    """
    return sum([area(shape) for shape in shapes])


# A new operation is a package as well. This one has entries for two of the
# three kinds of shape.

def install_scaling():
    """Enter the operation "scaled" for circles and for rectangles."""
    put("scaled", "circle", lambda radius, k: make_circle(radius * k))
    put("scaled", "rectangle",
        lambda sides, k: make_rectangle(sides[0] * k, sides[1] * k))


def scaled(shape, k):
    """Return a shape of the same kind, k times as large in every direction.

    >>> scaled(make_rectangle(3, 4), 2)
    ('rectangle', (6, 8))
    >>> area(scaled(make_rectangle(3, 4), 2))
    48
    """
    return apply_generic("scaled", shape, k)


def operations_of(table):
    """Return the operations that have an entry in the table, in order.

    >>> operations_of({("size", "word"): len, ("double", "word"): abs})
    ['double', 'size']
    """
    names = []
    for operation, tag in table:
        if operation not in names:
            names.append(operation)
    return sorted(names)


def kinds_of(table):
    """Return the kinds of data that have an entry in the table, in order.

    >>> kinds_of({("size", "word"): len, ("size", "pair"): len})
    ['pair', 'word']
    """
    names = []
    for operation, tag in table:
        if tag not in names:
            names.append(tag)
    return sorted(names)


def holes(table):
    """Return the pairs of an operation and a kind of data for which the
    table has no entry, although it knows the operation and the kind.

    >>> holes({("size", "word"): len, ("size", "pair"): len, ("double", "word"): abs})
    [('double', 'pair')]
    >>> holes({("size", "word"): len})
    []
    """
    return [(operation, tag)
            for operation in operations_of(table) for tag in kinds_of(table)
            if (operation, tag) not in table]


def print_table(table):
    """Print the table: a row for every kind of data, a column for every
    operation, and a dot where an entry is missing."""
    names = operations_of(table)
    print("  " + " " * 10 + "".join([f"{name:>11s}" for name in names]))
    for tag in kinds_of(table):
        marks = ["yes" if (name, tag) in table else "." for name in names]
        print(f"  {tag:10s}" + "".join([f"{mark:>11s}" for mark in marks]))


install_circles()
install_rectangles()
install_triangles()
install_scaling()

print("Three kinds of shape, and no case analysis")
shapes = [make_circle(1), make_rectangle(3, 4), make_triangle(3, 4, 5)]
for shape in shapes:
    print(f"  {type_tag(shape):10s} area {area(shape):7.3f}"
          f"   perimeter {perimeter(shape):7.3f}")
print("  total_area:", round(total_area(shapes), 3))

print()
print("An operation that was added later")
box = make_rectangle(3, 4)
print("  a rectangle, and the rectangle twice as large:", box, scaled(box, 2))
print("  their areas:", area(box), area(scaled(box, 2)))

print()
print("The table: a row is a kind of data, a column is an operation")
print_table(OPERATIONS)
print("  entries:", len(OPERATIONS), "  holes:", holes(OPERATIONS))
print("  A function with a case analysis would be one column of this table,")
print("  and an object that dispatches would be one row.")

print()
print("A hole is closed by one more entry, and nothing else changes")
put("scaled", "triangle",
    lambda sides, k: make_triangle(sides[0] * k, sides[1] * k, sides[2] * k))
print("  the triangle three times as large:", scaled(make_triangle(3, 4, 5), 3))
print("  holes:", holes(OPERATIONS))

"""Week 11 example: objects made of functions.

An object can be a function that takes a message and answers it. The
function is defined inside another function, and the frame of that call
holds the state of the object. Objects of different kinds can answer the
same messages, each in its own way.

Run this file:    python3 message_passing.py

Before you run it: total_area sends the message "area" to every shape of
a list. The list below holds a circle, a rectangle, and that rectangle
made twice as large. If triangles were added to the program, which of the
functions make_circle, make_rectangle, make_scaled, and total_area would
have to change?
"""
from math import pi


def error(message):
    """Stop the program with the given message."""
    assert False, message


def make_account(balance):
    """Return an account: a function that takes a message and returns what
    answers it.

    >>> acc = make_account(100)
    >>> acc("withdraw")(30)
    70
    >>> acc("deposit")(50)
    120
    >>> acc("balance")
    120
    """
    def deposit(amount):
        nonlocal balance
        balance = balance + amount
        return balance
    def withdraw(amount):
        nonlocal balance
        if amount > balance:
            return "Insufficient funds"
        balance = balance - amount
        return balance
    def dispatch(message):
        if message == "deposit":
            return deposit
        if message == "withdraw":
            return withdraw
        if message == "balance":
            return balance
        return error("Unknown request: " + message)
    return dispatch


def make_light():
    """Return a traffic light: a function that answers "colour" and "next".
    The light is red at first. "next" moves it on and returns the new colour.

    A variation: the state is a place in a fixed cycle.

    >>> light = make_light()
    >>> light("colour")
    'red'
    >>> light("next"), light("next"), light("next")
    ('green', 'yellow', 'red')
    """
    colours = ("red", "green", "yellow")
    place = 0
    def dispatch(message):
        nonlocal place
        if message == "colour":
            return colours[place]
        if message == "next":
            place = (place + 1) % len(colours)
            return colours[place]
        return error("Unknown request: " + message)
    return dispatch


def make_circle(radius):
    """Return a circle: a function that answers "name", "area", and
    "perimeter".

    >>> circle = make_circle(1)
    >>> circle("name"), round(circle("area"), 4), round(circle("perimeter"), 4)
    ('circle', 3.1416, 6.2832)
    """
    def dispatch(message):
        if message == "name":
            return "circle"
        if message == "area":
            return pi * radius * radius
        if message == "perimeter":
            return 2 * pi * radius
        return error("Unknown request: " + message)
    return dispatch


def make_rectangle(width, height):
    """Return a rectangle: a function that answers the messages of a circle.

    >>> box = make_rectangle(2, 3)
    >>> box("name"), box("area"), box("perimeter")
    ('rectangle', 6, 10)
    """
    def dispatch(message):
        if message == "name":
            return "rectangle"
        if message == "area":
            return width * height
        if message == "perimeter":
            return 2 * (width + height)
        return error("Unknown request: " + message)
    return dispatch


def make_scaled(shape, factor):
    """Return the shape made factor times as large in every direction.

    A variation: an object that holds another object. It answers two of
    the messages with the help of that object and passes the others on.

    >>> big = make_scaled(make_rectangle(2, 3), 2)
    >>> big("name"), big("area"), big("perimeter")
    ('rectangle', 24, 20)
    """
    def dispatch(message):
        if message == "area":
            return shape("area") * factor * factor
        if message == "perimeter":
            return shape("perimeter") * factor
        return shape(message)
    return dispatch


def total_area(shapes):
    """Return the sum of the areas of the shapes.

    >>> total_area([make_rectangle(2, 3), make_rectangle(1, 1)])
    7
    """
    total = 0
    for shape in shapes:
        total = total + shape("area")
    return total


print("An account that takes messages")
acc = make_account(100)
print("  withdraw 30, deposit 50, balance:",
      acc("withdraw")(30), acc("deposit")(50), acc("balance"))
print("  withdraw 500:", acc("withdraw")(500))

print()
print("Every object has a state of its own")
a = make_account(100)
b = make_account(100)
c = a
a("withdraw")(30)
print("  a, b, c after a withdrawal of 30 from a:",
      a("balance"), b("balance"), c("balance"))
print("  a is c:", a is c, "  a is b:", a is b)

print()
print("A traffic light")
light = make_light()
colours = [light("colour")] + [light("next") for _ in range(6)]
print("  seven colours in a row:", colours)

print()
print("Different objects, the same messages")
box = make_rectangle(2, 3)
shapes = [make_circle(1), box, make_scaled(box, 2)]
for shape in shapes:
    name, area, perimeter = shape("name"), shape("area"), shape("perimeter")
    print(f"  {name:10s} area {area:7.3f}   perimeter {perimeter:7.3f}")
print("  total_area:", round(total_area(shapes), 3))
print("  total_area sends a message and does not ask what kind of shape it has.")

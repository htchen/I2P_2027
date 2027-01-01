# Week 11 Practice - Problem 11 - Standard (about 15 minutes)
# Check the examples:  python3 -m doctest p11_two_clocks_one_table.py

"""
# Two Clocks, One Table

A program keeps times of day. Its functions are in a table of operations,
as in the lecture: `put` enters the function for an operation and a kind
of data, and `apply_generic` finds the function that belongs to the tag of
a value and calls it with the contents of the value.

One kind of time is there already. A time of the kind `"clock"` is a pair
of hours and minutes, and `make_clock(7, 30)` is half past seven. The
table has the operations `"hours"` and `"minutes"` for this kind. The
functions `hours(time)`, `minutes(time)`, and `show(time)` work for every
kind of time that has these two entries.

Add a second kind of time and a new operation. Change nothing that is
given.

- A time of the kind `"count"` is one number, the minutes since midnight.
  `make_count(450)` returns half past seven as a time of this kind.
  `install_count()` enters the operations `"hours"` and `"minutes"` for
  this kind.
- The operation `"later"` takes a time and a number of minutes `k`, and
  returns the time `k` minutes later, as a time of the same kind. A day
  has 1440 minutes: after 23:59 comes 00:00. `k` may be negative, and it
  may be longer than a day. `install_later()` enters this operation for
  both kinds, and `later(time, k)` applies it to a time of any kind.

A function in the table takes the contents of a time, without the tag, and
then the other arguments of the operation.

Each hidden test empties the table, calls `install_clock()`,
`install_count()`, and `install_later()`, and then uses the table. Some
tests also enter a third kind of time, which you have not seen, and your
`later` must work for it. So `later` may not ask of which kind a time is.
It leaves that to the table.
"""


OPERATIONS = {}


def put(operation, tag, function):
    """Enter the function for an operation and a kind of data into the table."""
    OPERATIONS[(operation, tag)] = function


def get(operation, tag):
    """Return the function for an operation and a kind of data."""
    return OPERATIONS[(operation, tag)]


def attach_tag(tag, contents):
    """Return a tagged value: the tag, and the contents behind it."""
    return (tag, contents)


def type_tag(datum):
    """Return the tag of a tagged value."""
    return datum[0]


def contents(datum):
    """Return the contents of a tagged value."""
    return datum[1]


def apply_generic(operation, datum, *args):
    """Apply an operation to a tagged value: find the function for its kind
    in the table, and call it with the contents and the other arguments."""
    function = get(operation, type_tag(datum))
    return function(contents(datum), *args)


def make_clock(hours, minutes):
    """Return a time of the kind "clock": a pair of hours and minutes."""
    return attach_tag("clock", (hours, minutes))


def install_clock():
    """Enter the operations "hours" and "minutes" for the kind "clock"."""
    put("hours", "clock", lambda pair: pair[0])
    put("minutes", "clock", lambda pair: pair[1])


def hours(time):
    """Return the hours of a time of any kind, from 0 to 23."""
    return apply_generic("hours", time)


def minutes(time):
    """Return the minutes of a time of any kind, from 0 to 59."""
    return apply_generic("minutes", time)


def show(time):
    """Return a time of any kind as a text such as '07:30'."""
    return f"{hours(time):02d}:{minutes(time):02d}"


install_clock()


def make_count(total):
    """Return a time of the kind "count": the minutes since midnight.

    >>> make_count(450)
    ('count', 450)
    """
    "*** YOUR CODE HERE ***"


def install_count():
    """Enter the operations "hours" and "minutes" for the kind "count".

    >>> install_count()
    >>> hours(make_count(450)), minutes(make_count(450))
    (7, 30)
    >>> show(make_count(65)), show(make_clock(1, 5))
    ('01:05', '01:05')
    """
    "*** YOUR CODE HERE ***"


def install_later():
    """Enter the operation "later" for the kinds "clock" and "count".

    >>> install_count()
    >>> install_later()
    >>> get("later", "clock")((7, 30), 45)
    ('clock', (8, 15))
    >>> get("later", "count")(450, 45)
    ('count', 495)
    """
    "*** YOUR CODE HERE ***"


def later(time, k):
    """Return the time k minutes after a time of any kind, as a time of the
    same kind.

    >>> install_count()
    >>> install_later()
    >>> later(make_clock(7, 30), 45)
    ('clock', (8, 15))
    >>> later(make_count(450), 45)
    ('count', 495)
    >>> show(later(make_clock(23, 50), 20)), show(later(make_count(10), -20))
    ('00:10', '23:50')
    """
    "*** YOUR CODE HERE ***"

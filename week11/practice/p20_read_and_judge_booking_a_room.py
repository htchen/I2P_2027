# Week 11 Practice - Problem 20 - Standard (about 15 minutes)
# Check the examples:  python3 -m doctest p20_read_and_judge_booking_a_room.py

"""
# Read and Judge: Booking a Room

A room is booked by the hour. A booking goes from the hour `start` to the
hour `end`. Both are integers, and `0 <= start < end <= 24`. Two bookings
*overlap* if some time belongs to both of them. Bookings that only touch
do not overlap: a booking from 9 to 11 and a booking from 11 to 13 can
stand side by side, because the first ends when the second begins.

The file below defines six classes, `RoomA` to `RoomF`. Each of them is
supposed to be a room that works as follows.

- A new room has no bookings.
- `room.book(start, end)` records the booking and returns `True`, if it
  overlaps no booking that this room has recorded. Otherwise it returns
  `False` and records nothing.
- Every room has bookings of its own.

Each class passes the examples in its docstring. But only some of the
classes are right.

Read the six classes and judge them. Below the classes, replace each
`"?"`:

- by `None`, if the class is right;
- by a script for which the class returns a wrong result, if it is not.

A *script* is a list of calls, and it is played on two new rooms of the
class, room 1 and room 2. A call is a tuple `(room, start, end)`: the call
`(2, 13, 15)` stands for `book(13, 15)` on room 2. For the script
`[(1, 9, 11), (2, 13, 15), (1, 10, 12)]` the right results are `True`,
`True`, and `False`. A script has at most 3 calls.

`script_a` belongs to `RoomA`, `script_b` to `RoomB`, and so on. Do not
change the classes.

Decide by reading first. Ask what each class does with two bookings that
touch, with a booking that lies inside another one or around it, after a
booking that it has refused, and with two rooms. Then you may try the
classes at the prompt, to test what you think.

A script that shows a class to be wrong, but has more calls than it needs,
earns a part of the points.
"""


class RoomA:
    """A room that is booked by the hour.

    >>> room = RoomA()
    >>> room.book(9, 11), room.book(10, 12), room.book(13, 15)
    (True, False, True)
    """

    def __init__(self):
        self.bookings = []

    def book(self, start, end):
        """Record the booking and return True, or return False and record nothing."""
        for first, last in self.bookings:
            if not (end <= first or last <= start):
                return False
        self.bookings.append((start, end))
        return True


class RoomB:
    """A room that is booked by the hour.

    >>> room = RoomB()
    >>> room.book(9, 11), room.book(10, 12), room.book(13, 15)
    (True, False, True)
    """

    def __init__(self):
        self.bookings = []

    def book(self, start, end):
        """Record the booking and return True, or return False and record nothing."""
        for first, last in self.bookings:
            if start <= last and first < end:
                return False
        self.bookings.append((start, end))
        return True


class RoomC:
    """A room that is booked by the hour.

    >>> room = RoomC()
    >>> room.book(9, 11), room.book(10, 12), room.book(13, 15)
    (True, False, True)
    """
    bookings = []

    def book(self, start, end):
        """Record the booking and return True, or return False and record nothing."""
        for first, last in self.bookings:
            if start < last and first < end:
                return False
        self.bookings.append((start, end))
        return True


class RoomD:
    """A room that is booked by the hour.

    >>> room = RoomD()
    >>> room.book(9, 11), room.book(10, 12), room.book(13, 15)
    (True, False, True)
    """

    def __init__(self):
        self.hours = []

    def book(self, start, end):
        """Record the booking and return True, or return False and record nothing."""
        wanted = list(range(start, end))
        if [hour for hour in wanted if hour in self.hours]:
            return False
        self.hours.extend(wanted)
        return True


class RoomE:
    """A room that is booked by the hour.

    >>> room = RoomE()
    >>> room.book(9, 11), room.book(10, 12), room.book(13, 15)
    (True, False, True)
    """

    def __init__(self):
        self.hours = []

    def book(self, start, end):
        """Record the booking and return True, or return False and record nothing."""
        for hour in range(start, end):
            if hour in self.hours:
                return False
            self.hours.append(hour)
        return True


class RoomF:
    """A room that is booked by the hour.

    >>> room = RoomF()
    >>> room.book(9, 11), room.book(10, 12), room.book(13, 15)
    (True, False, True)
    """

    def __init__(self):
        self.bookings = []

    def book(self, start, end):
        """Record the booking and return True, or return False and record nothing."""
        for first, last in self.bookings:
            if start <= first < end or start < last <= end:
                return False
        self.bookings.append((start, end))
        return True


script_a = "?"
script_b = "?"
script_c = "?"
script_d = "?"
script_e = "?"
script_f = "?"

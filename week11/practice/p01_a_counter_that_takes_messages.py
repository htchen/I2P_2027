# Week 11 Practice - Problem 1 - Fundamental (about 8 minutes)
# Check the examples:  python3 -m doctest p01_a_counter_that_takes_messages.py

"""
# A Counter That Takes Messages

A machine at the door of an office hands out numbered tickets. Write
`make_tickets(start)`. It returns the counter of such a machine: a
function that takes one message, a string, and answers it.

- `"next"`: the counter returns its number and then moves on to the next
  one. The first answer is `start`, the second is `start + 1`, and so on.
- `"peek"`: the counter returns the number that the message `"next"` would
  get now, and stays where it is.
- `"reset"`: the counter goes back to `start` and returns the number of
  times that `"next"` was answered since the counter was made or last
  reset.
- Any other message is answered with the string `"Unknown request"`, and
  nothing changes.

Every counter has a state of its own.
"""


def make_tickets(start):
    """Return a counter that begins at start: a function that answers the
    messages "next", "peek", and "reset".

    >>> counter = make_tickets(7)
    >>> counter("next")
    7
    >>> counter("next")
    8
    >>> counter("peek")
    9
    >>> counter("peek")
    9
    >>> counter("reset")
    2
    >>> counter("next")
    7
    >>> counter("jump")
    'Unknown request'
    """
    "*** YOUR CODE HERE ***"

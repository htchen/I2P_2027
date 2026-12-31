# Week 15 Practice - Problem 1 - Fundamental (about 5 minutes)
# Check the examples:  python3 -m doctest p01_the_value_of_a_name.py

"""
# The Value of a Name

The lecture links every frame to its parent. SICP writes an environment
down in another way: as a list of its frames, the frame of the current
call first and the global frame last. Each frame is a dictionary that
binds names to values.

Write `value_of(name, frames)`, which returns the value of the string
`name` in the environment `frames`. The frames are asked in their order,
and the first one that binds the name gives the value: a binding in an
earlier frame hides a binding of the same name in a later one.

If no frame binds the name, the function raises a `NameError` whose
message is `unknown name: ` followed by the name.

The function changes neither the list nor a dictionary in it. A name may
be bound to any value, also to `None`, `0`, or `False`.
"""


def value_of(name, frames):
    """Return the value of name in the list of frames, the nearest frame first.

    >>> frames = [{"x": 4}, {"x": 3, "y": 2}, {"z": 0}]
    >>> value_of("x", frames)
    4
    >>> value_of("y", frames)
    2
    >>> value_of("z", frames)
    0
    >>> value_of("w", frames)
    Traceback (most recent call last):
        ...
    NameError: unknown name: w
    """
    "*** YOUR CODE HERE ***"

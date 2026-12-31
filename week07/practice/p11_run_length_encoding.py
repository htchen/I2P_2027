# Week 7 Practice - Problem 11 - Intermediate (about 20 minutes)
# Check the examples:  python3 -m doctest p11_run_length_encoding.py

"""
# Run-Length Encoding

A sequence with long runs of equal items can be written in less space:
write each run once, together with its length. This is called run-length
encoding.

- `encode(s)` takes a list or a string and returns a list of tuples
  `(item, count)`, one for each run of equal neighbours, in the order of the
  runs.
- `decode(runs)` takes such a list of tuples and returns the list of the
  items that it stands for. Every count is 1 or more.
- `compact(text)` returns the string `text` with each run of a character
  written as the character and the length of the run. The length is left out
  if it is 1. `text` contains no digits.

The sequences of the hidden tests have at most 3000 items.
"""


# Define your helper functions here.


def encode(s):
    """Return the list of the tuples (item, count) for the runs of the sequence s.

    >>> encode([1, 1, 1, 2, 3, 3])
    [(1, 3), (2, 1), (3, 2)]
    >>> encode("aabccaaa")
    [('a', 2), ('b', 1), ('c', 2), ('a', 3)]
    >>> encode([])
    []
    """
    "*** YOUR CODE HERE ***"


def decode(runs):
    """Return the list of the items that the list of tuples (item, count) stands for.

    >>> decode([(1, 3), (2, 1), (3, 2)])
    [1, 1, 1, 2, 3, 3]
    >>> decode([("a", 2), ("b", 1)])
    ['a', 'a', 'b']
    >>> decode([])
    []
    """
    "*** YOUR CODE HERE ***"


def compact(text):
    """Return text with each run of a character as the character and its length.

    >>> compact("aaabccdddd")
    'a3bc2d4'
    >>> compact("abc")
    'abc'
    >>> compact("")
    ''
    """
    "*** YOUR CODE HERE ***"

# Week 14 Practice - Problem 8 - Standard (about 15 minutes)
# Check the examples:  python3 -m doctest p08_two_kinds_of_brackets.py

"""
# Two Kinds of Brackets

A notation for nested data has two kinds of brackets: the parentheses
`( ... )` show a tuple, and the square brackets `[ ... ]` show a list.
Between a pair of brackets stand its parts, any number of them: atoms and
bracketed expressions. An atom is a token that is no bracket. It stands
for the integer `int(token)` if `int` accepts the token, and for the
token itself, a string, if not.

    (a [1 2] (b))    shows    ('a', [1, 2], ('b',))

Write `read_nested(text)`, which returns the value that the string `text`
shows. The file gives you `tokenize`, which cuts a text into its tokens.

The function raises a `ValueError` for a text that does not show exactly
one expression. The text is read from the left, and the first mistake
decides the message.

- The message is `"unexpected end of input"` if the text ends before the
  expression does. The text without tokens is such a text.
- The message is `"unexpected "` and a token after it, as in
  `"unexpected ]"`, for a token that cannot stand at its place. That is a
  closing bracket at a place where the expression or a part of it must
  begin, and so also a closing bracket of the wrong kind, as the `)` in
  `(a [1 2)`. And it is the first token that comes after the end of the
  expression, as the `b` in `(a) b`.
"""


def tokenize(text):
    """Return the list of the tokens of the string text: the four brackets, and
    the words between them. (Given.)

    >>> tokenize("(a [1 2](b))")
    ['(', 'a', '[', '1', '2', ']', '(', 'b', ')', ')']
    """
    for bracket in "()[]":
        text = text.replace(bracket, " " + bracket + " ")
    return text.split()


# Define your helper functions here.


def read_nested(text):
    """Return the value that the string text shows.

    >>> read_nested("(a [1 2] (b))")
    ('a', [1, 2], ('b',))
    >>> read_nested("[(1 2) [] ()]")
    [(1, 2), [], ()]
    >>> read_nested("42")
    42
    >>> read_nested("(a [1 2)")
    Traceback (most recent call last):
        ...
    ValueError: unexpected )
    >>> read_nested("[1 2")
    Traceback (most recent call last):
        ...
    ValueError: unexpected end of input
    """
    "*** YOUR CODE HERE ***"

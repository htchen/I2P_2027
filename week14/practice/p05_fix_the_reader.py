# Week 14 Practice - Problem 5 - Fundamental (about 10 minutes)
# Check the examples:  python3 -m doctest p05_fix_the_reader.py

"""
# Fix the Reader

`read_tokens(tokens)` is meant to work as the reader of the lecture does.
Its argument is a list of tokens, which are strings. The function takes
the tokens of one expression from the front of the list and returns the
expression: a token that is no parenthesis stands for itself, a string,
and the tokens from a `"("` to the `")"` that closes it give a tuple of
expressions. The tokens of the expression are removed from the list. The
tokens that come after the expression stay in it.

If the list does not begin with a whole expression, the function is meant
to raise a `ValueError`: with the message `"unexpected )"` if the
expression would have to begin with a `")"`, and with the message
`"unexpected end of input"` if the tokens end before the expression does.

The function below has two mistakes. The first shows in the tokens that
the function leaves in the list, and through them in the value of every
combination that has a combination among its parts. The second shows when
the tokens end too early. Try the function, find the two mistakes, and
correct them. Change as little as you can.
"""


def read_tokens(tokens):
    """Take the tokens of one expression from the front of the list tokens, and
    return the expression.

    >>> tokens = ["(", "+", "1", "2", ")", "x"]
    >>> read_tokens(tokens)
    ('+', '1', '2')
    >>> tokens
    ['x']
    >>> read_tokens(["(", "a", "(", "b", "c", ")", "d", ")"])
    ('a', ('b', 'c'), 'd')
    >>> read_tokens(["(", "a", "b"])
    Traceback (most recent call last):
        ...
    ValueError: unexpected end of input
    """
    if len(tokens) == 0:
        raise ValueError("unexpected end of input")
    token = tokens.pop(0)
    if token == ")":
        raise ValueError("unexpected )")
    if token != "(":
        return token
    parts = []
    while tokens[0] != ")":
        parts.append(read_tokens(tokens))
    return tuple(parts)

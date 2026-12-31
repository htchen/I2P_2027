"""Week 14 example: one tree, three notations.

A notation is a way to write a tree down. Here are three for one tree:

    the notation of Lisp      (+ 1 (* 2 3))
    Polish notation           + 1 * 2 3
    call expressions          add(1, mul(2, 3))

Polish notation needs no parentheses, because every operator has exactly
two operands. This file reads it with a recursive function, as the
calculator reads the notation of Lisp. The trees are the nested tuples of
the lecture every time, so one evaluator serves every notation: to change
how a language looks, change its reader and nothing else.

Run this file:    python3 notations.py

Before you run it: which tree does the Polish text  - * 2 3 + 4 5  show,
and what is its value?
"""

from operator import add, sub, mul, truediv

OPERATIONS = {"+": add, "-": sub, "*": mul, "/": truediv}
NAMES = {"+": "add", "-": "sub", "*": "mul", "/": "truediv"}


def polish_from(tokens):
    """Take the tokens of one expression in Polish notation from the front of the
    list, and return the expression.

    >>> tokens = "* 2 3 7".split()
    >>> polish_from(tokens)
    ('*', 2, 3)
    >>> tokens
    ['7']
    """
    if len(tokens) == 0:
        raise ValueError("unexpected end of input")
    token = tokens.pop(0)
    if token in OPERATIONS:
        left = polish_from(tokens)
        right = polish_from(tokens)
        return (token, left, right)
    try:
        return int(token)
    except ValueError:
        return float(token)


def read_polish(text):
    """Return the expression that the string text shows in Polish notation.

    The tokens are separated by spaces. A token is one of the operators
    + - * / or a number; anything else is a ValueError.

    >>> read_polish("+ 1 * 2 3")
    ('+', 1, ('*', 2, 3))
    >>> read_polish("* + 1 2 3")
    ('*', ('+', 1, 2), 3)
    >>> read_polish("- -5 2.5")
    ('-', -5, 2.5)
    >>> read_polish("+ 1")
    Traceback (most recent call last):
        ...
    ValueError: unexpected end of input
    """
    tokens = text.split()
    expression = polish_from(tokens)
    if len(tokens) > 0:
        raise ValueError("unexpected " + tokens[0])
    return expression


def to_polish(e):
    """Return the expression e as a string in Polish notation.

    >>> to_polish(("+", 1, ("*", 2, 3)))
    '+ 1 * 2 3'
    """
    if isinstance(e, tuple):
        return " ".join([e[0]] + [to_polish(part) for part in e[1:]])
    return str(e)


def to_lisp(e):
    """Return the expression e as a string in the notation of Lisp.

    >>> to_lisp(("+", 1, ("*", 2, 3)))
    '(+ 1 (* 2 3))'
    """
    if isinstance(e, tuple):
        return "(" + " ".join([to_lisp(part) for part in e]) + ")"
    return str(e)


def to_calls(e):
    """Return the expression e as a call expression of Python, a string.

    >>> to_calls(("+", 1, ("*", 2, 3)))
    'add(1, mul(2, 3))'
    """
    if isinstance(e, tuple):
        return NAMES[e[0]] + "(" + ", ".join([to_calls(part) for part in e[1:]]) + ")"
    return str(e)


def value(e):
    """Return the value of the expression e, whose operators have two operands.

    >>> value(("+", 1, ("*", 2, 3)))
    7
    >>> value(read_polish("/ 9 - 5 3"))
    4.5
    """
    if isinstance(e, tuple):
        return OPERATIONS[e[0]](value(e[1]), value(e[2]))
    return e


def reason(text):
    """Return the message with which read_polish refuses the text, or None.

    >>> reason("+ 1 2 3")
    'unexpected 3'
    >>> print(reason("+ 1 2"))
    None
    """
    try:
        read_polish(text)
    except ValueError as e:
        return str(e)
    return None


print("One tree, three notations, one value")
for text in ["+ 1 * 2 3", "* + 1 2 3", "- * 2 3 + 4 5", "/ 9 - 5 3", "- - 8 3 2",
             "- 8 - 3 2"]:
    tree = read_polish(text)
    print(f"  Polish: {text}")
    print(f"      as data:  {tree}")
    print(f"      Lisp:     {to_lisp(tree)}")
    print(f"      Python:   {to_calls(tree)}")
    print(f"      value:    {value(tree)}")

print()
print("Writing and reading undo each other")
tree = ("*", ("-", 7, 2), ("+", 1, ("/", 6, 4)))
print("  the tree:", tree)
print("  written: ", to_polish(tree))
print("  read again, the same tree:", read_polish(to_polish(tree)) == tree)

print()
print("Texts that are no expression in Polish notation")
for text in ["+ 1", "+ 1 2 3", "1 + 2", "* 2 x", ""]:
    print(f"  {text!r}: {reason(text)}")

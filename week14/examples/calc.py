"""Week 14 example: the whole calculator in one file, for the keyboard.

Run this file:    python3 calc.py

Type an expression after the prompt and press Enter:

    calc> (+ 1 (* 2 3))
    7

End the session with Ctrl-D (on Windows: Ctrl-Z, then Enter).

This file is a place to start from for a language of your own. Each
decision about the language is made in one place:

    how a program looks (the notation)      tokenize, read_from
    which operators there are               OPERATORS
    the rules of evaluation                 calc_eval
    how the answers look                    rep

Before you change it: what does the calculator answer to (+ 1), to (1 +),
and to (+ 1 (2))? Try them, and find the line of this file that makes
each answer.
"""


class CalcError(Exception):
    """A mistake of the person who uses the calculator."""


def tokenize(text):
    """Return the list of the tokens of the string text."""
    spaced = text.replace("(", " ( ").replace(")", " ) ")
    return spaced.split()


def atom(token):
    """Return the number that token shows, or token itself if it shows none."""
    try:
        return int(token)
    except ValueError:
        try:
            return float(token)
        except ValueError:
            return token


def read_from(tokens):
    """Take the tokens of one expression from the front of the list, and return it."""
    if len(tokens) == 0:
        raise CalcError("unexpected end of input")
    token = tokens.pop(0)
    if token == "(":
        parts = []
        while tokens[:1] != [")"]:
            parts.append(read_from(tokens))
        tokens.pop(0)
        return tuple(parts)
    if token == ")":
        raise CalcError("unexpected )")
    return atom(token)


def read(text):
    """Return the expression that the string text shows.

    >>> read("(+ 1 (* 2 3))")
    ('+', 1, ('*', 2, 3))
    """
    tokens = tokenize(text)
    expression = read_from(tokens)
    if len(tokens) > 0:
        raise CalcError("unexpected " + tokens[0])
    return expression


def to_lisp(e):
    """Return the expression e as a string in the notation of Lisp."""
    if isinstance(e, tuple):
        return "(" + " ".join([to_lisp(part) for part in e]) + ")"
    return str(e)


def product(numbers):
    """Return the product of a list of numbers."""
    result = 1
    for x in numbers:
        result = result * x
    return result


def subtract(numbers):
    """Return the first number minus the others, or the negative of the only one."""
    if len(numbers) == 0:
        raise CalcError("- needs at least one argument")
    if len(numbers) == 1:
        return -numbers[0]
    return numbers[0] - sum(numbers[1:])


def divide(numbers):
    """Return the first number divided by the others, or 1 divided by the only one."""
    if len(numbers) == 0:
        raise CalcError("/ needs at least one argument")
    if len(numbers) == 1:
        return 1 / numbers[0]
    return numbers[0] / product(numbers[1:])


OPERATORS = {"+": sum, "-": subtract, "*": product, "/": divide}


def calc_eval(e):
    """Return the value of the expression e of the calculator.

    >>> calc_eval(read("(* (+ 1 2) (- 10 4) 2)"))
    36
    """
    if isinstance(e, (int, float)):
        return e
    if isinstance(e, str):
        raise CalcError(f"{e} has no value")
    if len(e) == 0:
        raise CalcError("() has no operator")
    arguments = [calc_eval(operand) for operand in e[1:]]
    return calc_apply(e[0], arguments)


def calc_apply(op, args):
    """Apply the operator op to the list of numbers args, and return the result."""
    if not isinstance(op, str) or op not in OPERATORS:
        raise CalcError("unknown operator: " + to_lisp(op))
    return OPERATORS[op](args)


def rep(line):
    """Read the line, evaluate it, and print its value or the error in it.

    >>> rep("(/ (+ 1 2 3) (- 4))")
    -1.5
    >>> rep("(+ 1 (* 2 3")
    Error: unexpected end of input
    """
    try:
        print(calc_eval(read(line)))
    except (CalcError, ZeroDivisionError) as e:
        print("Error:", e)


def calculator():
    """Read lines from the keyboard until the input ends, and answer each."""
    while True:
        try:
            line = input("calc> ")
        except EOFError:
            print()
            print("Goodbye.")
            return
        if len(tokenize(line)) > 0:
            rep(line)


print("A calculator in the notation of Lisp. Try (+ 1 (* 2 3)); Ctrl-D ends it.")
calculator()

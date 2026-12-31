# Week 14 Practice - Problem 14 - Intermediate (about 22 minutes)
# Check the examples:  python3 -m doctest p14_the_last_answer.py

"""
# The Last Answer

Many calculators have a key for the last answer. Give the calculator of
the lecture such a key: the symbol `ans`.

The file gives you the calculator: `read(text)`, `calc_eval(e)`, and the
class `CalcError`. Leave them as they are.

Write `session(lines)`. `lines` is a list of strings: the lines that a
person types, one after the other. The function returns the list of the
answers of the calculator, one string for each line.

- If the line has a value, the answer is `str(value)`.
- If reading or evaluating the line raises a `CalcError` or a
  `ZeroDivisionError` `e`, the answer is `"Error: "` and `str(e)` after
  it.

In a line, the symbol `ans` stands for the value of the last line before
it that had a value. It may stand at every place where a number may
stand, at any depth, and more than once. A line that is answered with an
error changes nothing: `ans` keeps its value. Before the first line with
a value, `ans` is a symbol like every other symbol, and the calculator
says of it what it says of them: `ans has no value`.

`calc_eval` knows nothing about `ans`. So put the number in the place of
the symbol before the expression is evaluated.

Every call of `session` is a session of its own, which begins without a
last answer.
"""


class CalcError(Exception):
    """A mistake of the person who uses the calculator. (Given.)"""


def tokenize(text):
    """Return the list of the tokens of the string text. (Given.)"""
    spaced = text.replace("(", " ( ").replace(")", " ) ")
    return spaced.split()


def atom(token):
    """Return the number that token shows, or token itself if it shows none.
    (Given.)"""
    try:
        return int(token)
    except ValueError:
        try:
            return float(token)
        except ValueError:
            return token


def read_from(tokens):
    """Take the tokens of one expression from the front of the list, and return
    it. (Given.)"""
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
    """Return the expression that the string text shows. (Given.)

    >>> read("(+ 1 (* ans 3))")
    ('+', 1, ('*', 'ans', 3))
    """
    tokens = tokenize(text)
    expression = read_from(tokens)
    if len(tokens) > 0:
        raise CalcError("unexpected " + tokens[0])
    return expression


def product(numbers):
    """Return the product of a list of numbers. (Given.)"""
    result = 1
    for x in numbers:
        result = result * x
    return result


def subtract(numbers):
    """Return the first number minus the others, or the negative of the only
    one. (Given.)"""
    if len(numbers) == 0:
        raise CalcError("- needs at least one argument")
    if len(numbers) == 1:
        return -numbers[0]
    return numbers[0] - sum(numbers[1:])


def divide(numbers):
    """Return the first number divided by the others, or 1 divided by the only
    one. (Given.)"""
    if len(numbers) == 0:
        raise CalcError("/ needs at least one argument")
    if len(numbers) == 1:
        return 1 / numbers[0]
    return numbers[0] / product(numbers[1:])


OPERATORS = {"+": sum, "-": subtract, "*": product, "/": divide}


def calc_eval(e):
    """Return the value of the expression e of the calculator. (Given.)

    >>> calc_eval(("+", 1, ("*", 2, 3)))
    7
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
    """Apply the operator op to the list of numbers args. (Given.)"""
    if not isinstance(op, str) or op not in OPERATORS:
        raise CalcError("unknown operator: " + str(op))
    return OPERATORS[op](args)


# Define your helper functions here.


def session(lines):
    """Return the list of the answers of the calculator to the lines.

    >>> session(["(+ 1 2)", "(* ans ans)", "(- ans 1", "(+ ans 1)"])
    ['3', '9', 'Error: unexpected end of input', '10']
    >>> session(["(+ ans 1)", "5", "(/ ans 0)", "(/ ans 2)", "(* ans 2)"])
    ['Error: ans has no value', '5', 'Error: division by zero', '2.5', '5.0']
    """
    "*** YOUR CODE HERE ***"

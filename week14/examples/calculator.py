"""Week 14 example: the calculator, with its operators in a table.

Three stations: read turns a text into an expression, calc_eval computes
its value, and rep prints the value or the error. calc_eval knows the
kinds of expression, and calc_apply knows the operators. The operators
are the entries of a dictionary, so a new operator is a new entry.

Run this file:    python3 calculator.py

Before you run it: the session at the end of this file gives the
calculator twelve lines. Five of them are answered with an error. Which
five, and which station finds each error: the reader, calc_eval, or
calc_apply?
"""


class CalcError(Exception):
    """A mistake of the person who uses the calculator."""


# ----- The reader ---------------------------------------------------------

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

    >>> read("(* (+ 1 2) (- 10 4) 2)")
    ('*', ('+', 1, 2), ('-', 10, 4), 2)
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


# ----- What the operators do ----------------------------------------------

def product(numbers):
    """Return the product of a list of numbers.

    >>> product([2, 3, 5]), product([])
    (30, 1)
    """
    result = 1
    for x in numbers:
        result = result * x
    return result


def subtract(numbers):
    """Return the first number minus the others, or the negative of the only one.

    >>> subtract([10, 1, 2, 3]), subtract([5])
    (4, -5)
    """
    if len(numbers) == 0:
        raise CalcError("- needs at least one argument")
    if len(numbers) == 1:
        return -numbers[0]
    return numbers[0] - sum(numbers[1:])


def divide(numbers):
    """Return the first number divided by the others, or 1 divided by the only one.

    >>> divide([12, 2, 3]), divide([2])
    (2.0, 0.5)
    """
    if len(numbers) == 0:
        raise CalcError("/ needs at least one argument")
    if len(numbers) == 1:
        return 1 / numbers[0]
    return numbers[0] / product(numbers[1:])


def exactly(count, name, function):
    """Return an operator that takes exactly count arguments.

    The operator gets the list of its arguments, as every entry of the
    table does. It raises a CalcError for a list of another length, and
    otherwise it calls function with the arguments one by one.

    >>> cube = exactly(1, "cube", lambda x: x ** 3)
    >>> cube([4])
    64
    """
    def operator_function(numbers):
        if len(numbers) != count:
            given = len(numbers)
            raise CalcError(f"{name} needs exactly {count} argument(s), not {given}")
        return function(*numbers)
    return operator_function


def at_least_one(name, function):
    """Return an operator that takes one or more arguments, as a list.

    >>> at_least_one("max", max)([3, 7, 5])
    7
    """
    def operator_function(numbers):
        if len(numbers) == 0:
            raise CalcError(f"{name} needs at least one argument")
        return function(numbers)
    return operator_function


def square_root(x):
    """Return the square root of x, which must not be negative."""
    if x < 0:
        raise CalcError(f"sqrt of the negative number {x}")
    return x ** 0.5


OPERATORS = {
    "+": sum,
    "-": subtract,
    "*": product,
    "/": divide,
    "max": at_least_one("max", max),
    "min": at_least_one("min", min),
    "abs": exactly(1, "abs", abs),
    "sqrt": exactly(1, "sqrt", square_root),
    "expt": exactly(2, "expt", lambda base, exponent: base ** exponent),
}


# ----- The evaluator ------------------------------------------------------

def is_number(e):
    """Return True if the expression e is a number."""
    return isinstance(e, (int, float))


def is_symbol(e):
    """Return True if the expression e is a symbol."""
    return isinstance(e, str)


def operator(e):
    """Return the operator of the combination e."""
    return e[0]


def operands(e):
    """Return the tuple of the operands of the combination e."""
    return e[1:]


def calc_eval(e):
    """Return the value of the expression e of the calculator.

    >>> calc_eval(("+", 1, ("*", 2, 3)))
    7
    >>> calc_eval(read("(max (abs (- 7)) (expt 2 3) (sqrt 16))"))
    8
    """
    if is_number(e):
        return e
    if is_symbol(e):
        raise CalcError(f"{e} has no value")
    if len(e) == 0:
        raise CalcError("() has no operator")
    arguments = [calc_eval(operand) for operand in operands(e)]
    return calc_apply(operator(e), arguments)


def calc_apply(op, args):
    """Apply the operator op to the list of numbers args, and return the result.

    >>> calc_apply("-", [10, 1, 2]), calc_apply("expt", [2, 10])
    (7, 1024)
    """
    if not is_symbol(op) or op not in OPERATORS:
        raise CalcError("unknown operator: " + to_lisp(op))
    return OPERATORS[op](args)


# ----- The loop -----------------------------------------------------------

def rep(line):
    """Read the line, evaluate it, and print its value or the error in it.

    >>> rep("(+ 1 (* 2 3))")
    7
    >>> rep("(+ 1 (* 2 3")
    Error: unexpected end of input
    """
    try:
        print(calc_eval(read(line)))
    except (CalcError, ZeroDivisionError) as e:
        print("Error:", e)


def repl(lines):
    """Read, evaluate, and print each of the lines."""
    for line in lines:
        print("calc>", line)
        rep(line)


print("A session with the calculator")
repl([
    "(+ 1 (* 2 3))",
    "(* (+ 1 2) (- 10 4) 2)",
    "(/ 1 0)",
    "(+ 1 (* 2 3",
    "(- 10 1 2 3)",
    "(sqrt (+ (* 3 3) (* 4 4)))",
    "(expt 2 10 3)",
    "(max 3 (abs (- 7)) (min 9 8))",
    "(2 + 3)",
    "(average 1 2 3)",
    "(+)",
    "(expt 2 -1)",
])

print()
print("A new operator is a new entry of the table")
OPERATORS["average"] = at_least_one("average",
                                    lambda numbers: sum(numbers) / len(numbers))
OPERATORS["square"] = exactly(1, "square", lambda x: x * x)
repl(["(average 1 2 3)", "(square (average 4 8))", "(average)"])

print()
print("What an operator cannot do: leave an operand alone")
OPERATORS["if"] = exactly(3, "if", lambda test, yes, no: yes if test != 0 else no)
repl(["(if 1 10 20)", "(if (- 3 3) 10 20)", "(if 0 (/ 1 0) 5)"])
print("The last answer should be 5: calc_eval has evaluated every operand")
print("before the operator was asked. A choice needs a rule in calc_eval.")

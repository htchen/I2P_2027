"""Week 14 example: from a text to an expression, and back.

The reader of the calculator works in two steps. tokenize cuts a text into
tokens, and read_from builds the tree of the expression from the flat
list of tokens. to_lisp goes the other way.

Run this file:    python3 reader.py

Before you run it: the reader is given the seven texts at the end of this
file. Which of them does it accept, and what does it say about the
others?
"""


class CalcError(Exception):
    """A mistake of the person who uses the calculator."""


def tokenize(text):
    """Return the list of the tokens of the string text.

    >>> tokenize("(+ 1 (* 2 3))")
    ['(', '+', '1', '(', '*', '2', '3', ')', ')']
    >>> tokenize("  7   ")
    ['7']
    """
    spaced = text.replace("(", " ( ").replace(")", " ) ")
    return spaced.split()


def atom(token):
    """Return the number that the string token shows, or token itself if it shows none.

    >>> atom("42"), atom("-3.5"), atom("abc"), atom("+")
    (42, -3.5, 'abc', '+')
    """
    try:
        return int(token)
    except ValueError:
        try:
            return float(token)
        except ValueError:
            return token


def read_from(tokens):
    """Take the tokens of one expression from the front of the list, and return it.

    >>> tokens = tokenize("(- 8 2) x")
    >>> read_from(tokens)
    ('-', 8, 2)
    >>> tokens
    ['x']
    """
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
    >>> read("-4.5")
    -4.5
    """
    tokens = tokenize(text)
    expression = read_from(tokens)
    if len(tokens) > 0:
        raise CalcError("unexpected " + tokens[0])
    return expression


def read_all(text):
    """Return the list of all the expressions that the string text shows.

    >>> read_all("(+ 1 2) 7 (* 2 (- 3))")
    [('+', 1, 2), 7, ('*', 2, ('-', 3))]
    >>> read_all("")
    []
    """
    tokens = tokenize(text)
    expressions = []
    while len(tokens) > 0:
        expressions.append(read_from(tokens))
    return expressions


def refusal(text):
    """Return the message with which read refuses the text, or None if it accepts it.

    >>> refusal("(+ 1 (* 2 3")
    'unexpected end of input'
    >>> refusal("(+ 1 2))")
    'unexpected )'
    >>> print(refusal("(+ 1 2)"))
    None
    """
    try:
        read(text)
    except CalcError as e:
        return str(e)
    return None


def to_lisp(e):
    """Return the expression e as a string in the notation of Lisp.

    >>> to_lisp(("+", 1, ("*", 2, 3)))
    '(+ 1 (* 2 3))'
    >>> to_lisp(read("( *   (+ 1 2)(- 5) )"))
    '(* (+ 1 2) (- 5))'
    """
    if isinstance(e, tuple):
        return "(" + " ".join([to_lisp(part) for part in e]) + ")"
    return str(e)


def count_atoms(e):
    """Return the number of atoms, numbers and symbols, in the expression e.

    >>> count_atoms(read("(+ 1 (* 2 3))"))
    5
    >>> count_atoms(read("()"))
    0
    """
    if isinstance(e, tuple):
        return sum([count_atoms(part) for part in e])
    return 1


def nesting(e):
    """Return how deep the combinations of the expression e are nested.

    >>> nesting(read("7")), nesting(read("(+ 1 2)")), nesting(read("(+ 1 (* 2 (- 3)))"))
    (0, 1, 3)
    """
    if isinstance(e, tuple):
        return 1 + max([0] + [nesting(part) for part in e])
    return 0


print("From a text to tokens")
text = "(* (+ 1 2)   (- 10 4) 2.5)"
print("  the text:  ", text)
print("  the tokens:", tokenize(text))

print()
print("From tokens to a tree")
expression = read(text)
print("  the expression:", expression)
print("  its operator:", expression[0], "| its operands:", expression[1:])
print("  atoms:", count_atoms(expression), "| nesting:", nesting(expression))

print()
print("And back")
print("  to_lisp:", to_lisp(expression))
print("  the round trip gives the same tree:", read(to_lisp(expression)) == expression)

print()
print("read_from takes one expression and leaves the rest")
tokens = tokenize("7 (- 8 2) x")
while len(tokens) > 0:
    print("  read:", read_from(tokens), "| left:", tokens)

print()
print("Accepted or refused?")
for text in ["(+ 1 (* 2 3))", "(+ 1 (* 2 3", "(+ 1 2))", ")(", "(+ 1 2) 3", "((1) ())",
             ""]:
    problem = refusal(text)
    if problem is None:
        print(f"  {text!r} is read as {read(text)}")
    else:
        print(f"  {text!r} is refused: {problem}")

print()
print("The reader knows the notation, not the calculator")
for text in ["(1 2 3)", "(sqrt (+ x y))", "(to (be or) (not to be))"]:
    print(f"  {text} has {count_atoms(read(text))} atoms; as data: {read(text)}")

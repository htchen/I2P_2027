"""Week 14 example: an evaluation, one step at a time.

calc_eval returns a number, and the way to it is gone. The functions of
this file show the way. step(e) carries out one application: it finds the
first combination whose operands are all numbers, and puts the value of
that combination in its place. Its result is an expression again, so the
function can be applied to its own result until a number is left. That is
the substitution model of Week 1, carried out by a program on expressions
that are data.

Run this file:    python3 steps.py

Before you run it: write down the lines that the evaluation of
(+ (* 2 3) (- 10 4 1)) passes through, from the expression to its value.
"""


def product(numbers):
    """Return the product of a list of numbers."""
    result = 1
    for x in numbers:
        result = result * x
    return result


OPERATORS = {
    "+": sum,
    "*": product,
    "-": lambda numbers: numbers[0] - sum(numbers[1:]),
    "/": lambda numbers: numbers[0] / product(numbers[1:]),
}


def is_number(e):
    """Return True if the expression e is a number."""
    return isinstance(e, (int, float))


def to_lisp(e):
    """Return the expression e as a string in the notation of Lisp."""
    if isinstance(e, tuple):
        return "(" + " ".join([to_lisp(part) for part in e]) + ")"
    return str(e)


def is_ready(e):
    """Return True if e is a combination whose operands are all numbers.

    >>> is_ready(("*", 2, 3)), is_ready(("+", 1, ("*", 2, 3))), is_ready(7)
    (True, False, False)
    """
    return isinstance(e, tuple) and all([is_number(operand) for operand in e[1:]])


def step(e):
    """Return the expression e after one application.

    The first combination whose operands are all numbers is replaced by
    its value. A number is returned as it is.

    >>> step(("+", 1, ("*", 2, 3)))
    ('+', 1, 6)
    >>> step(("+", 1, 6))
    7
    >>> step(("+", ("*", 2, 3), ("-", 10, 4, 1)))
    ('+', 6, ('-', 10, 4, 1))
    """
    if is_number(e):
        return e
    if is_ready(e):
        return OPERATORS[e[0]](list(e[1:]))
    parts = list(e)
    position = 1
    while is_number(parts[position]):
        position = position + 1
    parts[position] = step(parts[position])
    return tuple(parts)


def steps(e):
    """Return the list of the expressions from e to its value.

    >>> steps(("+", 1, ("*", 2, 3)))
    [('+', 1, ('*', 2, 3)), ('+', 1, 6), 7]
    >>> steps(5)
    [5]
    """
    result = [e]
    while not is_number(e):
        e = step(e)
        result.append(e)
    return result


def count_calls(e):
    """Return how many calls of calc_eval and of calc_apply the value of e needs.

    calc_eval is called once for every expression, and calc_apply once for
    every combination.

    >>> count_calls(("+", 1, ("*", 2, 3)))
    (5, 2)
    >>> count_calls(7)
    (1, 0)
    """
    if is_number(e):
        return (1, 0)
    evals, applies = 1, 1
    for operand in e[1:]:
        more_evals, more_applies = count_calls(operand)
        evals, applies = evals + more_evals, applies + more_applies
    return (evals, applies)


def traced_eval(e, indent):
    """Return the value of e, and print every call of the evaluator on the way.

    >>> traced_eval(("*", 2, ("+", 1, 2)), "")
    eval (* 2 (+ 1 2))
        eval 2
        eval (+ 1 2)
            eval 1
            eval 2
            apply + to [1, 2] -> 3
        apply * to [2, 3] -> 6
    6
    """
    print(indent + "eval " + to_lisp(e))
    if is_number(e):
        return e
    arguments = [traced_eval(operand, indent + "    ") for operand in e[1:]]
    result = OPERATORS[e[0]](arguments)
    print(f"{indent}    apply {e[0]} to {arguments} -> {result}")
    return result


print("One application at a time")
for e in [("+", ("*", 2, 3), ("-", 10, 4, 1)),
          ("*", ("+", 1, 2), ("-", 10, ("*", 2, 2)), 2),
          ("/", ("+", 1, 2, 3), ("-", 0, 4))]:
    for line in steps(e):
        print("   ", to_lisp(line))
    evals, applies = count_calls(e)
    print(f"    ({len(steps(e)) - 1} steps; calc_eval would be called {evals} times,"
          f" calc_apply {applies} times)")
    print()

print("The calls of the evaluator, as a tree")
print("    value:", traced_eval(("+", ("*", 2, 3), ("-", 10, 4, 1)), "    "))

print()
print("The steps are expressions, so a program can look at them")
history = steps(("*", ("+", 1, 2), ("+", 3, 4), ("+", 5, 6)))
print("    the lines:", [to_lisp(line) for line in history])
print("    with one combination left:",
      [to_lisp(line) for line in history if is_ready(line)])
print("    the numbers that appear on the way:",
      sorted({part for line in history if not is_number(line) for part in line[1:]
              if is_number(part)}))

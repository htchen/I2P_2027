"""Week 16 example: a machine below the interpreter.

An interpreter walks over the tree of an expression every time the
expression is evaluated. The machine of this file cannot walk over a
tree. It has a stack of numbers and eight instructions, and it carries
out a list of instructions one after the other. A real computer works in
this way, with a few more instructions.

- run_machine(program, memory) is the machine. It behaves as the machine
  of practice problem 16 does. Here it is divided into two functions, so
  that trace can use one of them.
- trace(program, memory) runs a program and prints one line for every
  instruction that is carried out: where it stands, and the stack after it.
- assemble(text) writes the program for an expression in postfix notation
  (Week 14). The programs with a choice are written by hand.

Practice problem 16 asks for the next step: a function that writes such
programs from the tree of an expression. That function is a compiler.

One thing this machine cannot do. A skip only goes forwards, so a
program of n instructions carries out at most n instructions. A real
machine can also go backwards, and that is what a loop is.

Run this file:    python3 machine.py

Before you run it: the program
    [("push", 2), ("push", 3), ("push", 4), ("mul",), ("add",)]
leaves one number on the stack. Which one? And the program MAXIMUM below
has seven instructions. How many of them are carried out when x is 3 and
y is 8, and how many when x is 8 and y is 3?
"""


class MachineError(Exception):
    """A program that the machine cannot run."""


def step(program, at, stack, memory):
    """Carry out the instruction at the position `at` of the program.

    The function changes the stack, and it returns the position of the
    instruction that comes next.

    >>> stack = [2, 3]
    >>> step([("push", 4), ("mul",)], 0, stack, {}), stack
    (1, [2, 3, 4])
    >>> step([("push", 4), ("mul",)], 1, stack, {}), stack
    (2, [2, 12])
    >>> step([("skip", 3), ("add",), ("add",), ("add",)], 0, stack, {})
    4
    """
    instruction = program[at]
    at = at + 1
    name = instruction[0]
    if name == "push":
        stack.append(instruction[1])
    elif name == "load":
        if instruction[1] not in memory:
            raise MachineError("unknown name: " + str(instruction[1]))
        stack.append(memory[instruction[1]])
    elif name == "skip" or name == "skip-if-zero":
        if name == "skip-if-zero" and len(stack) == 0:
            raise MachineError("the stack is empty")
        if instruction[1] < 0 or at + instruction[1] > len(program):
            raise MachineError("a skip leaves the program")
        if name == "skip" or stack.pop() == 0:
            at = at + instruction[1]
    elif name in ["add", "sub", "mul", "less"]:
        if len(stack) < 2:
            raise MachineError("the stack is empty")
        right = stack.pop()
        left = stack.pop()
        if name == "add":
            stack.append(left + right)
        elif name == "sub":
            stack.append(left - right)
        elif name == "mul":
            stack.append(left * right)
        elif left < right:
            stack.append(1)
        else:
            stack.append(0)
    else:
        raise MachineError("unknown instruction: " + str(name))
    return at


def run_machine(program, memory):
    """Run the program, a list of instructions, with the values of the
    dictionary memory, and return the number that is left on the stack.

    >>> run_machine([("push", 2), ("push", 3), ("push", 4), ("mul",), ("add",)], {})
    14
    >>> run_machine([("load", "x"), ("load", "x"), ("mul",)], {"x": 12})
    144
    >>> run_machine([("push", 7), ("push", 2), ("sub",)], {})
    5
    >>> run_machine([("push", 7), ("push", 2), ("less",)], {})
    0
    """
    stack = []
    at = 0
    while at < len(program):
        at = step(program, at, stack, memory)
    if len(stack) != 1:
        raise MachineError(f"{len(stack)} numbers are on the stack at the end")
    return stack[0]


def text_of(instruction):
    """Return the instruction as a text without quotes and parentheses.

    >>> text_of(("push", 4)), text_of(("skip-if-zero", 2)), text_of(("mul",))
    ('push 4', 'skip-if-zero 2', 'mul')
    """
    return " ".join([str(part) for part in instruction])


def trace(program, memory):
    """Run the program as run_machine does, print a line for every instruction
    that is carried out, and return the number of these instructions.

    >>> trace([("push", 2), ("push", 3), ("add",)], {})
          0  push 2            [2]
          1  push 3            [2, 3]
          2  add               [5]
    3
    """
    stack = []
    at = 0
    count = 0
    while at < len(program):
        here = at
        at = step(program, at, stack, memory)
        count = count + 1
        print(f"    {here:3}  {text_of(program[here]):17} {stack}")
    return count


OPERATORS = {"+": "add", "-": "sub", "*": "mul", "<": "less"}


def assemble(text):
    """Return the program for an expression in postfix notation.

    A token is an operator, a whole number that is not negative, or a name.

    >>> assemble("2 3 4 * +")
    [('push', 2), ('push', 3), ('push', 4), ('mul',), ('add',)]
    >>> assemble("x 1 - x *")
    [('load', 'x'), ('push', 1), ('sub',), ('load', 'x'), ('mul',)]
    """
    program = []
    for token in text.split():
        if token in OPERATORS:
            program.append((OPERATORS[token],))
        elif token.isdigit():
            program.append(("push", int(token)))
        else:
            program.append(("load", token))
    return program


def answer(program, memory):
    """Run the program. Return its result, or the message of a MachineError.

    >>> answer(assemble("2 3"), {})
    'MachineError: 2 numbers are on the stack at the end'
    >>> answer(assemble("2 3 +"), {})
    5
    """
    try:
        return run_machine(program, memory)
    except MachineError as error:
        return "MachineError: " + str(error)


# The larger of x and y, written by hand. The comments say what the
# instructions mean together. The machine sees only the list.
MAXIMUM = [
    ("load", "x"),
    ("load", "y"),
    ("less",),               # 1 if x < y, and 0 otherwise
    ("skip-if-zero", 2),     # x is not smaller: leave out the next two
    ("load", "y"),           # x is smaller: the answer is y
    ("skip", 1),             # ... and leave out the other answer
    ("load", "x"),
]

# 1 if x lies between 1 and 9, and 0 otherwise. The second test is not
# carried out if the first one has failed.
ONE_DIGIT = [
    ("push", 0),
    ("load", "x"),
    ("less",),               # 0 < x ?
    ("skip-if-zero", 4),     # no: leave out the second test
    ("load", "x"),
    ("push", 10),
    ("less",),               # x < 10 ?
    ("skip", 1),
    ("push", 0),             # the answer if the first test has failed
]


print("1. A program is a list of instructions")
program = assemble("2 3 4 * +")
print("    2 + 3 * 4 in postfix notation is 2 3 4 * +, and assemble makes of it:")
print("   ", program)
count = trace(program, {})
print("    result:", run_machine(program, {}), " instructions carried out:", count)

print()
print("2. Names get their values from the memory")
program = assemble("x 1 - x *")
print("    (x - 1) * x, with the memory {'x': 7}:")
trace(program, {"x": 7})
print("    The same program with other memories:",
      [run_machine(program, {"x": x}) for x in [1, 2, 3, 10]])

print()
print("3. A choice: the machine leaves instructions out")
for memory in [{"x": 3, "y": 8}, {"x": 8, "y": 3}]:
    print("    MAXIMUM with the memory", memory)
    count = trace(MAXIMUM, memory)
    print("    result:", run_machine(MAXIMUM, memory),
          " instructions carried out:", count, "of", len(MAXIMUM))

print()
print("4. A test that is not always carried out")
print("    ONE_DIGIT for x = -5, 0, 1, 9, 10:",
      [run_machine(ONE_DIGIT, {"x": x}) for x in [-5, 0, 1, 9, 10]])
print("    With x = -5:")
trace(ONE_DIGIT, {"x": -5})

print()
print("5. Programs that the machine refuses")
refused = [
    ("two numbers are left", assemble("2 3")),
    ("an operand is missing", assemble("2 +")),
    ("a name has no value", assemble("x 1 +")),
    ("a skip is too long", [("push", 1), ("skip", 5)]),
    ("an instruction is unknown", [("push", 1), ("jump", 0)]),
]
for reason, program in refused:
    print(f"    {reason:26}", answer(program, {}))

# Week 16 Practice - Problem 16 - Challenging (about 35 minutes)
# Check the examples:  python3 -m doctest p16_a_compiler_for_a_small_machine.py

"""
# A Compiler for a Small Machine

An interpreter walks over the tree of an expression every time the
expression is evaluated. A *compiler* walks over the tree once. It
writes a program for a simpler machine, and that machine does the rest,
as often as one likes. This is the last step of the course, and the
first step of the next one.

**The machine.** The file gives you `run_machine(program, memory)`. A
program is a list of instructions, and an instruction is a tuple. The
machine has a stack of numbers, which is empty at the beginning, and it
carries out the instructions one after the other. `memory` is a
dictionary that gives the values of names.

- `("push", n)` puts the number `n` on the stack.
- `("load", name)` puts the value of the name on the stack.
- `("add",)`, `("sub",)`, and `("mul",)` take two numbers from the stack
  and put their sum, their difference, or their product there. The number
  that was put on the stack first is the left operand.
- `("less",)` takes two numbers in the same way. It puts 1 there if the
  left one is smaller than the right one, and 0 otherwise.
- `("skip", k)` leaves out the next `k` instructions.
- `("skip-if-zero", k)` takes one number from the stack. If it is 0, the
  machine leaves out the next `k` instructions.

At the end, one number must be left on the stack. It is the result.

**The expressions** are those of Week 14, with names:

- an integer, or a string, which is a name;
- `("+", a, b)`, `("-", a, b)`, `("*", a, b)`, `("<", a, b)`, with two
  operands each. `("<", a, b)` has the value 1 if `a` is smaller than
  `b`, and 0 otherwise.
- `("if", test, yes, no)`. If the value of `test` is not 0, the value is
  that of `yes`, and `no` is not evaluated. If it is 0, the value is
  that of `no`, and `yes` is not evaluated.
- `("and", a, b)`, which means the same as `("if", a, b, 0)`, and
  `("or", a, b)`, which means the same as `("if", a, 1, b)`.

Write `compile_expression(e)`. It returns a program, a list of
instructions. For every memory that gives a value to the names that are
needed, `run_machine` returns the value of `e` for this program.

For a number, a name, and the four operators, the program is the
expression in postfix notation (Week 14, practice problems 7 and 12):
first the program of the left operand, then the program of the right
one, then one instruction. `if` is the new part. The machine has no
instruction that chooses. It can only leave instructions out, so the
program of an `if` has this form, and your task is to find the two
numbers:

```text
program of test
("skip-if-zero", ?)
program of yes
("skip", ?)
program of no
```

A part that is not evaluated must not run: in the tests it may hold a
name that the memory does not have. And every part of `e` is compiled
once: the program of an expression is never longer than three
instructions for each of its numbers, names, and operators.

## Restrictions

- Do not import anything.
"""


class MachineError(Exception):
    """A program that the machine cannot run. (Given.)"""


def run_machine(program, memory):
    """Run the program, a list of instructions, with the values of the dictionary
    memory, and return the number that is left on the stack. (Given.)"""
    stack = []
    at = 0
    while at < len(program):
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
    if len(stack) != 1:
        raise MachineError(f"{len(stack)} numbers are on the stack at the end")
    return stack[0]


def compile_expression(e):
    """Return a program for the machine that computes the value of the expression e.

    >>> compile_expression(("+", 1, ("*", "x", 3)))
    [('push', 1), ('load', 'x'), ('push', 3), ('mul',), ('add',)]
    >>> run_machine(compile_expression(("+", 1, ("*", "x", 3))), {"x": 5})
    16
    >>> absolute = compile_expression(("if", ("<", "x", 0), ("-", 0, "x"), "x"))
    >>> run_machine(absolute, {"x": -7}), run_machine(absolute, {"x": 7})
    (7, 7)
    >>> run_machine(compile_expression(("or", "x", "y")), {"x": 2})
    1
    >>> run_machine(compile_expression(("and", "x", "y")), {"x": 2, "y": 9})
    9
    """
    "*** YOUR CODE HERE ***"

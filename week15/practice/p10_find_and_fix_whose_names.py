# Week 15 Practice - Problem 10 - Standard (about 15 minutes)
# Check the examples:  python3 -m doctest p10_find_and_fix_whose_names.py

"""
# Find and Fix: Whose Names?

A very small language has numbers, names, sums, and functions of one
parameter. Its expressions are nested tuples.

| Expression | Meaning |
|---|---|
| a number | itself |
| a string | a name, with the value that the environment gives it |
| `("+", a, b)` | the sum of the values of `a` and `b` |
| `("fn", name, body)` | a function with the parameter `name` |
| `(f, a)` | a call: the value of `f` is applied to the value of `a` |

An environment is a dictionary. The value of a `fn` form is the tuple
`("function", name, body, env)`, in which `env` is the dictionary in
which the form was evaluated. A call makes a new dictionary and evaluates
the body of the function in it. The rule of the language is the rule of
the lecture: the new dictionary has the bindings of the dictionary *of
the function*, and one more, the parameter bound to the argument. No
dictionary is ever changed after it was made, so a copy does the work of
a frame with a parent.

`value(e, env)` is supposed to return the value of `e` in `env`.

```python
def value(e, env):
    if isinstance(e, (int, float)):
        return e
    if isinstance(e, str):
        return env[e]
    if e[0] == "+":
        return value(e[1], env) + value(e[2], env)
    if e[0] == "fn":
        return ("function", e[1], e[2], env)
    function = value(e[0], env)
    argument = value(e[1], env)
    frame = dict(env)
    frame[function[1]] = argument
    return value(function[2], frame)
```

The function has a bug. Do two things.

1. Bind the name `counterexample` to an expression of the language whose
   value in the empty environment is a number, and for which
   `value(counterexample, {})` does not return that number: it returns
   another one, or it stops with an exception. Written as a nested
   tuple, the expression has at most 50 strings and numbers. For many
   expressions the function is right, so choose with care.
2. Write `fixed_value(e, env)`, which returns the right value of every
   expression of the language in every environment.

## Restrictions

- Do not import anything.
"""


counterexample = (("fn", "x", ("+", "x", 1)), 2)


def fixed_value(e, env):
    """Return the value of the expression e in the dictionary env.

    >>> fixed_value(("+", "n", 1), {"n": 4})
    5
    >>> fixed_value((("fn", "x", ("+", "x", "x")), 21), {})
    42
    >>> fixed_value((("fn", "f", ("f", ("f", 5))), ("fn", "n", ("+", "n", 1))), {})
    7
    >>> fixed_value(("fn", "x", ("+", "x", "k")), {"k": 1})
    ('function', 'x', ('+', 'x', 'k'), {'k': 1})
    """
    "*** YOUR CODE HERE ***"

# Week 5 Practice - Problem 15 - Challenging (about 30 minutes)
# Check the examples:  python3 -m doctest p15_church_numerals.py

"""
# Church Numerals

The logician Alonzo Church showed that numbers can be represented by
functions alone. The *Church numeral* for the number `n` is a function that
takes a function `f` and returns the function that applies `f` to its
argument `n` times. So if `three` is the Church numeral for 3, then
`three(f)(x)` is `f(f(f(x)))`.

Two definitions are given: `zero`, the numeral for 0, and `successor(n)`,
which returns the numeral that follows the numeral `n`. The function
`increment`, which adds 1 to an integer, is given as well.

Define six things. No integer arithmetic is needed for them, only function
calls, and the restrictions below exclude it.

- `one(f)` and `two(f)`: the numerals for 1 and 2, written directly, without
  `successor`.
- `church_to_int(n)` returns the integer that the numeral `n` stands for.
- `add_church(m, n)` returns the numeral for the sum of the numerals `m` and
  `n`.
- `mul_church(m, n)` returns the numeral for their product.
- `pow_church(m, n)` returns the numeral for `m` to the power `n`.

A hint for the last three: applying `f` `m` + `n` times means applying it
`n` times and then `m` times more. Applying `f` `m` x `n` times means
applying "`f` `n` times" `m` times.

## Restrictions

- Do not use loops or comprehensions.
- Do not use recursion; no function may call itself.
- Do not import anything.
- Do not use the `+` operator.
- Do not use the `-` operator.
- Do not use the `*` operator.
- Do not use the `**` operator.
- Do not use `pow`.
"""


def zero(f):
    """The Church numeral for 0: apply f zero times."""
    return lambda x: x


def successor(n):
    """Return the Church numeral that follows the numeral n."""
    return lambda f: lambda x: f(n(f)(x))


def increment(k):
    """Return the integer k + 1."""
    return k + 1


def one(f):
    """The Church numeral for 1: apply f once.

    >>> one(lambda x: x * 10)(7)
    70
    """
    "*** YOUR CODE HERE ***"


def two(f):
    """The Church numeral for 2: apply f twice.

    >>> two(lambda x: x * 10)(7)
    700
    """
    "*** YOUR CODE HERE ***"


def church_to_int(n):
    """Return the integer that the Church numeral n stands for.

    >>> church_to_int(zero)
    0
    >>> church_to_int(successor(successor(successor(zero))))
    3
    """
    "*** YOUR CODE HERE ***"


def add_church(m, n):
    """Return the Church numeral for m + n.

    >>> church_to_int(add_church(two, successor(two)))
    5
    """
    "*** YOUR CODE HERE ***"


def mul_church(m, n):
    """Return the Church numeral for m * n.

    >>> church_to_int(mul_church(two, successor(two)))
    6
    """
    "*** YOUR CODE HERE ***"


def pow_church(m, n):
    """Return the Church numeral for m to the power n.

    >>> church_to_int(pow_church(two, successor(two)))
    8
    """
    "*** YOUR CODE HERE ***"

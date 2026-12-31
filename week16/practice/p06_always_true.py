# Week 16 Practice - Problem 6 - Standard (about 15 minutes)
# Check the examples:  python3 -m doctest p06_always_true.py

"""
# Always True

"It rains or it does not rain" is true whatever the weather is. A
sentence of logic that is true in every case is called a *tautology*.

An expression of logic is written as in Week 9. It is

- `True` or `False`;
- a string, which is a name that stands for a truth value;
- `("not", a)`, which is true if `a` is false;
- `("and", a, b)`, which is true if both `a` and `b` are true;
- `("or", a, b)`, which is true if at least one of `a` and `b` is true;
- `("implies", a, b)`, which is false only if `a` is true and `b` is
  false;
- `("same", a, b)`, which is true if `a` and `b` have the same truth
  value.

Here `a` and `b` are expressions again.

Write `always_true(e, names)`. `e` is an expression, and `names` is a list
of different names. Every name of `e` is in the list, and the list may
hold names that `e` does not use. The function returns `True` if `e` is
true for every way of giving each name the value `True` or `False`, and
`False` otherwise.

With `n` names there are `2 ** n` ways. The tests have at most 10 names.

Two ideas of the course meet here. Finding the truth value of an
expression, when the values of its names are known, is the evaluator of
Week 9. Going through all the ways is the tree recursion of Week 8: the
first name is true or it is false, and in both cases the same question is
left for the other names.

## Restrictions

- Do not import anything.
"""


def always_true(e, names):
    """Return True if the expression e is true for all truth values of the names.

    >>> always_true(("or", "rain", ("not", "rain")), ["rain"])
    True
    >>> always_true(("or", "p", "q"), ["p", "q"])
    False
    >>> always_true(("implies", ("and", "p", "q"), "p"), ["p", "q"])
    True
    >>> left = ("not", ("and", "p", "q"))
    >>> right = ("or", ("not", "p"), ("not", "q"))
    >>> always_true(("same", left, right), ["p", "q"])
    True
    >>> always_true(("implies", "p", "q"), ["p", "q"])
    False
    """
    "*** YOUR CODE HERE ***"

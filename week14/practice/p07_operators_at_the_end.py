# Week 14 Practice - Problem 7 - Standard (about 12 minutes)
# Check the examples:  python3 -m doctest p07_operators_at_the_end.py

"""
# Operators at the End

In *postfix notation* an operator stands after its two operands: `1 2 +`
means 1 + 2, and `1 2 3 * +` means 1 + 2 * 3. The notation needs no
parentheses, and no rule about which operator comes first.

Write `postfix(text)`, which returns the value of an expression in
postfix notation. The tokens of `text` are separated by spaces. A token
is one of the operators `+`, `-`, `*`, `/`, or an integer in a form that
`int` accepts.

The value is computed with a list of numbers, which is empty at the
beginning. The tokens are read from left to right.

- A number is put at the end of the list.
- An operator takes the last two numbers out of the list, is applied to
  them, and its result is put at the end of the list. The number that was
  the last one in the list is the right operand, so `7 2 -` is 5. The
  operators mean what they mean in Python: `/` is the division with `/`.

After the last token one number is left in the list. It is the value.

A mistake in the text is answered with a `ValueError`:

- with the message `"too few operands"`, if an operator finds fewer than
  two numbers in the list;
- with the message `"too many operands"`, if more than one number is left
  at the end;
- with the message `"no expression"`, if no number is left at the end,
  because the text has no token;
- for a token that is no operator and that `int` refuses, the `ValueError`
  of `int` is the right exception: do not handle it.

A division by zero is no mistake of the notation. The function does not
handle the `ZeroDivisionError` of Python either.
"""


from operator import add, sub, mul, truediv


def postfix(text):
    """Return the value of the expression in postfix notation that text shows.

    >>> postfix("1 2 +")
    3
    >>> postfix("1 2 3 * +")
    7
    >>> postfix("7 2 -")
    5
    >>> postfix("2 3 4 +")
    Traceback (most recent call last):
        ...
    ValueError: too many operands
    >>> postfix("2 +")
    Traceback (most recent call last):
        ...
    ValueError: too few operands
    """
    "*** YOUR CODE HERE ***"

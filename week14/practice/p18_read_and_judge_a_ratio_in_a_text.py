# Week 14 Practice - Problem 18 - Standard (about 15 minutes)
# Check the examples:  python3 -m doctest p18_read_and_judge_a_ratio_in_a_text.py

"""
# Read and Judge: A Ratio in a Text

A *ratio* is a text with exactly one slash, such as `3/4`, in which `int`
accepts the part before the slash and the part after it, and in which the
number after the slash is not 0. The file below defines five functions,
`ratio_a` to `ratio_e`. Each of them takes a string and is supposed to do
this:

- if the string is a ratio, return the first number divided by the
  second, which is 0.75 for `"3/4"`;
- for every other string, raise a `ValueError` with the message
  `no ratio`.

Each of the five passes its two examples. But only some of them are right
for every string.

All five call `text.split("/")`, which cuts a text at every slash:
`"3/4".split("/")` is `["3", "4"]`, `"34".split("/")` is `["34"]`, and
`"3/4/5".split("/")` is `["3", "4", "5"]`.

Read the five functions and judge them. Below the functions, replace each
`"?"`:

- if the function is right for every string, by `None`;
- if it is not, by a string for which the function does not do what it is
  supposed to do: it returns another value, it returns a value where it
  should raise the `ValueError`, or it raises another exception.

`wrong_a` belongs to `ratio_a`, `wrong_b` to `ratio_b`, and so on. Do not
change the five functions.

Decide by reading first. For every operation that can fail, ask which
exception it raises, and whether a clause of the `try` statement around it
handles an exception of that class. Then you may call the functions at the
prompt, to test what you think.

Your string has at most 10 characters. A string for which the function is
wrong, but which is not one of the shortest such strings, earns a part of
the points.
"""


def ratio_a(text):
    """Return the value of the ratio that the string text shows.

    >>> ratio_a("3/4")
    0.75
    >>> ratio_a("x/4")
    Traceback (most recent call last):
        ...
    ValueError: no ratio
    """
    parts = text.split("/")
    if len(parts) != 2:
        raise ValueError("no ratio")
    try:
        return int(parts[0]) / int(parts[1])
    except (ValueError, ZeroDivisionError):
        raise ValueError("no ratio")


def ratio_b(text):
    """Return the value of the ratio that the string text shows.

    >>> ratio_b("3/4")
    0.75
    >>> ratio_b("x/4")
    Traceback (most recent call last):
        ...
    ValueError: no ratio
    """
    try:
        top, bottom = text.split("/")
        top, bottom = int(top), int(bottom)
    except ValueError:
        raise ValueError("no ratio")
    return top / bottom


def ratio_c(text):
    """Return the value of the ratio that the string text shows.

    >>> ratio_c("3/4")
    0.75
    >>> ratio_c("x/4")
    Traceback (most recent call last):
        ...
    ValueError: no ratio
    """
    parts = text.split("/")
    try:
        return int(parts[0]) / int(parts[1])
    except (ValueError, IndexError, ZeroDivisionError):
        raise ValueError("no ratio")


def ratio_d(text):
    """Return the value of the ratio that the string text shows.

    >>> ratio_d("3/4")
    0.75
    >>> ratio_d("x/4")
    Traceback (most recent call last):
        ...
    ValueError: no ratio
    """
    try:
        top, bottom = text.split("/")
        return int(top) / int(bottom)
    except (ValueError, ZeroDivisionError):
        raise ValueError("no ratio")


def ratio_e(text):
    """Return the value of the ratio that the string text shows.

    >>> ratio_e("3/4")
    0.75
    >>> ratio_e("x/4")
    Traceback (most recent call last):
        ...
    ValueError: no ratio
    """
    parts = text.split("/")
    try:
        top, bottom = int(parts[0]), int(parts[1])
    except ValueError:
        raise ValueError("no ratio")
    if len(parts) > 2 or bottom == 0:
        raise ValueError("no ratio")
    return top / bottom


wrong_a = "?"
wrong_b = "?"
wrong_c = "?"
wrong_d = "?"
wrong_e = "?"

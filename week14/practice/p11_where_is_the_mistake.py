# Week 14 Practice - Problem 11 - Intermediate (about 18 minutes)
# Check the examples:  python3 -m doctest p11_where_is_the_mistake.py

"""
# Where Is the Mistake?

A message such as "unexpected )" says what is wrong with a text. A person
who has to correct the text also wants to know where. An exception is an
object, so it can carry that as an attribute.

Define a class of exceptions `BracketError`, a subclass of `Exception`.
`BracketError(message, position)` makes an exception `e` whose message is
`message`, so that `str(e)` returns it, and whose attribute `e.position`
is `position`. For that, give the class an `__init__` method that calls
`Exception.__init__(self, message)` and then binds the attribute.

Then write `check_brackets(text)`. The string `text` may have brackets of
three kinds among its characters: `( )`, `[ ]`, and `{ }`. All the other
characters do not matter. Each closing bracket must close the bracket
that was opened last and is still open, and that must be a bracket of its
own kind. If all the brackets of the text match in this way, the function
returns the number of pairs.

If not, it raises a `BracketError` for the first mistake, read from the
left:

- A closing bracket comes when no bracket is open, or when the bracket
  that was opened last and is still open is of another kind. The message
  is `"unexpected "` and the closing bracket, as in `"unexpected ]"`. The
  position is the index of that closing bracket in the text.
- The text ends, and a bracket is still open. The message is
  `"unclosed "` and the open bracket that is nearest to the end of the
  text, as in `"unclosed ("`. The position is the index of that bracket.

The text may be long, and its brackets may be nested many thousand deep.
"""


# Define the class BracketError here.


def check_brackets(text):
    """Return the number of pairs of brackets in the string text, if they match.

    >>> check_brackets("f(a[1], {b: (c)})")
    4
    >>> check_brackets("no brackets")
    0
    >>> try:
    ...     print(check_brackets("f(a[1)]"))
    ... except BracketError as e:
    ...     print(e, "at", e.position)
    unexpected ) at 5
    >>> try:
    ...     print(check_brackets("{ (a) [b"))
    ... except BracketError as e:
    ...     print(e, "at", e.position)
    unclosed [ at 6
    """
    "*** YOUR CODE HERE ***"

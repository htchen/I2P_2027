# Week 10 Practice - Problem 16 - Challenging (about 30 minutes)
# Check the examples:  python3 -m doctest p16_undo_and_redo.py

"""
# Undo and Redo

Most programs that edit something have the commands *undo* and *redo*.
This problem builds them for a very simple document: a list of items that
grows and shrinks at its end.

Write `make_document()`. It returns a dictionary of five functions that
share the state of one document, which is empty at first.

- `doc["add"](item)` adds the item at the end of the document.
- `doc["remove"]()` removes the last item of the document and returns it.
  For an empty document it returns `None`, and the call is not a change.
- `doc["undo"]()` takes back the latest change that has not been taken
  back, so that the document is as it was before that change, and returns
  `True`. If there is no change to take back, it returns `False`.
- `doc["redo"]()` makes the change again that the latest `undo` took back,
  and returns `True`. If there is no such change, it returns `False`.
- `doc["items"]()` returns the items of the document as a new list.

The calls of `add` and `remove` are the changes. Several calls of `undo`
take back several changes, the latest change first, and several calls of
`redo` make them again, in the opposite order. After a new change, the
changes that were taken back are forgotten: `redo` returns `False`.

Whoever changes the list that `items` has returned must not change the
document by it. Every document has a state of its own. The items of the
hidden tests are numbers and strings, and no test makes more than 1000
changes.

## Restrictions

- Do not import anything.
"""


def make_document():
    """Return a dictionary with the functions add, remove, undo, redo, and
    items of a new document.

    >>> doc = make_document()
    >>> doc["add"]("a")
    >>> doc["add"]("b")
    >>> doc["add"]("c")
    >>> doc["remove"]()
    'c'
    >>> doc["undo"]()
    True
    >>> doc["items"]()
    ['a', 'b', 'c']
    >>> doc["undo"](), doc["undo"](), doc["items"]()
    (True, True, ['a'])
    >>> doc["redo"](), doc["items"]()
    (True, ['a', 'b'])
    >>> doc["add"]("z")
    >>> doc["redo"](), doc["items"]()
    (False, ['a', 'b', 'z'])
    """
    "*** YOUR CODE HERE ***"

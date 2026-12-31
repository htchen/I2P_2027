# Week 11 Practice - Problem 15 - Challenging (about 30 minutes)
# Check the examples:  python3 -m doctest p15_classes_made_of_dictionaries.py

"""
# Classes Made of Dictionaries

The class statement is a convenience. Everything that it does can be
done with dictionaries and functions, and doing it once by hand shows
how an attribute is found and how a method gets its `self`.

In this problem a class and an instance are plain dictionaries.

- A class is a dictionary with two keys: `"attributes"`, a dictionary of
  the attributes of the class by name, and `"base"`, its base class or
  `None`.
- An instance is a dictionary with two keys: `"attributes"`, a dictionary
  of the attributes of the instance itself, and `"class"`, its class.

Write four functions.

- `make_class(attributes, base=None)` returns a class with these
  attributes and this base class.
- `get(obj, name)` returns the value of the attribute `name` of `obj`,
  which is an instance or a class, by the rule of the lecture. For an
  instance it looks in the instance, then in its class, then in the base
  class of that class, and so on. For a class it begins in the class.
  When `obj` is an instance and the value is a function that was found
  in a class, the result is a bound method: a function that takes the
  remaining arguments and calls the function of the class with `obj` in
  front of them. In every other case the result is the value itself.
- `set_attribute(obj, name, value)` binds the name to the value in the
  attributes of `obj` itself, an instance or a class.
- `new(cls, *args)` returns a new instance of the class. If the class
  has an attribute `"__init__"`, of its own or from a base class, that
  function is called with the new instance and the arguments.

`callable(value)` is `True` if the value is a function. An attribute can
have any value, also `None` or 0. The hidden tests never ask for an
attribute that cannot be found. Do not use the class statement.

## Restrictions

- Do not use the class statement.
- Do not use `type`.
"""


# Define your helper functions here.


def make_class(attributes, base=None):
    """Return a class with these attributes and this base class.

    >>> def init(self, balance):
    ...     set_attribute(self, "balance", balance)
    >>> def deposit(self, amount):
    ...     set_attribute(self, "balance", get(self, "balance") + amount)
    ...     return get(self, "balance")
    >>> Account = make_class({"__init__": init, "deposit": deposit, "interest": 0.02})
    >>> acc = new(Account, 100)
    >>> get(acc, "deposit")(20)
    120
    >>> get(acc, "balance"), get(acc, "interest")
    (120, 0.02)
    >>> acc["attributes"]
    {'balance': 120}
    >>> get(Account, "deposit") is deposit
    True
    >>> Savings = make_class({"interest": 0.05}, Account)
    >>> get(new(Savings, 7), "interest"), get(new(Savings, 7), "deposit")(1)
    (0.05, 8)
    """
    "*** YOUR CODE HERE ***"


def get(obj, name):
    """Return the value of the attribute name of obj, an instance or a class."""
    "*** YOUR CODE HERE ***"


def set_attribute(obj, name, value):
    """Bind the name to the value in the attributes of obj itself."""
    "*** YOUR CODE HERE ***"


def new(cls, *args):
    """Return a new instance of the class, after its __init__ has run."""
    "*** YOUR CODE HERE ***"

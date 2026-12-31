# Week 15 Practice - Problem 2 - Fundamental (about 10 minutes)
# Check the examples:  python3 -m doctest p02_change_a_binding.py

"""
# Change a Binding

`define` binds a name in the first frame of an environment. Sometimes a
program wants something else: to change a binding that exists already,
in whichever frame of the chain it is. Python does this with a `nonlocal`
statement (Week 10), and Scheme has the form `set!` for it.

The file gives you the classes `LispError` and `Frame` of the lecture.
Write two functions.

- `frame_of(name, env)` returns the first frame of the environment `env`
  that binds the string `name`: `env` itself, or else its parent, and so
  on. If no frame of the chain binds the name, it returns `None`.
- `assign(name, value, env)` binds `name` to `value` in the frame that
  `frame_of` finds, and returns `None`. No other frame changes. If no
  frame binds the name, the function changes nothing and raises a
  `LispError` whose message is `unknown name: ` followed by the name.

A name may be bound to any value, also to `None`.
"""


class LispError(Exception):
    """A mistake in a program of the small Lisp. (Given.)"""


class Frame:
    """A frame of an environment: bindings of names, and a parent frame. (Given.)"""

    def __init__(self, parent):
        self.bindings = {}
        self.parent = parent

    def define(self, name, value):
        """Bind the name to the value in this frame."""
        self.bindings[name] = value

    def lookup(self, name):
        """Return the value of the name in the environment that begins here."""
        if name in self.bindings:
            return self.bindings[name]
        if self.parent is None:
            raise LispError("unknown name: " + name)
        return self.parent.lookup(name)


def frame_of(name, env):
    """Return the first frame of the environment env that binds name, or None.

    >>> g = Frame(None)
    >>> g.define("total", 0)
    >>> f1 = Frame(g)
    >>> f1.define("k", 5)
    >>> frame_of("total", f1) is g, frame_of("k", f1) is f1
    (True, True)
    >>> print(frame_of("k", g))
    None
    """
    "*** YOUR CODE HERE ***"


def assign(name, value, env):
    """Change the binding of name to value in the frame of env that binds it.

    >>> g = Frame(None)
    >>> g.define("total", 0)
    >>> f1 = Frame(g)
    >>> f1.define("k", 5)
    >>> assign("total", 15, f1)
    >>> g.bindings, f1.bindings
    ({'total': 15}, {'k': 5})
    >>> assign("k", 6, f1)
    >>> f1.lookup("k") + f1.lookup("total")
    21
    """
    "*** YOUR CODE HERE ***"

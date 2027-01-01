# Week 11 Practice - Problem 14 - Intermediate (about 20 minutes)
# Check the examples:  python3 -m doctest p14_expressions_as_objects.py

"""
# Expressions as Objects

In Week 9 an expression was a tuple, and one function, `deriv`, asked
every expression what kind it was. With objects it is the other way
round: every kind of expression is a class, and each class knows how to
do every operation for itself.

The classes `Expression` and `Number` below are complete. Write three
more classes in the same way.

- `Variable(name)` is a variable. Its name is a string.
- `Sum(left, right)` is the sum of two expressions.
- `Product(left, right)` is the product of two expressions.

Every class has these methods.

- The display of an expression is the Python expression that makes it,
  as in `Sum(Variable('x'), Number(3))`.
- `e.evaluate(env)` returns the value of the expression, a number. The
  dictionary `env` gives the value of every variable by its name.
- `e.deriv(var)` returns the derivative of the expression with respect to
  the variable whose name is `var`. The result is a new expression,
  built by these rules and not simplified:
  - the derivative of a number is `Number(0)`;
  - the derivative of a variable is `Number(1)` if its name is `var`,
    and `Number(0)` if it is not;
  - the derivative of `Sum(u, v)` is `Sum(du, dv)`;
  - the derivative of `Product(u, v)` is
    `Sum(Product(u, dv), Product(du, v))`.

  Here `du` and `dv` are the derivatives of `u` and `v`.

No method may ask what kind of expression it has in its hands: do not
use `isinstance` or `type`. A sum does not need to know what its two
parts are. It asks each of them for its value or for its derivative.

## Restrictions

- Do not use `isinstance`.
- Do not use `type`.
"""


class Expression:
    """What all expressions share: the operators + and * build new expressions."""

    def __add__(self, other):
        return Sum(self, other)

    def __mul__(self, other):
        return Product(self, other)


class Number(Expression):
    """A number.

    >>> Number(3)
    Number(3)
    >>> Number(3).evaluate({"x": 5})
    3
    >>> Number(3).deriv("x")
    Number(0)
    """

    def __init__(self, value):
        self.value = value

    def __repr__(self):
        return f"Number({repr(self.value)})"

    def evaluate(self, env):
        return self.value

    def deriv(self, var):
        return Number(0)


class Variable(Expression):
    """A variable with a name.

    >>> x = Variable("x")
    >>> x
    Variable('x')
    >>> x.evaluate({"x": 5, "y": 7})
    5
    >>> x.deriv("x"), x.deriv("y")
    (Number(1), Number(0))
    """

    def __init__(self, name):
        "*** YOUR CODE HERE ***"

    def __repr__(self):
        "*** YOUR CODE HERE ***"

    def evaluate(self, env):
        "*** YOUR CODE HERE ***"

    def deriv(self, var):
        "*** YOUR CODE HERE ***"


class Sum(Expression):
    """The sum of two expressions.

    >>> e = Sum(Variable("x"), Number(3))
    >>> e
    Sum(Variable('x'), Number(3))
    >>> e.evaluate({"x": 5})
    8
    >>> e.deriv("x")
    Sum(Number(1), Number(0))
    """

    def __init__(self, left, right):
        "*** YOUR CODE HERE ***"

    def __repr__(self):
        "*** YOUR CODE HERE ***"

    def evaluate(self, env):
        "*** YOUR CODE HERE ***"

    def deriv(self, var):
        "*** YOUR CODE HERE ***"


class Product(Expression):
    """The product of two expressions.

    >>> e = Product(Number(2), Variable("x"))
    >>> e.evaluate({"x": 5})
    10
    >>> e.deriv("x")
    Sum(Product(Number(2), Number(1)), Product(Number(0), Variable('x')))
    >>> square = Variable("x") * Variable("x") + Number(1)
    >>> square
    Sum(Product(Variable('x'), Variable('x')), Number(1))
    >>> square.deriv("x").evaluate({"x": 3})
    6
    """

    def __init__(self, left, right):
        "*** YOUR CODE HERE ***"

    def __repr__(self):
        "*** YOUR CODE HERE ***"

    def evaluate(self, env):
        "*** YOUR CODE HERE ***"

    def deriv(self, var):
        "*** YOUR CODE HERE ***"

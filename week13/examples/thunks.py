"""Week 13 example: thunks, or how to delay an expression.

Python evaluates the operands of a call before it applies the function.
A thunk is a function without parameters, lambda: expression. Making it
evaluates nothing; calling it evaluates the expression, each time anew.
With thunks a function can decide which of its operands are evaluated.

Run this file:    python3 thunks.py

Before you run it: the function lazy_and below takes two thunks. How
often does lazy_and(lambda: loud(0), lambda: loud(1)) print a line? And
if_function(False, loud(0), loud(1))? Then compare with the output.
"""


def loud(x):
    """Return x, and print a line that says so.

    >>> loud(3) + 1
    evaluating 3
    4
    """
    print("evaluating", x)
    return x


def if_function(condition, true_result, false_result):
    """Return true_result if condition is true, and false_result otherwise.

    Both results are operands, so both are computed before this body runs.

    >>> if_function(False, loud(0), loud(1))
    evaluating 0
    evaluating 1
    1
    """
    if condition:
        return true_result
    return false_result


def lazy_if(condition, if_true, if_false):
    """Return the value of if_true() if condition is true, and otherwise the
    value of if_false(). The thunk that is not chosen is never called.

    >>> lazy_if(False, lambda: loud(0), lambda: loud(1))
    evaluating 1
    1
    >>> lazy_if(2 > 1, lambda: "yes", lambda: 1 / 0)
    'yes'
    """
    if condition:
        return if_true()
    return if_false()


def lazy_and(a, b):
    """Return the value of a() if it is false, and otherwise the value of
    b(), as the operator `and` does with its two operands.

    >>> lazy_and(lambda: loud(0), lambda: loud(1))
    evaluating 0
    0
    >>> lazy_and(lambda: 5, lambda: 7)
    7
    """
    value = a()
    if not value:
        return value
    return b()


def safe_ratio(a, b):
    """Return a / b, or 0 if b is 0.

    >>> safe_ratio(6, 4)
    1.5
    >>> safe_ratio(6, 0)
    0
    """
    return lazy_if(b != 0, lambda: a / b, lambda: 0)


def power(b, n):
    """Return b to the power n, for an integer n >= 0, by successive squaring.

    A recursive function may use lazy_if in place of an if statement,
    because the recursive calls are delayed.

    >>> power(2, 10)
    1024
    >>> power(3, 5)
    243
    """
    return lazy_if(n == 0,
                   lambda: 1,
                   lambda: lazy_if(n % 2 == 0,
                                   lambda: power(b * b, n // 2),
                                   lambda: b * power(b, n - 1)))


def repeat(action, n):
    """Call the thunk action n times and return the list of the values.

    >>> repeat(lambda: loud(7) * 2, 2)
    evaluating 7
    evaluating 7
    [14, 14]
    """
    return [action() for _ in range(n)]


def lookup(table, key, make_default):
    """Return table[key]. If the key is missing, store make_default() under
    the key first.

    >>> prices = {"tea": 30}
    >>> lookup(prices, "tea", lambda: loud(0))
    30
    >>> lookup(prices, "milk", lambda: loud(25))
    evaluating 25
    25
    >>> prices
    {'tea': 30, 'milk': 25}
    """
    if key not in table:
        table[key] = make_default()
    return table[key]


def adder_later(a, b):
    """Return a thunk for a + b.

    >>> t = adder_later(3, 4)
    >>> t()
    7
    """
    return lambda: a + b


print("An operand is evaluated before the call; a thunk waits")
print("  if_function(False, loud(0), loud(1)):")
print("  ->", if_function(False, loud(0), loud(1)))
print("  lazy_if(False, lambda: loud(0), lambda: loud(1)):")
print("  ->", lazy_if(False, lambda: loud(0), lambda: loud(1)))
print("  lazy_and(lambda: loud(0), lambda: loud(1)):")
print("  ->", lazy_and(lambda: loud(0), lambda: loud(1)))

print()
print("A thunk is evaluated at every call")
later = lambda: loud(6) * 7
print("  made; nothing has been evaluated so far")
print("  first call:", later())
print("  second call:", later())
print("  repeat(later, 3):", repeat(later, 3))

print()
print("A name is looked up when the thunk is called")
rate = 5
interest = lambda: 1000 * rate // 100
print("  with rate 5:", interest())
rate = 8
print("  with rate 8:", interest())

print()
print("Thunks that a loop makes share the names of the loop")
shared = []
for k in range(4):
    shared.append(lambda: k * 10)
print("  made in a loop:", [t() for t in shared])
own = [adder_later(k * 10, 0) for k in range(4)]
print("  made by calls of a function:", [t() for t in own])

print()
print("Functions that choose what to evaluate")
print("  safe_ratio(6, 4), safe_ratio(6, 0):", safe_ratio(6, 4), safe_ratio(6, 0))
print("  power(2, 10) with lazy_if in place of if:", power(2, 10))
scores = {"Ada": 91}
print("  lookup of a key that is there calls no thunk:",
      lookup(scores, "Ada", lambda: loud(0)))
print("  lookup of a missing key:")
print("  ->", lookup(scores, "Bob", lambda: loud(50)), scores)

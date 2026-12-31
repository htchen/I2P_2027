# Week 16 Practice - Problem 10 - Standard (about 15 minutes)
# Check the examples:  python3 -m doctest p10_find_and_fix_a_promise.py

"""
# Find and Fix: A Promise That Works Twice

A promise computes its value when the value is needed for the first
time, and never again (Week 13). `make_promise(compute)` is supposed to
return the promise as a function without parameters. Its first call
returns `compute()`, and every later call returns that same value and
calls nothing.

The version of the lecture has two state variables. Somebody found that
one is enough:

```python
def make_promise(compute):
    value = None

    def force():
        nonlocal value
        if not value:
            value = compute()
        return value

    return force
```

For many functions `compute` this promise is right. For others it does
the work again at every call. Do two things.

1. Bind the name `counterexample` to a function without parameters for
   which the promise is wrong: if the promise of
   `make_promise(counterexample)` is called three times, `counterexample`
   is called more than once. Your function returns the same value at
   every call, and it does nothing else: it prints nothing and changes
   nothing.
2. Write `fixed_make_promise(compute)`, which is right for every function
   `compute`, whatever value it returns.

## Restrictions

- Do not import anything.
"""


counterexample = lambda: 6 * 7


def fixed_make_promise(compute):
    """Return a function without parameters. Its first call returns compute(), and
    every later call returns that same value and calls nothing.

    >>> def loud():
    ...     print("working")
    ...     return 0
    >>> p = fixed_make_promise(loud)
    >>> p()
    working
    0
    >>> p()
    0
    >>> fixed_make_promise(lambda: [1, 2])()
    [1, 2]
    """
    "*** YOUR CODE HERE ***"

"""Week 13 example: promises, or thunks with a memory.

A thunk evaluates its expression at every call. A promise evaluates it at
the first call and returns the same value from then on. It is a function
with local state, as in Week 10: a flag that says whether the value has
been computed, and the value.

Run this file:    python3 promises.py

Before you run it: the demonstration below makes a list of twenty
promises, each for a slow computation, and then asks for the values at
the positions 3, 7, and 3 again. How many of the slow computations run?
"""

work_done = []    # the arguments of the slow computations that have run


def slow_square(x):
    """Return the square of x, and note in work_done that the work was done.

    >>> work_done.clear()
    >>> slow_square(4)
    16
    >>> work_done
    [4]
    """
    work_done.append(x)
    return x * x


def make_promise(compute):
    """Return a function without parameters. Its first call returns
    compute(), and every later call returns that same value.

    >>> work_done.clear()
    >>> p = make_promise(lambda: slow_square(5))
    >>> work_done
    []
    >>> p() + p() + p()
    75
    >>> work_done
    [5]
    """
    done = False
    value = None

    def force():
        nonlocal done, value
        if not done:
            value = compute()
            done = True
        return value

    return force


def forgetful_promise(compute):
    """A promise with a mistake: it has no flag, and takes None for "not
    computed yet". For a computation whose value is None it works again
    at every call.

    >>> shown = forgetful_promise(lambda: print("working"))
    >>> shown()
    working
    >>> shown()
    working
    >>> right = make_promise(lambda: print("working"))
    >>> right()
    working
    >>> right()
    """
    value = None

    def force():
        nonlocal value
        if value is None:
            value = compute()
        return value

    return force


def later_product(p, q):
    """Return a promise for the product of the values of the promises p
    and q. Nothing is forced until the result is.

    >>> work_done.clear()
    >>> a = make_promise(lambda: slow_square(2))
    >>> b = make_promise(lambda: slow_square(3))
    >>> c = later_product(a, b)
    >>> work_done
    []
    >>> c()
    36
    >>> c() + a()
    40
    >>> work_done
    [2, 3]
    """
    return make_promise(lambda: p() * q())


def promise_for(f, x):
    """Return a promise for f(x).

    Each call of this function has a frame of its own, so promises that
    are made in a loop do not share the name x.

    >>> work_done.clear()
    >>> table = [promise_for(slow_square, k) for k in range(5)]
    >>> table[3]()
    9
    >>> work_done
    [3]
    """
    return make_promise(lambda: f(x))


print("A thunk works at every call, a promise once")
work_done.clear()
thunk = lambda: slow_square(12)
promise = make_promise(lambda: slow_square(12))
print("  three calls of the thunk:", thunk(), thunk(), thunk(),
      "| work:", len(work_done))
work_done.clear()
print("  three calls of the promise:", promise(), promise(), promise(),
      "| work:", len(work_done))

print()
print("A table of twenty promises, of which two are needed")
work_done.clear()
squares = [promise_for(slow_square, k) for k in range(20)]
print("  made; computations so far:", work_done)
print("  positions 3, 7, and 3 again:", squares[3](), squares[7](), squares[3]())
print("  computations that ran:", work_done)

print()
print("Promises made of promises")
work_done.clear()
width = make_promise(lambda: slow_square(3))
height = make_promise(lambda: slow_square(4))
area = later_product(width, height)
volume = later_product(area, make_promise(lambda: slow_square(2)))
print("  made a promise for an area and one for a volume; work so far:", work_done)
print("  the volume:", volume(), "| work:", work_done)
print("  the area, which the volume has forced already:", area(), "| work:", work_done)

print()
print("Why a promise needs a flag")
calls = []
forgetful = forgetful_promise(lambda: calls.append("called"))
forgetful()
forgetful()
forgetful()
print("  a promise without a flag, for a value that is None, worked",
      len(calls), "times")
calls.clear()
careful = make_promise(lambda: calls.append("called"))
careful()
careful()
careful()
print("  a promise with a flag worked", len(calls), "time")

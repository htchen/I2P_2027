"""Week 15 example: environments, printed by a program.

An environment is a chain of frames: the frame in which an expression is
evaluated, the parent of that frame, and so on up to the global frame.
Since Week 5 you have drawn such chains by hand. Here the frames are
objects of the interpreter, so a program can walk along the chain and
print it.

The file adds one special form to the small Lisp, (here). A special form
receives the environment in which it is evaluated, and (here) prints it.
Put it into the body of a function, and you see the frames of a call
while the call is running.

Run this file:    python3 frames.py

Before you run it: (fact 3) calls (fact 2), which calls (fact 1), which
calls (fact 0). When the body of (fact 0) is evaluated, how many frames
has its environment: five, or two?
"""

from lisp import Frame, Function, SPECIAL_FORMS, global_frame, repl, run, to_lisp


def chain(env):
    """Return the list of the frames of the environment env, from env upwards.

    >>> g = Frame(None)
    >>> f1 = Frame(g)
    >>> f1.define("x", 4)
    >>> f2 = Frame(f1)
    >>> f2.define("y", 5)
    >>> chain(f2)
    [<frame y=5>, <frame x=4>, <global frame>]
    >>> chain(g)
    [<global frame>]
    """
    frames = []
    frame = env
    while frame is not None:
        frames.append(frame)
        frame = frame.parent
    return frames


def describe(frame):
    """Return a short description of one frame: its names and their values.

    A function is shown as <function>, so that the line stays short.

    >>> g = Frame(None)
    >>> f1 = Frame(g)
    >>> f1.define("n", 3)
    >>> f1.define("double", Function(("x",), ("+", "x", "x"), f1))
    >>> describe(f1), describe(g)
    ('[n=3, double=<function>]', 'global')
    """
    if frame.parent is None:
        return "global"
    parts = []
    for name in frame.bindings:
        value = frame.bindings[name]
        if isinstance(value, Function):
            parts.append(name + "=<function>")
        else:
            parts.append(name + "=" + to_lisp(value))
    return "[" + ", ".join(parts) + "]"


def arrows(env):
    """Return the chain of env as one line, each frame pointing to its parent.

    >>> g = Frame(None)
    >>> f1 = Frame(g)
    >>> f1.define("n", 3)
    >>> f2 = Frame(f1)
    >>> f2.define("k", 4)
    >>> arrows(f2)
    '[k=4] -> [n=3] -> global'
    """
    return " -> ".join([describe(frame) for frame in chain(env)])


def in_sight(env):
    """Return a dictionary of the names that env can see below the global frame.

    A name that is bound in two frames is seen once, with the value of the
    frame that comes first in the chain: that binding hides the other one.

    >>> g = Frame(None)
    >>> f1 = Frame(g)
    >>> f1.define("x", 4)
    >>> f1.define("y", 1)
    >>> f2 = Frame(f1)
    >>> f2.define("x", 5)
    >>> in_sight(f2)
    {'x': 5, 'y': 1}
    """
    seen = {}
    for frame in chain(env)[:-1]:
        for name in frame.bindings:
            if name not in seen:
                seen[name] = frame.bindings[name]
    return seen


def eval_here(e, env):
    """Evaluate (here): print the chain of the environment, and return its length."""
    print("    here:", arrows(env))
    return len(chain(env))


SPECIAL_FORMS["here"] = eval_here


FACT = """
(define (fact n)
  (if (= n 0)
      (begin (here) 1)
      (* n (fact (- n 1)))))
"""

ADDER = """
(define (make-adder n)
  (lambda (k) (begin (here) (+ n k))))
(define add3 (make-adder 3))
"""

LOCAL = """
(define (hypot2 a b)
  (begin (define (square x) (begin (here) (* x x)))
         (+ (square a) (square b))))
"""

print("1. Three frames, made by hand")
g = global_frame()
g.define("x", 3)
f1 = Frame(g)
f1.define("x", 4)
f1.define("y", 1)
f2 = Frame(f1)
f2.define("y", 5)
print("    chain of f2:", arrows(f2))
print("    f2 sees x =", f2.lookup("x"), "and y =", f2.lookup("y"))
print("    f1 sees x =", f1.lookup("x"), "and y =", f1.lookup("y"))
print("    g  sees x =", g.lookup("x"))
print("    names in sight of f2:", in_sight(f2))

print()
print("2. The frames of a recursive call")
env = global_frame()
run(FACT, env)
repl(["(fact 3)"], env)
print("    The frame of (fact 0) hangs under the global frame, where fact was")
print("    defined. The frames of the calls that wait are not in its chain.")

print()
print("3. The frames of a function that a function returned")
env = global_frame()
run(ADDER, env)
repl(["(add3 4)", "(here)"], env)
print("    add3 was made in the frame of (make-adder 3), and that frame is")
print("    still there: it is the env of the function.")
print("    add3.env is", env.lookup("add3").env)

print()
print("4. A local definition")
env = global_frame()
run(LOCAL, env)
repl(["(hypot2 3 4)"], env)
print("    Is square a name of the global frame?", "square" in env.bindings)

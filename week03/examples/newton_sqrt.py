"""Week 3 example: square roots by Newton's method (SICP section 1.1.7).

The loop in sqrt reads like the method itself: while the guess is not good
enough, improve the guess. Improving and judging are separate functions.

Run the demonstration:      python3 newton_sqrt.py
Run the docstring examples: python3 -m doctest -v newton_sqrt.py

Change the tolerance 0.001 in good_enough and run the file again. Which
results change, and which do not?
"""


def average(x, y):
    """Return the number halfway between x and y.

    >>> average(1, 2)
    1.5
    """
    return (x + y) / 2


def improve(guess, x):
    """Return a better approximation of the square root of x than guess.

    >>> improve(1.0, 2)
    1.5
    >>> improve(1.5, 2)
    1.4166666666666665
    """
    return average(guess, x / guess)


def good_enough(guess, x):
    """Return whether the square of guess is within 0.001 of x.

    >>> good_enough(1.5, 2)
    False
    >>> good_enough(1.4142, 2)
    True
    """
    return abs(guess * guess - x) < 0.001


def sqrt(x):
    """Return an approximation of the square root of the positive number x.

    >>> sqrt(9)
    3.00009155413138
    >>> sqrt(2)
    1.4142156862745097
    """
    guess = 1.0
    while not good_enough(guess, x):
        guess = improve(guess, x)
    return guess


def sqrt_steps(x):
    """Return the number of times sqrt improves its guess for x.

    >>> sqrt_steps(2)
    3
    >>> sqrt_steps(1000000)
    14
    """
    guess = 1.0
    steps = 0
    while not good_enough(guess, x):
        guess = improve(guess, x)
        steps += 1
    return steps


def show_guesses(x):
    """Print every guess that sqrt makes for x.

    >>> show_guesses(2)
      guess 0 : 1.0
      guess 1 : 1.5
      guess 2 : 1.4166666666666665
      guess 3 : 1.4142156862745097
    """
    guess = 1.0
    steps = 0
    while not good_enough(guess, x):
        print("  guess", steps, ":", guess)
        guess = improve(guess, x)
        steps += 1
    print("  guess", steps, ":", guess)


print("The guesses for the square root of 2")
show_guesses(2)

print()
print("The guesses for the square root of 144")
show_guesses(144)

print()
print("Results")
print("  sqrt(9)                   =", sqrt(9))
print("  sqrt(100 + 37)            =", sqrt(100 + 37))
print("  sqrt(sqrt(2) + sqrt(3))   =", sqrt(sqrt(2) + sqrt(3)))
print("  sqrt(1000) * sqrt(1000)   =", sqrt(1000) * sqrt(1000))

print()
print("Number of improvements")
print("  sqrt_steps(2)       =", sqrt_steps(2))
print("  sqrt_steps(100)     =", sqrt_steps(100))
print("  sqrt_steps(1000000) =", sqrt_steps(1000000))

print()
print("The test is too weak for small numbers: the square root of 0.0001 is 0.01")
print("  sqrt(0.0001)        =", sqrt(0.0001))
print("  its square          =", sqrt(0.0001) * sqrt(0.0001))

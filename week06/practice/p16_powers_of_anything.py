# Week 6 Practice - Problem 16 - Challenging (about 30 minutes)
# Check the examples:  python3 -m doctest p16_powers_of_anything.py

"""
# Powers of Anything

Week 4 computed `b` to the power `n` with about log2(`n`) multiplications,
by successive squaring. The method needs two things of the values that it
multiplies: a way to multiply two of them, and a value that plays the role
of 1. So it works for every kind of data that has those two things.

**Part 1.** Write `power(x, n, mul, one)`. It returns `x` multiplied by
itself until there are `n` factors: `x` for `n` = 1, `mul(x, x)` for
`n` = 2, and so on. `n` is a non-negative integer. `mul` is a function of
two arguments. You may assume that it is associative: `mul(mul(a, b), c)`
equals `mul(a, mul(b, c))`. `one` is the value for which `mul(one, a)` and
`mul(a, one)` equal `a`; it is the result for `n` = 0.

`power` must be fast. For an `n` with `k` binary digits it may call `mul` at
most 2 * `k` times; 1000000 has 20 binary digits. The hidden tests count
the calls.

**Part 2.** A 2-by-2 matrix has four numbers in two rows. Define a data type
for it: `make_matrix(a, b, c, d)` returns the matrix with the first row `a`,
`b` and the second row `c`, `d`, and the selectors `top_left`, `top_right`,
`bottom_left`, and `bottom_right` return the four numbers.

`mul_matrix(p, q)` returns the product of two matrices. If `p` has the rows
`a`, `b` and `c`, `d`, and `q` has the rows `e`, `f` and `g`, `h`, then the
product has the rows

- `a * e + b * g`, `a * f + b * h`
- `c * e + d * g`, `c * f + d * h`

**Part 3.** The matrix with the rows 1, 1 and 1, 0, multiplied by itself
until there are `n` factors, has the rows F(`n` + 1), F(`n`) and F(`n`),
F(`n` - 1), where F(`n`) is the `n`-th Fibonacci number: F(0) = 0,
F(1) = 1, F(2) = 1, F(3) = 2. Write `fib(n)` with `power` and the matrix
type. It returns F(`n`) for an integer `n` >= 0.

`mul_matrix` and `fib` must work above the abstraction barrier: some of the
hidden tests replace the constructor and the four selectors by another
representation.

## Restrictions

- Respect the abstraction barrier: only `make_matrix`, `top_left`,
  `top_right`, `bottom_left`, and `bottom_right` may use `pair`, `first`, or
  `rest`.
- Your solution must use `power`.
"""


from sicp import pair, first, rest


def power(x, n, mul, one):
    """Return the product of n factors x under mul; one is the product of no factors.

    >>> power(2, 10, lambda a, b: a * b, 1)
    1024
    >>> power(7, 0, lambda a, b: a * b, 1)
    1
    >>> power(5, 3, lambda a, b: a + b, 0)
    15
    """
    "*** YOUR CODE HERE ***"


def make_matrix(a, b, c, d):
    """Return the 2-by-2 matrix with the first row a, b and the second row c, d.

    >>> m = make_matrix(1, 2, 3, 4)
    >>> top_right(m)
    2
    >>> bottom_left(m)
    3
    """
    "*** YOUR CODE HERE ***"


def top_left(m):
    """Return the first number of the first row of the matrix m."""
    "*** YOUR CODE HERE ***"


def top_right(m):
    """Return the second number of the first row of the matrix m."""
    "*** YOUR CODE HERE ***"


def bottom_left(m):
    """Return the first number of the second row of the matrix m."""
    "*** YOUR CODE HERE ***"


def bottom_right(m):
    """Return the second number of the second row of the matrix m."""
    "*** YOUR CODE HERE ***"


def mul_matrix(p, q):
    """Return the product of the 2-by-2 matrices p and q.

    >>> product = mul_matrix(make_matrix(1, 2, 3, 4), make_matrix(5, 6, 7, 8))
    >>> top_left(product)
    19
    >>> bottom_right(product)
    50
    """
    "*** YOUR CODE HERE ***"


def fib(n):
    """Return the n-th Fibonacci number, for an integer n >= 0.

    >>> fib(10)
    55
    >>> fib(0)
    0
    >>> fib(90)
    2880067194370816120
    """
    "*** YOUR CODE HERE ***"

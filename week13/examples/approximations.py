"""Week 13 example: a computation as a stream of approximations.

A loop that improves a guess keeps one state and decides itself when to
stop. A stream holds the whole series of guesses as one value, and the
user of the stream decides how many of them are computed. A function can
then take a stream of approximations and return a better stream.

The second half of the file follows SICP section 3.5.3: the series
4 - 4/3 + 4/5 - 4/7 + ... adds up to pi, but slowly. A transformation
that Euler found makes a stream of partial sums come closer much faster,
and it can be applied to its own result.

Run this file:    python3 approximations.py

Before you run it: how many terms of the series does it take to get
3.14, the first two decimals of pi? Guess, then look at the table.
"""

from sicp import stream, stream_first, stream_rest, empty_stream


def take(s, n):
    """Return the list of the first n items of the stream s, or of all its
    items if it has fewer than n."""
    items = []
    while n > 0 and s is not empty_stream:
        items.append(stream_first(s))
        n = n - 1
        if n > 0:
            s = stream_rest(s)
    return items


def stream_ref(s, n):
    """Return the item at position n of the stream s (the first has
    position 0)."""
    while n > 0:
        s = stream_rest(s)
        n = n - 1
    return stream_first(s)


def stream_map(f, s):
    """Return the stream of f(x) for the items x of the stream s."""
    if s is empty_stream:
        return empty_stream
    return stream(f(stream_first(s)), lambda: stream_map(f, stream_rest(s)))


def sqrt_stream(x):
    """Return the stream of better and better approximations of the square
    root of x, beginning with 1.0.

    >>> take(sqrt_stream(2), 4)
    [1.0, 1.5, 1.4166666666666665, 1.4142156862745097]
    """
    def improve(guess):
        return (guess + x / guess) / 2
    guesses = stream(1.0, lambda: stream_map(improve, guesses))
    return guesses


def cube_root_stream(x):
    """Return the stream of better and better approximations of the cube
    root of x, by Newton's method, beginning with 1.0.

    >>> round(stream_ref(cube_root_stream(27), 10), 9)
    3.0
    """
    def improve(guess):
        return (x / (guess * guess) + 2 * guess) / 3
    guesses = stream(1.0, lambda: stream_map(improve, guesses))
    return guesses


def stream_limit(s, tolerance):
    """Return the first item of the stream s that differs from the item
    before it by less than tolerance.

    >>> stream_limit(sqrt_stream(2), 0.001)
    1.4142135623746899
    """
    before = stream_first(s)
    s = stream_rest(s)
    while abs(stream_first(s) - before) >= tolerance:
        before = stream_first(s)
        s = stream_rest(s)
    return stream_first(s)


def steps_to_limit(s, tolerance):
    """Return the position of the item that stream_limit(s, tolerance)
    returns.

    >>> steps_to_limit(sqrt_stream(2), 0.001)
    4
    """
    position = 1
    before = stream_first(s)
    s = stream_rest(s)
    while abs(stream_first(s) - before) >= tolerance:
        before = stream_first(s)
        s = stream_rest(s)
        position = position + 1
    return position


def pi_sums(total, n, sign):
    """Return the stream of the sums total, total + sign * 4 / n,
    total + sign * 4 / n - sign * 4 / (n + 2), and so on: each item adds one
    more term of the series 4 - 4/3 + 4/5 - 4/7 + ...

    >>> take(pi_sums(4.0, 3, -1), 3)
    [4.0, 2.666666666666667, 3.466666666666667]
    """
    return stream(total, lambda: pi_sums(total + sign * 4 / n, n + 2, -sign))


def euler_transform(s):
    """Return a stream that comes closer to the limit of the stream s
    faster than s does, if s is a series of partial sums with terms of
    alternating signs. Each item is computed from three neighbours in s.
    """
    s0 = stream_ref(s, 0)
    s1 = stream_ref(s, 1)
    s2 = stream_ref(s, 2)
    return stream(s2 - (s2 - s1) ** 2 / (s0 - 2 * s1 + s2),
                  lambda: euler_transform(stream_rest(s)))


def make_tableau(transform, s):
    """Return the stream of streams s, transform(s), transform(transform(s)),
    ..."""
    return stream(s, lambda: make_tableau(transform, transform(s)))


def accelerated_sequence(transform, s):
    """Return the stream of the first items of the streams of the tableau."""
    return stream_map(stream_first, make_tableau(transform, s))


pi_stream = pi_sums(4.0, 3, -1)


print("The square root of 2 as a stream of guesses")
for guess in take(sqrt_stream(2), 6):
    print("   ", guess)
print("  the user decides when to stop:")
for tolerance in [0.1, 0.001, 0.000000001]:
    print("    tolerance", tolerance, "->", stream_limit(sqrt_stream(2), tolerance),
          "at position", steps_to_limit(sqrt_stream(2), tolerance))
print("  the cube root of 27, to nine decimals:",
      stream_limit(cube_root_stream(27), 0.000000001))

print()
print("pi from 4 - 4/3 + 4/5 - 4/7 + ..., three ways")
plain = take(pi_stream, 8)
once = take(euler_transform(pi_stream), 8)
tableau = take(accelerated_sequence(euler_transform, pi_stream), 8)
print("   item  partial sums         transformed once     transformed again and again")
for k in range(8):
    print(f"  {k + 1:5d}  {plain[k]:<19.15f}  {once[k]:<19.15f}  {tableau[k]:.15f}")
print("  pi is 3.141592653589793...")
print("  The last number of the third column was computed from the first 15")
print("  partial sums. The 15th partial sum itself:", stream_ref(pi_stream, 14))
print("  the item at position 1000 of the partial sums:", stream_ref(pi_stream, 1000))

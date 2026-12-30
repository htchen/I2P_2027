# Week 3 Practice - Problem 10 - Standard (about 12 minutes)
# Check the examples:  python3 -m doctest p10_find_and_fix_primality_test.py

"""
# Find and Fix: Primality Test

This function is supposed to return whether `n` is a prime number, but it has
a bug:

```python
def is_prime(n):
    if n < 2:
        return False
    d = 2
    while d * d < n:
        if n % d == 0:
            return False
        d = d + 1
    return True
```

Do two things.

1. Bind the name `counterexample` to an integer from 0 to 1000 for which
   `is_prime` returns the wrong answer. For most arguments the buggy function
   is right, so choose with care.
2. Write `fixed_is_prime(n)`, which returns the correct answer for every
   non-negative integer `n`. Keep the idea of the loop. A prime with twelve
   digits must still be recognised well within the time limit, so the repaired
   loop must also stop at the square root of `n`.

## Restrictions

- Do not use recursion; no function may call itself.
- Do not import anything.
"""


counterexample = 0


def fixed_is_prime(n):
    """Return whether the non-negative integer n is a prime number.

    >>> fixed_is_prime(2)
    True
    >>> fixed_is_prime(15)
    False
    >>> fixed_is_prime(97)
    True
    >>> fixed_is_prime(1)
    False
    """
    "*** YOUR CODE HERE ***"

# Week 8 Practice - Problem 10 - Standard (about 15 minutes)
# Check the examples:  python3 -m doctest p10_find_and_fix_the_fewest_coins.py

"""
# Find and Fix: The Fewest Coins

`fewest_coins(amount, coins)` is supposed to return the smallest number of
coins that pay `amount` exactly. `amount` is a non-negative integer.
`coins` is a tuple with the kinds of coins: different positive integers in
decreasing order, the last of which is 1, so that every amount can be
paid. There are as many coins of each kind as are needed.

```python
def fewest_coins(amount, coins):
    if amount == 0:
        return 0
    if coins[0] > amount:
        return fewest_coins(amount, coins[1:])
    return 1 + fewest_coins(amount - coins[0], coins)
```

The function always takes the largest coin that fits. With the coins
`(50, 10, 5, 1)` that gives the right answer for every amount, but with
other kinds of coins it does not. Do two things.

1. Bind the name `counterexample` to a tuple `(amount, coins)` for which
   `fewest_coins` returns the wrong answer. `amount` is at most 100, and
   `coins` has at most 5 kinds and follows the rules above.
2. Write `fixed_fewest_coins(amount, coins)`, which returns the correct
   answer for every amount and every tuple of coins that follows the rules.

A recursion that counts adds the results of its cases. A recursion that
looks for the best possibility takes the smallest of them, or the largest.

The hidden tests use amounts up to 20, and amounts up to 100 with coins of
which only the 1 is smaller than 20.

## Restrictions

- Your solution must be recursive.
"""


counterexample = (30, (25, 10, 5, 1))


def fixed_fewest_coins(amount, coins):
    """Return the smallest number of coins of the given kinds that pay amount.

    >>> fixed_fewest_coins(30, (25, 10, 5, 1))
    2
    >>> fixed_fewest_coins(7, (5, 2, 1))
    2
    >>> fixed_fewest_coins(0, (5, 1))
    0
    """
    "*** YOUR CODE HERE ***"

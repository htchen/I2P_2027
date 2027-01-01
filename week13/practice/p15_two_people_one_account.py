# Week 13 Practice - Problem 15 - Intermediate (about 25 minutes)
# Check the examples:  python3 -m doctest p15_two_people_one_account.py

"""
# Two People, One Account

Two people share a bank account, and each of them does something with it.
What a person does is not one step. A withdrawal reads the balance, and
later it writes the new balance, and a step of the other person may come
in between. The lecture found six orders for the steps of two
withdrawals, and only two of them ended with the right balance. Write the
program that tries every order, for any two activities.

An activity is given as a function that takes an account and returns the
steps of the activity on that account: a list of functions without
parameters. The steps of one activity are called in the order of the
list, and each step is called once. Making the steps changes nothing. The
account changes only when a step is called. The class `Account` and the
function `withdrawal` of the lecture are given.

- `orders(m, n)` returns the list of all strings that consist of `m`
  letters `"a"` and `n` letters `"b"`, in alphabetical order. Such a
  string is one order for the steps of two activities with `m` and with
  `n` steps: each `"a"` stands for the next step of the first activity,
  and each `"b"` for the next step of the second.
- `run(order, a_steps, b_steps)` calls the steps of the two lists in the
  order that the string `order` gives. It returns `None`.
- `outcomes(start, make_a, make_b)` tries every order of the steps of two
  activities. For each order it makes a new account with the balance
  `start`, gets the steps of both activities for this account with
  `make_a(account)` and `make_b(account)`, and runs them in that order.
  It returns a dictionary. Its keys are the balances that the account can
  have at the end, and the value of a key is the number of orders that
  end with this balance.

An activity has the same number of steps for every account. It may have
no steps at all, or more than two.

## Restrictions

- Do not import anything.
"""


class Account:
    """A bank account: an object with a balance that changes."""

    def __init__(self, balance):
        self.balance = balance

    def withdraw(self, amount):
        self.balance = self.balance - amount
        return self.balance


def withdrawal(account, amount):
    """Return the two steps of a withdrawal as a list of two functions
    without parameters. The first reads the balance of the account, and
    the second writes the new balance."""
    seen = 0

    def read():
        nonlocal seen
        seen = account.balance

    def write():
        account.balance = seen - amount

    return [read, write]


def orders(m, n):
    """Return the list of all strings of m letters "a" and n letters "b", in
    alphabetical order.

    >>> orders(1, 2)
    ['abb', 'bab', 'bba']
    >>> orders(2, 2)
    ['aabb', 'abab', 'abba', 'baab', 'baba', 'bbaa']
    >>> orders(0, 0)
    ['']
    """
    "*** YOUR CODE HERE ***"


def run(order, a_steps, b_steps):
    """Call the steps of the lists a_steps and b_steps in the order that the
    string order gives: each "a" calls the next step of a_steps, and each
    "b" the next step of b_steps.

    >>> account = Account(100)
    >>> run("abab", withdrawal(account, 10), withdrawal(account, 25))
    >>> account.balance
    75
    >>> account = Account(100)
    >>> run("bbaa", withdrawal(account, 10), withdrawal(account, 25))
    >>> account.balance
    65
    """
    "*** YOUR CODE HERE ***"


def outcomes(start, make_a, make_b):
    """Return a dictionary of the balances that an account with the balance
    start can have after the two activities, with the number of orders of
    their steps that end with each balance.

    >>> def peter(account):
    ...     return withdrawal(account, 10)
    >>> def paul(account):
    ...     return withdrawal(account, 25)
    >>> outcomes(100, peter, paul) == {65: 2, 75: 2, 90: 2}
    True
    >>> outcomes(100, peter, peter) == {80: 2, 90: 4}
    True
    """
    "*** YOUR CODE HERE ***"

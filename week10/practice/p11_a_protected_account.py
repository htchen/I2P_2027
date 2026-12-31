# Week 10 Practice - Problem 11 - Intermediate (about 20 minutes)
# Check the examples:  python3 -m doctest p11_a_protected_account.py

"""
# A Protected Account

`make_account` of the lecture returns two functions, `deposit` and
`withdraw`, that share one balance. Whoever holds the two functions can use
the account. This problem protects the account with a password.

Write `make_protected(balance, password)`. It returns the two functions
`deposit` and `withdraw`, in that order. Each of them takes two arguments:
an amount and a password, which is a string. A call follows these rules, in
this order.

1. If the account is locked, the call returns the string
   `"Account locked"`, and nothing else happens.
2. If the password of the call is not the password of the account, the
   call returns `"Wrong password"`, and the balance stays as it is. When
   this is the third call in a row with a wrong password, the account is
   locked from then on, for ever. The calls of both functions count
   together.
3. Otherwise the password is right, and the row of wrong passwords is
   over: the count begins again at zero. `deposit` adds the amount to the
   balance and returns the new balance. `withdraw` returns
   `"Insufficient funds"` if the amount is greater than the balance;
   otherwise it subtracts the amount and returns the new balance.

Every account has a balance, a password, and a count of its own.
"""


def make_protected(balance, password):
    """Return the functions deposit and withdraw of an account that is
    protected by a password.

    >>> deposit, withdraw = make_protected(100, "sesame")
    >>> withdraw(30, "sesame")
    70
    >>> deposit(50, "open")
    'Wrong password'
    >>> withdraw(500, "sesame")
    'Insufficient funds'
    >>> [withdraw(10, word) for word in ["a", "b", "sesame"]]
    ['Wrong password', 'Wrong password', 60]
    >>> [deposit(1, word) for word in ["c", "d", "e"]]
    ['Wrong password', 'Wrong password', 'Wrong password']
    >>> deposit(1, "sesame")
    'Account locked'
    """
    "*** YOUR CODE HERE ***"

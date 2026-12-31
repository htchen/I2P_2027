# Week 11 Practice - Problem 5 - Fundamental (about 8 minutes)
# Check the examples:  python3 -m doctest p05_fix_the_team.py

"""
# Fix the Team

The class `Team` is meant to work as follows.

- `Team(name)` makes a team with that name and with no members. The
  attribute `name` holds the name, and the attribute `members` holds a
  list of the members, in the order in which they joined.
- `team.add(member)` adds a member to the team, unless the team has that
  member already.
- `team.size()` returns the number of members.

Every team has a list of members of its own, from the moment that it is
made: adding a member to one team must not change another team.

The class below has three mistakes. Find them and correct them. Change as
little as you can.
"""


class Team:
    """A team with a name and a list of members.

    >>> red = Team("Red")
    >>> blue = Team("Blue")
    >>> red.add("Ana")
    >>> red.add("Bo")
    >>> red.add("Ana")
    >>> red.members
    ['Ana', 'Bo']
    >>> red.size(), blue.size()
    (2, 0)
    >>> blue.members
    []
    >>> red.name, blue.name
    ('Red', 'Blue')
    """
    members = []

    def __init__(self, name):
        name = name

    def add(self, member):
        """Add a member, unless the team has that member already."""
        if member not in self.members:
            self.members.append(member)

    def size(self):
        """Return the number of members."""
        return len(members)

# Week 13 Practice - Problem 20 - Intermediate (about 25 minutes)
# Check the examples:  python3 -m doctest p20_read_and_extend_the_agenda.py

"""
# Read and Extend: The Agenda

The program below is a calendar without end. A day has a date and a
weekday, and `days_from` returns the stream of all the days from one day
on. An event is a name with a test, which says on which days the event
takes place, and the last part of the program answers questions about
events.

Read the program. Then add one function to it, `agenda(events, days)`,
which belongs to the questions about events. `events` is a list of events,
and `days` is a stream of days. The result is a stream of texts: one line
for each day of `days` on which one or more of the events take place, in
the order of `days`. A line is the day in full as `in_full` returns it,
then a colon and a space, and then the names of the events that take place
on that day, in the order of `events` and with a comma and a space between
two names: `Monday 1 March 2027: bins, rent`.

- `events` may be the empty list. `days` is any stream of days: it may
  have an end or not, it may leave days out, and it may be `empty_stream`.
  If no day of `days` has an event, the result is `empty_stream`. In a
  test with a stream without end, one of the events takes place again and
  again, so every search for the next line comes to an end.
- `agenda` looks no further than it must. The call itself computes the
  days of `days` up to the day of the first line, and not one day more. In
  the same way, when line `n` of the result has been computed, no day
  behind the day of line `n` has been computed.
- Write `agenda` with the given functions, and do not change them. The
  parts of a day and of an event are read with the given functions, not
  with an index. The hidden tests use the given functions together with
  `agenda`, and some of them replace `make_day`, `year`, `month`,
  `day_of_month`, `weekday`, `make_event`, `name_of`, and `test_of` by
  another representation of a day and of an event.

## Restrictions

- Do not use indexing or slicing.
"""


from sicp import stream, stream_first, stream_rest, empty_stream


# Functions of the lecture.

def take(s, n):
    """Return the list of the first n items of the stream s, or of all its
    items if it has fewer than n. (Given.)"""
    items = []
    while n > 0 and s is not empty_stream:
        items.append(stream_first(s))
        n = n - 1
        if n > 0:
            s = stream_rest(s)
    return items


def stream_map(f, s):
    """Return the stream of f(x) for the items x of the stream s. (Given.)"""
    if s is empty_stream:
        return empty_stream
    return stream(f(stream_first(s)), lambda: stream_map(f, stream_rest(s)))


def stream_filter(keep, s):
    """Return the stream of the items x of the stream s for which keep(x)
    is true. (Given.)"""
    while s is not empty_stream and not keep(stream_first(s)):
        s = stream_rest(s)
    if s is empty_stream:
        return empty_stream
    return stream(stream_first(s), lambda: stream_filter(keep, stream_rest(s)))


# A day: a year, a month, a day of the month, and a weekday.

WEEKDAYS = ("Monday", "Tuesday", "Wednesday", "Thursday", "Friday", "Saturday",
            "Sunday")
MONTHS = ("January", "February", "March", "April", "May", "June", "July",
          "August", "September", "October", "November", "December")


def make_day(y, m, d, w):
    """Return the day d of the month m of the year y. It is the weekday with
    the number w: 0 is a Monday, and 6 is a Sunday. (Given.)"""
    return (y, m, d, w)


def year(day):
    """Return the year of the day. (Given.)"""
    return day[0]


def month(day):
    """Return the month of the day, a number from 1 to 12. (Given.)"""
    return day[1]


def day_of_month(day):
    """Return the number of the day in its month, from 1 to 31. (Given.)"""
    return day[2]


def weekday(day):
    """Return the number of the weekday of the day, from 0 to 6. (Given.)"""
    return day[3]


def date(day):
    """Return a tuple of the year, the month, and the day of the month.
    (Given.)"""
    return (year(day), month(day), day_of_month(day))


def in_full(day):
    """Return the day in full as a text, such as 'Friday 1 January 2027'.
    (Given.)"""
    name, m = WEEKDAYS[weekday(day)], MONTHS[month(day) - 1]
    return f"{name} {day_of_month(day)} {m} {year(day)}"


# The calendar.

def is_leap(y):
    """Return whether the year y is a leap year. (Given.)"""
    return y % 4 == 0 and (y % 100 != 0 or y % 400 == 0)


def days_in(y, m):
    """Return the number of days of the month m of the year y. (Given.)"""
    if m == 2:
        return 29 if is_leap(y) else 28
    if m in (4, 6, 9, 11):
        return 30
    return 31


def day_after(day):
    """Return the day that follows the day. (Given.)"""
    y, m, d = year(day), month(day), day_of_month(day) + 1
    if d > days_in(y, m):
        m, d = m + 1, 1
    if m > 12:
        y, m = y + 1, 1
    return make_day(y, m, d, (weekday(day) + 1) % 7)


def days_from(day):
    """Return the stream of the day, the day after it, and so on, without
    end. (Given.)"""
    return stream(day, lambda: days_from(day_after(day)))


def day_of(y, m, d):
    """Return the day d of the month m of the year y, which is 2027 or a
    later year. The calendar begins with Friday 1 January 2027. (Given.)"""
    s = days_from(make_day(2027, 1, 1, 4))
    while date(stream_first(s)) != (y, m, d):
        s = stream_rest(s)
    return stream_first(s)


# An event: a name, and a test that says on which days the event takes place.

def make_event(name, test):
    """Return the event with this name that takes place on every day for
    which test(day) is true. (Given.)"""
    return (name, test)


def name_of(event):
    """Return the name of the event, a string. (Given.)"""
    return event[0]


def test_of(event):
    """Return the test of the event, a function of one day. (Given.)"""
    return event[1]


# Tests for events. Each of these functions returns a test.

def on_weekday(w):
    """Return the test for the days that are the weekday with the number w.
    (Given.)"""
    return lambda day: weekday(day) == w


def on_day(d):
    """Return the test for the days that are day d of their month. (Given.)"""
    return lambda day: day_of_month(day) == d


def on_last_day():
    """Return the test for the last day of every month. (Given.)"""
    return lambda day: day_of_month(day) == days_in(year(day), month(day))


def both(test, other):
    """Return the test for the days that pass the two tests. (Given.)"""
    return lambda day: test(day) and other(day)


# Questions about events.

def occurrences(event, days):
    """Return the stream of the days of the stream days on which the event
    takes place. (Given.)"""
    return stream_filter(test_of(event), days)


def next_time(event, day):
    """Return the first day after the day on which the event takes place.
    (Given.)"""
    return stream_first(occurrences(event, days_from(day_after(day))))


def agenda(events, days):
    """Return the stream of the lines for the days of the stream days on
    which one or more of the events of the list events take place.

    >>> bins = make_event("bins", on_weekday(0))
    >>> rent = make_event("rent", on_day(1))
    >>> in_full(next_time(rent, day_of(2027, 2, 26)))
    'Monday 1 March 2027'
    >>> lines = agenda([bins, rent], days_from(day_of(2027, 2, 26)))
    >>> for line in take(lines, 4):
    ...     print(line)
    Monday 1 March 2027: bins, rent
    Monday 8 March 2027: bins
    Monday 15 March 2027: bins
    Monday 22 March 2027: bins
    >>> agenda([rent], empty_stream)
    empty_stream
    """
    "*** YOUR CODE HERE ***"

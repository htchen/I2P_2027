# Week 16 Practice - Problem 9 - Standard (about 15 minutes)
# Check the examples:  python3 -m doctest p09_fill_in_the_template.py

"""
# Fill in the Template

A *template* is a text with gaps. A gap is a name in braces:

```text
Dear {name}, your train leaves at {time} from platform {platform}.
```

Write `fill(template, values)`. `values` is a dictionary. The function
returns the text of the template in which every gap is replaced by
`str(values[name])`, where `name` is the text between the two braces.
Everything outside the gaps stays as it is.

The template is a small language, and `fill` is its interpreter. Its
rules:

- The template is read once, from left to right. What has been filled in
  is not read again: a value may contain braces, and they are kept as
  they are.
- The name of a gap is everything between its braces, spaces included.
- A name that is no key of the dictionary is a mistake of the caller.
  The `KeyError` of the dictionary is the right exception for it: do not
  handle it.
- The braces must match. A `{` inside a gap, a `}` outside a gap, and a
  gap that is still open at the end of the text are mistakes of the
  template. For each of them, raise a `ValueError` with the message
  `"braces do not match"`.

No template of the tests has mistakes of both kinds. The dictionary is
not changed.

## Restrictions

- Do not import anything.
"""


def fill(template, values):
    """Return the text of the template with every gap {name} filled in.

    >>> fill("Dear {name}, you owe {amount} dollars.", {"name": "Ada", "amount": 5})
    'Dear Ada, you owe 5 dollars.'
    >>> fill("{x} + {x} = {sum}", {"x": 2, "sum": 4})
    '2 + 2 = 4'
    >>> fill("no gaps here", {})
    'no gaps here'
    >>> fill("{a}", {"a": "{b}", "b": "never"})
    '{b}'
    >>> fill("{a", {"a": 1})
    Traceback (most recent call last):
      ...
    ValueError: braces do not match
    """
    "*** YOUR CODE HERE ***"

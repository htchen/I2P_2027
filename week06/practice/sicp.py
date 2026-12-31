"""sicp.py: the small library of this course.

The lectures explain every name of this module before they use it. To use
the module, keep this file in the folder of your program and import the
names that you need:

    from sicp import pair, first, rest

Pairs (Week 6)
    pair(a, b)    make a pair whose first part is a and whose rest is b
    first(p)      the first part of the pair p
    rest(p)       the other part of the pair p
    is_pair(x)    True if x is a pair, otherwise False

Linked lists (Week 7)
    nil           the empty list
    is_nil(x)     True if x is the empty list, otherwise False
    llist(a, b, ...)    the linked list of the arguments, in their order
    to_list(s)    the Python list of the items of the linked list s
    show(x)       the text of x in the notation of Lisp, such as '(1 2 3)'

Trees (Week 8)
    tree(label, branches)   make a tree; branches is a list of trees
    tree(label)             make a tree without branches, a leaf
    label(t)      the label of the tree t
    branches(t)   the list of the branches of the tree t
    is_leaf(t)    True if the tree t has no branches, otherwise False
    is_tree(x)    True if x is a tree, otherwise False

Streams (Week 13)
    stream(a, compute_rest)   make a stream whose first item is a; the
                              function compute_rest, which has no parameters,
                              is called when the rest is first needed
    stream_first(s)   the first item of the stream s
    stream_rest(s)    the rest of the stream s, which is a stream again;
                      it is computed at the first request and kept
    empty_stream      the stream without items

How the module represents a pair, a tree, or a stream is its own business:
programs use the functions above and nothing else. Week 6 shows two other
representations of a pair that would serve as well, and Week 13 builds a
stream from a pair and a function. The representations of this module
print their values in a readable form and give a clear message when a
function is applied to the wrong kind of value. They use classes, which
the course introduces in Week 11.
"""

import sys

__all__ = ["pair", "first", "rest", "is_pair", "nil", "is_nil", "llist", "to_list",
           "show", "tree", "label", "branches", "is_leaf", "is_tree",
           "stream", "stream_first", "stream_rest", "empty_stream"]


class _Pair:
    """Two values glued together. Programs use pair, first, and rest instead."""

    __slots__ = ("_first", "_rest")

    def __init__(self, a, b):
        self._first = a
        self._rest = b

    def __repr__(self):
        # Follow the rest parts with a loop, so that a long chain of pairs
        # does not need a deep recursion.
        text, closing, p = "", "", self
        while isinstance(p, _Pair):
            text += "pair(%r, " % (p._first,)
            closing += ")"
            p = p._rest
        return text + repr(p) + closing

    def __eq__(self, other):
        if not isinstance(other, _Pair):
            return NotImplemented
        a, b = self, other
        while isinstance(a, _Pair) and isinstance(b, _Pair):
            if a is b:
                return True
            if not a._first == b._first:
                return False
            a, b = a._rest, b._rest
        if isinstance(a, _Pair) or isinstance(b, _Pair):
            return False
        return a == b

    __hash__ = None


class _Tree:
    """A label and branches, which are trees. Programs use tree, label, and
    branches instead."""

    __slots__ = ("_label", "_branches")

    def __init__(self, label, branches):
        self._label = label
        self._branches = branches       # a tuple of trees

    def __repr__(self):
        # A list of the trees that still have to be written takes the place of
        # recursion, so that a very deep tree can be displayed as well.
        parts, todo = [], [self]
        while todo:
            item = todo.pop()
            if type(item) is str:
                parts.append(item)
            elif not item._branches:
                parts.append("tree(%r)" % (item._label,))
            else:
                parts.append("tree(%r, [" % (item._label,))
                todo.append("])")
                for k, branch in enumerate(reversed(item._branches)):
                    if k > 0:
                        todo.append(", ")
                    todo.append(branch)
        return "".join(parts)

    def __eq__(self, other):
        if not isinstance(other, _Tree):
            return NotImplemented
        todo = [(self, other)]
        while todo:
            a, b = todo.pop()
            if a is b:
                continue
            if len(a._branches) != len(b._branches) or not a._label == b._label:
                return False
            todo.extend(zip(a._branches, b._branches))
        return True

    __hash__ = None


class _Stream:
    """A first item, and a rest that is computed when it is first needed and
    kept from then on. Programs use stream, stream_first, and stream_rest
    instead."""

    __slots__ = ("_first", "_rest", "_compute")

    def __init__(self, a, compute_rest):
        self._first = a
        self._rest = None               # the rest, once it has been computed
        self._compute = compute_rest    # the function that computes it; None afterwards

    def __repr__(self):
        # Show what has been computed so far, and compute nothing. The word
        # <promise> stands for a rest that has not been computed yet. A stream
        # whose rest leads back into the stream itself is cut at that place.
        text, closing, s, shown = "", "", self, set()
        while isinstance(s, _Stream):
            if s is self and shown:
                return text + "<this stream again>" + closing
            if id(s) in shown:
                return text + "<a part of this stream again>" + closing
            shown.add(id(s))
            text += "stream(%r, " % (s._first,)
            closing += ")"
            if s._compute is not None:
                return text + "<promise>" + closing
            s = s._rest
        return text + repr(s) + closing


def _free_step_by_step():
    """Let a pair, a tree, or a stream that is no longer needed hand its
    parts to a loop.

    When the last name of a long linked list goes away, Python frees the
    first pair, and inside that step the second pair, and so on, one step
    inside the other. On a computer Python takes care that this does not go
    too deep. In a web page it cannot, and a list of 2000 items is too deep
    there. So in a web page a pair that is freed puts its two parts on a
    waiting list, and a loop frees the values of that list. A tree does the
    same with its branches and its label, and a stream with its first item,
    its rest, and the function that computes the rest. A part may be any
    value that holds other values, such as a function that holds a stream;
    numbers and strings hold nothing and need no place in the list.
    """
    waiting, busy = [], []
    simple = (int, float, str, bool, type(None))

    def free_the_waiting():
        if waiting and not busy:
            busy.append(True)
            try:
                while waiting:
                    waiting.pop()   # frees the value, unless another one shares it
            finally:
                busy.pop()

    def free_pair(self):
        if type(self._rest) not in simple:
            waiting.append(self._rest)
            self._rest = None
        if type(self._first) not in simple:
            waiting.append(self._first)
            self._first = None
        free_the_waiting()

    def free_tree(self):
        waiting.extend(self._branches)
        self._branches = ()
        if type(self._label) not in simple:
            waiting.append(self._label)
            self._label = None
        free_the_waiting()

    def free_stream(self):
        if self._rest is not None:
            waiting.append(self._rest)
            self._rest = None
        if self._compute is not None:
            waiting.append(self._compute)
            self._compute = None
        if type(self._first) not in simple:
            waiting.append(self._first)
            self._first = None
        free_the_waiting()

    _Pair.__del__ = free_pair
    _Tree.__del__ = free_tree
    _Stream.__del__ = free_stream


if sys.platform == "emscripten":    # Python in a web page
    _free_step_by_step()


class _Nil:
    """The empty list. There is one value of this kind, and its name is nil."""

    __slots__ = ()

    def __repr__(self):
        return "nil"

    def __bool__(self):
        return False


nil = _Nil()


def _need_pair(name, value):
    if not isinstance(value, _Pair):
        raise TypeError("%s needs a pair, but its argument is %r" % (name, value))


def pair(a, b):
    """Return a pair whose first part is a and whose rest is b.

    >>> p = pair(1, 2)
    >>> p
    pair(1, 2)
    >>> first(p)
    1
    >>> rest(p)
    2
    """
    return _Pair(a, b)


def first(p):
    """Return the first part of the pair p.

    >>> first(pair(pair(1, 2), 3))
    pair(1, 2)
    """
    _need_pair("first", p)
    return p._first


def rest(p):
    """Return the part of the pair p that is not the first.

    >>> rest(pair(1, pair(2, 3)))
    pair(2, 3)
    """
    _need_pair("rest", p)
    return p._rest


def is_pair(x):
    """Return True if x is a pair, otherwise False.

    >>> is_pair(pair(1, 2))
    True
    >>> is_pair(12)
    False
    """
    return isinstance(x, _Pair)


def is_nil(x):
    """Return True if x is the empty list nil, otherwise False.

    >>> is_nil(nil)
    True
    >>> is_nil(pair(1, nil))
    False
    >>> is_nil(rest(pair(1, nil)))
    True
    """
    return x is nil


def llist(*items):
    """Return the linked list of the arguments, in their order.

    >>> llist(1, 2, 3)
    pair(1, pair(2, pair(3, nil)))
    >>> llist()
    nil
    """
    result = nil
    for item in reversed(items):
        result = _Pair(item, result)
    return result


def to_list(s):
    """Return the Python list of the items of the linked list s.

    >>> to_list(pair(1, pair(2, pair(3, nil))))
    [1, 2, 3]
    >>> to_list(nil)
    []
    """
    items, p = [], s
    while isinstance(p, _Pair):
        items.append(p._first)
        p = p._rest
    if p is not nil:
        raise TypeError("to_list needs a linked list, but its argument is %r" % (s,))
    return items


def _need_tree(name, value):
    if not isinstance(value, _Tree):
        raise TypeError("%s needs a tree, but its argument is %r" % (name, value))


def tree(label, branches=()):
    """Return the tree with the given label and the given branches.

    The branches are a list of trees. A tree without branches is a leaf.

    >>> t = tree(3, [tree(1), tree(2, [tree(1), tree(1)])])
    >>> t
    tree(3, [tree(1), tree(2, [tree(1), tree(1)])])
    >>> tree(7)
    tree(7)
    """
    if isinstance(branches, _Tree):
        raise TypeError("tree needs a list of trees as its second argument, "
                        "but it is the tree %r" % (branches,))
    branches = tuple(branches)
    for branch in branches:
        if not isinstance(branch, _Tree):
            raise TypeError("tree needs trees as branches, but one branch is %r"
                            % (branch,))
    return _Tree(label, branches)


def label(t):
    """Return the label of the tree t.

    >>> label(tree(3, [tree(1), tree(2)]))
    3
    """
    _need_tree("label", t)
    return t._label


def branches(t):
    """Return the list of the branches of the tree t. Each branch is a tree.

    >>> branches(tree(3, [tree(1), tree(2)]))
    [tree(1), tree(2)]
    >>> branches(tree(7))
    []
    """
    _need_tree("branches", t)
    return list(t._branches)


def is_leaf(t):
    """Return True if the tree t has no branches, otherwise False.

    >>> is_leaf(tree(7))
    True
    >>> is_leaf(tree(3, [tree(1), tree(2)]))
    False
    """
    _need_tree("is_leaf", t)
    return not t._branches


def is_tree(x):
    """Return True if x is a tree, otherwise False.

    >>> is_tree(tree(7))
    True
    >>> is_tree([7])
    False
    """
    return isinstance(x, _Tree)


class _EmptyStream:
    """The stream without items. There is one value of this kind, and its
    name is empty_stream."""

    __slots__ = ()

    def __repr__(self):
        return "empty_stream"

    def __bool__(self):
        return False


empty_stream = _EmptyStream()

_IN_PROGRESS = ["the rest of a stream is being computed"]


def _brief(value):
    """The display of a value for a message, cut when it is long."""
    text = repr(value)
    return text if len(text) <= 60 else text[:57] + "..."


def _need_stream(name, value):
    if not isinstance(value, _Stream):
        if value is empty_stream:
            raise TypeError("%s needs a stream that has items, not empty_stream" % name)
        raise TypeError("%s needs a stream, but its argument is %s"
                        % (name, _brief(value)))


def stream(a, compute_rest):
    """Return the stream whose first item is a. Its rest is the value of the
    call compute_rest(), which is made when the rest is first needed.

    >>> s = stream(1, lambda: stream(2, lambda: empty_stream))
    >>> s
    stream(1, <promise>)
    >>> stream_first(s)
    1
    >>> stream_first(stream_rest(s))
    2
    >>> s
    stream(1, stream(2, <promise>))
    """
    if not callable(compute_rest):
        raise TypeError("stream needs a function as its second argument "
                        "(lambda: ...), not %s" % _brief(compute_rest))
    return _Stream(a, compute_rest)


def stream_first(s):
    """Return the first item of the stream s.

    >>> stream_first(stream(7, lambda: empty_stream))
    7
    """
    _need_stream("stream_first", s)
    return s._first


def stream_rest(s):
    """Return the rest of the stream s: a stream, or empty_stream.

    The first call computes the rest, with the function that the stream was
    made with. The stream keeps the result, so a later call computes nothing.

    >>> def loud(n):
    ...     print("computing", n)
    ...     return stream(n, lambda: loud(n + 1))
    >>> s = loud(1)
    computing 1
    >>> stream_rest(s)
    computing 2
    stream(2, <promise>)
    >>> stream_rest(s)
    stream(2, <promise>)
    >>> stream_rest(stream(7, lambda: empty_stream))
    empty_stream
    """
    _need_stream("stream_rest", s)
    compute = s._compute
    if compute is not None:
        if compute is _IN_PROGRESS:
            raise RecursionError("the rest of %s is needed to compute itself"
                                 % _brief(s))
        s._compute = _IN_PROGRESS
        try:
            value = compute()
            if not isinstance(value, _Stream) and value is not empty_stream:
                raise TypeError(
                    "the rest of %s must be a stream or empty_stream, not %s"
                    % (_brief(s), _brief(value)))
            s._rest = value
            compute = None
        finally:
            s._compute = compute
    return s._rest


def _stream_parts(s):
    """For the tools that draw a stream: return (first, True, rest) if the rest
    of the stream s has been computed, and (first, False, None) if it has not.
    The call computes nothing."""
    if s._compute is None:
        return s._first, True, s._rest
    return s._first, False, None


def show(x):
    """Return the text of x in the notation of Lisp.

    A linked list is written as its items between parentheses. A pair whose
    rest is neither a pair nor nil is written with a dot.

    >>> show(llist(1, 2, 3))
    '(1 2 3)'
    >>> show(llist(1, llist(2, 3), nil))
    '(1 (2 3) ())'
    >>> show(pair(1, 2))
    '(1 . 2)'
    """
    if x is nil:
        return "()"
    if isinstance(x, str):
        return x
    if not isinstance(x, _Pair):
        return repr(x)
    parts, p = [], x
    while isinstance(p, _Pair):
        parts.append(show(p._first))
        p = p._rest
    if p is not nil:
        parts += [".", show(p)]
    return "(" + " ".join(parts) + ")"

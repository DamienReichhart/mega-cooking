"""Arithmetic expression evaluator with Python 3 semantics.

Fully iterative (no recursion anywhere), so nesting depth is limited only by
memory: 100000 nested parentheses or a 100000-long unary chain work fine.

Two linear passes:

1. ``_to_postfix`` -- scan tokens by hand and run an operator-precedence (shunting-yard)
   conversion to postfix, validating the syntax completely.
2. ``_run`` -- evaluate the postfix program on a value stack.

Keeping the passes separate means a malformed expression is always reported
as ``ValueError`` before any arithmetic happens (``1/0 )`` is a syntax error,
not a ``ZeroDivisionError``), exactly as Python reports ``SyntaxError`` before
running anything.  Postfix order is also Python's own evaluation order, so
arithmetic errors surface in the same order as in Python.
"""

import operator

__all__ = ["evaluate"]

_DIGITS = "0123456789"  # ASCII only: str.isdigit() would accept other scripts
_BLANKS = " \t"  # the only whitespace allowed between tokens


def _next_token(text, pos, end):
    """Scan one token starting at ``pos`` (blanks already skipped).

    Returns ``(number, symbol, new_pos)`` where exactly one of ``number`` (the
    literal's text) and ``symbol`` (an operator or parenthesis) is not None.
    Raises ``ValueError`` if no token starts here.
    """
    ch = text[pos]
    if ch in _DIGITS or ch == ".":
        start = pos
        while pos < end and text[pos] in _DIGITS:
            pos += 1
        if pos < end and text[pos] == ".":
            pos += 1
            while pos < end and text[pos] in _DIGITS:
                pos += 1
        if pos - start == 1 and ch == ".":
            raise ValueError("a lone '.' is not a number (position %d)" % start)
        return text[start:pos], None, pos
    if ch in "*/" and text.startswith(ch, pos + 1):
        return None, ch + ch, pos + 2
    if ch in "+-*/%()":
        return None, ch, pos + 1
    raise ValueError("unexpected character at position %d" % pos)


_BINARY = {
    "+": operator.add,
    "-": operator.sub,
    "*": operator.mul,
    "/": operator.truediv,
    "//": operator.floordiv,
    "%": operator.mod,
    "**": operator.pow,
}
_UNARY = {"u+": operator.pos, "u-": operator.neg}

# Binding strength.  Unary sits between the multiplicative operators and '**',
# which is what makes -2**2 == -(2**2) while -2*3 == (-2)*3.
_PRECEDENCE = {"+": 1, "-": 1, "*": 2, "/": 2, "//": 2, "%": 2, "u+": 3, "u-": 3, "**": 4}
_POWER = _PRECEDENCE["**"]


def _to_postfix(text):
    """Return the expression as a postfix list of numbers and operator names.

    Operator names are the keys of ``_BINARY`` and ``_UNARY``; numbers are
    ``int`` or ``float`` objects.  Raises ``ValueError`` if malformed.
    """
    output = []
    pending = []  # operator stack: operator names and "("
    # The parser is always in one of two states: expecting an operand (start,
    # after an operator, after "(") or expecting a binary operator / ")".
    want_operand = True
    pos = 0
    end = len(text)

    while True:
        while pos < end and text[pos] in _BLANKS:
            pos += 1
        if pos == end:
            break
        start = pos
        number, symbol, pos = _next_token(text, pos, end)

        if want_operand:
            if number is not None:
                output.append(float(number) if "." in number else int(number))
                want_operand = False
            elif symbol == "(":
                pending.append("(")
            elif symbol == "+" or symbol == "-":
                # Prefix operator: nothing to its left can be reduced yet, so
                # it is pushed unconditionally.  This is also what lets a
                # unary operator be the right operand of '**' (2**-1).
                pending.append("u" + symbol)
            else:
                raise ValueError("expected a number, '(' or sign at position %d" % start)
        else:
            if number is not None or symbol == "(":
                raise ValueError("expected an operator at position %d" % start)
            if symbol == ")":
                while pending and pending[-1] != "(":
                    output.append(pending.pop())
                if not pending:
                    raise ValueError("unmatched ')'")
                pending.pop()
            else:
                # Reduce everything on the stack that binds as tightly
                # or tighter.  '**' is right-associative, so it only yields to
                # strictly tighter operators -- of which there are none, so
                # in 2**-3**2 the pending unary minus correctly waits for
                # 3**2, and in -2**2 it waits for 2**2.
                precedence = _PRECEDENCE[symbol]
                floor = precedence + 1 if precedence == _POWER else precedence
                while pending and pending[-1] != "(" and _PRECEDENCE[pending[-1]] >= floor:
                    output.append(pending.pop())
                pending.append(symbol)
                want_operand = True

    if want_operand:
        raise ValueError("empty expression" if not output and not pending else "unexpected end of expression")
    while pending:
        name = pending.pop()
        if name == "(":
            raise ValueError("unmatched '('")
        output.append(name)
    return output


def _run(postfix):
    """Evaluate a well-formed postfix program with Python's own operators."""
    values = []
    for item in postfix:
        if item.__class__ is not str:
            values.append(item)
        elif item in _UNARY:
            values[-1] = _UNARY[item](values[-1])
        else:
            right = values.pop()
            values[-1] = _BINARY[item](values[-1], right)
    return values[0]


def evaluate(expression: str) -> "int | float":
    """Evaluate an arithmetic expression exactly as Python 3 would.

    Raises ``ValueError`` for a malformed expression and ``ZeroDivisionError``
    for division or modulo by zero; other arithmetic errors (``OverflowError``)
    propagate as they would from Python itself.
    """
    if not isinstance(expression, str):
        raise ValueError("expression must be a string")
    return _run(_to_postfix(expression))

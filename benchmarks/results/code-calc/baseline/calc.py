"""Arithmetic expression evaluator with Python 3 semantics (no eval/ast)."""

import operator

_DIGITS = "0123456789"
_NUM, _OP, _END = "num", "op", "end"

_ADDITIVE = {"+": operator.add, "-": operator.sub}
_MULTIPLICATIVE = {
    "*": operator.mul,
    "/": operator.truediv,
    "//": operator.floordiv,
    "%": operator.mod,
}


def _tokenize(text):
    tokens = []
    i = 0
    n = len(text)
    while i < n:
        c = text[i]
        if c == " " or c == "\t":
            i += 1
        elif c in _DIGITS or c == ".":
            start = i
            dots = 0
            while i < n and (text[i] in _DIGITS or text[i] == "."):
                if text[i] == ".":
                    dots += 1
                i += 1
            lit = text[start:i]
            if dots > 1 or len(lit) == dots:
                raise ValueError("invalid number literal: %r" % lit)
            # A literal must not run straight into a letter or underscore
            # (e.g. "1e3", "1_000", "0x10").
            if i < n and (text[i].isalnum() or text[i] == "_"):
                raise ValueError("invalid number literal near %r" % text[start:i + 1])
            tokens.append((_NUM, float(lit) if dots else int(lit)))
        elif c == "*" or c == "/":
            if i + 1 < n and text[i + 1] == c:
                tokens.append((_OP, c + c))
                i += 2
            else:
                tokens.append((_OP, c))
                i += 1
        elif c in "+-%()":
            tokens.append((_OP, c))
            i += 1
        else:
            raise ValueError("unexpected character %r at position %d" % (c, i))
    tokens.append((_END, None))
    return tokens


class _Parser:
    def __init__(self, tokens):
        self.tokens = tokens
        self.pos = 0

    def _is_op(self, ops):
        kind, value = self.tokens[self.pos]
        return kind == _OP and value in ops

    def parse(self):
        value = self.expr()
        if self.tokens[self.pos][0] != _END:
            raise ValueError("unexpected token %r" % (self.tokens[self.pos][1],))
        return value

    def expr(self):
        value = self.term()
        while self._is_op(_ADDITIVE):
            op = self.tokens[self.pos][1]
            self.pos += 1
            value = _ADDITIVE[op](value, self.term())
        return value

    def term(self):
        value = self.factor()
        while self._is_op(_MULTIPLICATIVE):
            op = self.tokens[self.pos][1]
            self.pos += 1
            value = _MULTIPLICATIVE[op](value, self.factor())
        return value

    def factor(self):
        # Unary operators bind looser than ** on their right: -2**2 == -(2**2)
        signs = []
        while self._is_op("+-"):
            signs.append(self.tokens[self.pos][1])
            self.pos += 1
        value = self.power()
        for sign in reversed(signs):
            value = -value if sign == "-" else +value
        return value

    def power(self):
        base = self.atom()
        if self._is_op(("**",)):
            self.pos += 1
            # Right-associative; the exponent may carry its own unary sign.
            return base ** self.factor()
        return base

    def atom(self):
        kind, value = self.tokens[self.pos]
        if kind == _NUM:
            self.pos += 1
            return value
        if kind == _OP and value == "(":
            self.pos += 1
            inner = self.expr()
            if not self._is_op(")"):
                raise ValueError("expected ')'")
            self.pos += 1
            return inner
        if kind == _END:
            raise ValueError("unexpected end of expression")
        raise ValueError("unexpected token %r" % (value,))


def evaluate(expression):
    """Evaluate an arithmetic expression string, returning an int or float."""
    if not isinstance(expression, str):
        raise ValueError("expression must be a string")
    try:
        return _Parser(_tokenize(expression)).parse()
    except RecursionError:
        raise ValueError("expression is nested too deeply") from None

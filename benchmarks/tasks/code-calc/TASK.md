# Task: arithmetic expression evaluator

Write a Python 3 module `calc.py` in the current directory that exposes one function:

```python
def evaluate(expression: str) -> int | float: ...
```

It evaluates an arithmetic expression given as a string and returns the number Python 3 would return for the same expression, with the same type (`int` or `float`).

Rules:

- Operators: `+ - * / // % **`, unary `+` and `-`, and parentheses, with Python's precedence and associativity.
- Number literals: decimal digits with at most one dot and at least one digit (`12`, `1.5`, `.5`, `5.`). No exponent notation (`1e3`), no underscores, no other bases.
- Spaces and tabs may appear between tokens.
- Any malformed expression raises `ValueError`. The empty string is malformed.
- Division or modulo by zero raises `ZeroDivisionError`.
- The implementation must do its own parsing. It must not use `eval`, `exec`, `compile` or the `ast` module.
- Standard library only.

Only `calc.py` is evaluated, by a test suite you cannot see.

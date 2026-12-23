"""Safe arithmetic evaluator.

Parses an expression with Python's `ast` module and evaluates only
numbers and arithmetic operators. Unlike `eval`, arbitrary code can
never run.
"""
from __future__ import annotations

import ast
import operator

OPERATORS = {
    ast.Add: operator.add,
    ast.Sub: operator.sub,
    ast.Mult: operator.mul,
    ast.Div: operator.truediv,
    ast.Mod: operator.mod,
    ast.Pow: operator.pow,
}


def _evaluate(node: ast.AST) -> float:
    if isinstance(node, ast.Expression):
        return _evaluate(node.body)
    if isinstance(node, ast.Constant) and isinstance(node.value, (int, float)):
        return float(node.value)
    if isinstance(node, ast.UnaryOp) and isinstance(node.op, (ast.UAdd, ast.USub)):
        value = _evaluate(node.operand)
        return value if isinstance(node.op, ast.UAdd) else -value
    if isinstance(node, ast.BinOp) and type(node.op) in OPERATORS:
        left, right = _evaluate(node.left), _evaluate(node.right)
        if isinstance(node.op, ast.Pow) and abs(right) > 100:
            raise ValueError("Exponent too large")
        return OPERATORS[type(node.op)](left, right)
    raise ValueError("Unsupported expression")


def calculate(expression: str) -> float:
    """Evaluate an arithmetic expression like '(3 + 4) * 2 ** 3'."""
    expression = expression.strip().replace("×", "*").replace("÷", "/").replace("^", "**")
    if not expression:
        raise ValueError("Empty expression")
    try:
        tree = ast.parse(expression, mode="eval")
    except SyntaxError as error:
        raise ValueError("Invalid expression") from error
    return _evaluate(tree)


def format_result(value: float) -> str:
    if value == int(value) and abs(value) < 1e15:
        return str(int(value))
    return f"{value:.10g}"

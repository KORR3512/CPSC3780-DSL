"""! @file binary_operation.py
@brief AST node for a binary arithmetic operation.
"""

from .calc_error import CalcError
from .environment import Environment
from .expression import Expression


class BinaryOperation(Expression):
    """! @brief A binary arithmetic operation, e.g. a+b.
    Grammar: expression and term
    """

    def __init__(self, left: Expression, op: str, right: Expression) -> None:
        """! @brief Creates a binary operation.
        @param left  Left operand.
        @param op    Operator character: + - * /
        @param right Right operand.
        """
        self._left = left    ##< left operand
        self._op = op        ##< operator character
        self._right = right  ##< right operand

    def interpret(self, env: Environment) -> int:
        """! @brief Evaluates both operands, then applies the operator.

        Division truncates toward zero, matching the C++ and Java versions
        (Python's own // operator rounds toward negative infinity).
        @param env The environment in which to evaluate the operands.
        @return The result of the operation.
        @throws CalcError on division by zero.
        """
        a = self._left.interpret(env)
        b = self._right.interpret(env)
        if self._op == "+":
            return a + b
        if self._op == "-":
            return a - b
        if self._op == "*":
            return a * b
        if self._op == "/":
            if b == 0:
                raise CalcError("Division by zero")
            quotient = abs(a) // abs(b)
            return quotient if (a >= 0) == (b >= 0) else -quotient
        raise CalcError(f"Unknown operator '{self._op}'")

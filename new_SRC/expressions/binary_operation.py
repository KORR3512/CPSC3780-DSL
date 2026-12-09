"""! @file binary_operation.py
@brief AST node for a binary arithmetic operation.
"""

from royal_error import RoyalError
from environment import Environment
from expression import Expression


class BinaryOperation(Expression):
    """! @brief A binary arithmetic operation, e.g. a+b.
    Grammar: Expression = Term { ("giveth" | "taketh"), Term }
        Term = Factor { ("multiplien" | "deven" | "leaveth"), Factor }
    """

    def __init__(self, left: Expression, op: str, right: Expression, line: int = 0) -> None:
        """! @brief Creates a binary operation.
        @param left  Left operand.
        @param op    Operator character: giveth, taketh, multiplien, deven, leaveth (+ - * / %)
        @param right Right operand.
        @param line  Line number of the operation.
        """
        self._left = left    ##< left operand
        self._op = op        ##< operator character
        self._right = right  ##< right operand
        self._line = line    ##< line number of the operation

    def interpret(self, env: Environment) -> int:
        """! @brief Evaluates both operands, then applies the operator.

        Division truncates toward zero, matching the C++ and Java versions
        (Python's own // operator rounds toward negative infinity).
        @param env The environment in which to evaluate the operands.
        @return The result of the operation.
        @throws RoyalError on division by zero.
        """
        a = self._left.interpret(env)
        b = self._right.interpret(env)
        if self._op == "giveth":
            return a + b
        if self._op == "taketh":
            return a - b
        if self._op == "multiplien":
            return a * b
        if self._op == "deven":
            if b == 0:
                raise RoyalError("Division by zero", self._line)
            quotient = abs(a) // abs(b)
            return quotient if (a >= 0) == (b >= 0) else -quotient
        if self._op == "leaveth":
            if b == 0:
                raise RoyalError("Modulo by zero", self._line)
            return a % b
        raise RoyalError(f"Unknown operator '{self._op}'", self._line)

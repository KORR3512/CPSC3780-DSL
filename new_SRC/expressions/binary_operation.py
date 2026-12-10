"""! @file binary_operation.py
@brief AST node for a binary arithmetic operation (and scroll joining).
"""

from royal_error import RoyalError
from environment import Environment
from expression import Expression
from values import is_count, kind_of, to_text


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

    def interpret(self, env: Environment) -> object:
        """! @brief Evaluates both operands, then applies the operator.

        giveth also joins scrolls: when either side is a scroll, the other
        side is turned into text, so "Number " giveth 5 gives "Number 5".
        Division truncates toward zero, matching the C++ and Java versions
        (Python's own // operator rounds toward negative infinity), and
        leaveth gives the matching remainder, so -7 leaveth 2 is -1.
        @param env The environment in which to evaluate the operands.
        @return The result of the operation.
        @throws RoyalError on division by zero or wrong operand types.
        """
        a = self._left.interpret(env)
        b = self._right.interpret(env)
        if self._op == "giveth" and (isinstance(a, str) or isinstance(b, str)):
            return to_text(a) + to_text(b)
        if not (is_count(a) and is_count(b)):
            raise RoyalError(
                f"Cannot apply '{self._op}' to {kind_of(a)} and {kind_of(b)}",
                self._line)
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
            quotient = abs(a) // abs(b)
            if (a >= 0) != (b >= 0):
                quotient = -quotient
            return a - b * quotient
        raise RoyalError(f"Unknown operator '{self._op}'", self._line)

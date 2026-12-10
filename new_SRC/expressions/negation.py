"""! @file negation.py
@brief AST node for unary minus.
"""

from environment import Environment
from expression import Expression
from royal_error import RoyalError
from values import is_count, kind_of


class Negation(Expression):
    """! @brief Unary minus, e.g. -x. Grammar: "-", factor"""

    def __init__(self, operand: Expression, line: int = 0) -> None:
        """! @brief Creates a negation.
        @param operand The operand.
        @param line  Line number of the operation.
        """
        self._operand = operand  ##< the value being negated
        self._line = line        ##< line number of the operation

    def interpret(self, env: Environment) -> int:
        """! @brief Evaluates the operand and negates it.
        @param env The environment in which to evaluate the operand.
        @return The negated value.
        @throws RoyalError if the operand is not a count.
        """
        value = self._operand.interpret(env)
        if not is_count(value):
            raise RoyalError(f"Cannot negate {kind_of(value)}; only a count "
                             "may be made negative", self._line)
        return -value

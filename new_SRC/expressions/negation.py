"""! @file negation.py
@brief AST node for unary minus.
"""

from environment import Environment
from expression import Expression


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
        """
        return -self._operand.interpret(env)

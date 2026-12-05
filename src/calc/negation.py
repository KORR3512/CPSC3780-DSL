"""! @file negation.py
@brief AST node for unary minus.
"""

from .environment import Environment
from .expression import Expression


class Negation(Expression):
    """! @brief Unary minus, e.g. -x. Grammar: "-", factor"""

    def __init__(self, operand: Expression) -> None:
        """! @brief Creates a negation.
        @param operand The operand.
        """
        self._operand = operand  ##< the value being negated

    def interpret(self, env: Environment) -> int:
        """! @brief Evaluates the operand and negates it.
        @param env The environment in which to evaluate the operand.
        @return The negated value.
        """
        return -self._operand.interpret(env)

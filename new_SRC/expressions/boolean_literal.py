"""! @file boolean_literal.py
@brief A boolean
"""

from environment import Environment
from expression import Expression


class BooleanLiteral(Expression):
    """! @brief boolean = "aye" | "nay" ;"""

    def __init__(self, value: bool) -> None:
        """! @brief Creates the node.
        @param value True for aye, False for nay.
        """
        self._value = value  ##< the truth value

    def interpret(self, env: Environment) -> bool:
        """! @brief Returns the stored value.
        @param env Unused; a literal does not depend on any variables.
        @return True for aye, False for nay.
        """
        return self._value
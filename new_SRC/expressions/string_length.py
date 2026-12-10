"""! @file string_length.py
@brief AST node for getting the length of string.
"""

from environment import Environment
from expression import Expression
from royal_error import RoyalError
from values import kind_of

class StringLength(Expression):
    """! @brief Gets the length of string.
    """

    def __init__(self, str: Expression, line: int = 0) -> None:
        """! @brief Creates a string length node.
        @param str The text of the string.
        """
        self._str = str     ##< the string's contents
        self._line = line   ##< source line

    def interpret(self, env: Environment) -> int:
        """! @brief Returns the length of a string.
        @param env Used for evaluation the expression.
        @return The length of a string.
        """
        s = self._str.interpret(env)
        if not isinstance(s, str):
            raise RoyalError(
                f"Only a scroll hath a measure, not {kind_of(s)}", self._line)
        return len(s)

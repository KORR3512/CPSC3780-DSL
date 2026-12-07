"""! @file string_literal.py
@brief A string (scroll)
"""

from environment import Environment
from expression import Expression


class StringLiteral(Expression):
    """! @brief string = '"', { character - ( '"' | newline ) | escape }, '"'
    """

    def __init__(self, value: str) -> None:
        """! @brief Creates the node.
        @param value The text of the string.
        """
        self._value = value  ##< the string's contents

    def interpret(self, env: Environment) -> str:
        """! @brief Returns the stored text.
        @param env Unused; a literal does not depend on any variables.
        @return The string value.
        """
        return self._value
"""! @file number_literal.py
@brief AST node for an integer literal.
"""

from .environment import Environment
from .expression import Expression


class NumberLiteral(Expression):
    """! @brief A literal number, e.g. 42. Grammar: number"""

    def __init__(self, value: int) -> None:
        """! @brief Creates a literal.
        @param value The literal's value.
        """
        self._value = value  ##< the literal's value

    # The literal does not need the environment, but every Expression's
    # interpret() takes one.
    # pylint: disable-next=unused-argument
    def interpret(self, env: Environment) -> int:
        """! @brief Returns the literal's value.
        @param env Unused.
        @return The value given to the constructor.
        """
        return self._value

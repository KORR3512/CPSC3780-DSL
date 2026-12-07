"""! @file char_at.py
@brief The "rune of ... at ..." expression: one character of a scroll.
"""

from environment import Environment
from expression import Expression
from royal_error import RoyalError


class CharAt(Expression):
    """! @brief factor = ... | "rune of", factor, "at", factor ;

    Evaluates the scroll and the index, checks both, and returns the
    character at that position as a one-character string (a rune).
    Positions start at 0, so "rune of "abc" at 0" is "a".
    """

    def __init__(self, scroll: Expression, index: Expression,
                 line: int = 0) -> None:
        """! @brief Creates the node.
        @param scroll Expression that must evaluate to a scroll.
        @param index  Expression that must evaluate to a count.
        @param line   Source line, for error messages.
        """
        self._scroll = scroll  ##< the string operand
        self._index = index    ##< the position operand
        self._line = line      ##< source line

    def interpret(self, env: Environment) -> str:
        """! @brief Returns the character at the given position.
        @param env The environment in which to evaluate the operands.
        @return A one-character string.
        @throws RoyalError if the first operand is not a scroll, the second
                is not a count, or the position is outside the scroll.
        """
        text = self._scroll.interpret(env)
        position = self._index.interpret(env)
        if not isinstance(text, str):
            raise RoyalError("'rune of' needeth a scroll", self._line)
        if not isinstance(position, int) or isinstance(position, bool):
            raise RoyalError("The position after 'at' must be a count",
                             self._line)
        if position < 0 or position >= len(text):
            raise RoyalError(
                f"Position {position} is outside the scroll "
                f"(length {len(text)})", self._line)
        return text[position]
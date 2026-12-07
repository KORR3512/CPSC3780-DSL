"""! @file expression.py
@brief Abstract base class for AST nodes that produce a value.
"""

from abc import ABC, abstractmethod

from .environment import Environment


class Expression(ABC):
    """! @brief Abstract base for every AST node that produces a value.

    This is the "AbstractExpression" role of the Interpreter pattern. Each
    grammar rule that yields a value becomes a subclass that implements
    interpret() by asking its child nodes to interpret themselves.
    """

    @abstractmethod
    def interpret(self, env: Environment) -> object:
        """! @brief Evaluates this expression.
        @param env The environment in which to look up variables.
        @return The value of the expression: an int (count), str (scroll)
        or bool (truth).
        @throws RoyalError on a run-time error.
        """


"""! @file statement.py
@brief Abstract base class for AST nodes that perform an action.
"""

from abc import ABC, abstractmethod

from .environment import Environment


class Statement(ABC):
    """! @brief Abstract base for every AST node that performs an action.

    Statements are the second family of Interpreter-pattern nodes. Each
    implements execute() by evaluating its child expressions and acting on
    the result.
    """

    @abstractmethod
    def execute(self, env: Environment) -> None:
        """! @brief Performs this statement.
        @param env The environment in which to read and write variables.
        @throws RoyalError on a run-time error.
        """


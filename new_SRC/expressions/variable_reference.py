"""! @file variable_reference.py
@brief AST node for reading a variable.
"""

from environment import Environment
from expression import Expression


class VariableReference(Expression):
    """! @brief A use of a variable, e.g. x. Grammar: identifier"""

    def __init__(self, name: str, line: int = 0) -> None:
        """! @brief Creates a variable reference.
        @param name The variable's name.
        """
        self._name = name  ##< the variable's name
        self._line = line  ##< source line

    def interpret(self, env: Environment) -> object:
        """! @brief Looks the variable up in the environment.
        @param env The environment in which to look up the variable.
        @return The variable's current value.
        @throws RoyalError if the variable is not declared.
        """
        return env.lookup(self._name, self._line)
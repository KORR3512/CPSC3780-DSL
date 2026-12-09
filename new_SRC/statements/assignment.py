"""! @file assignment.py
@brief AST node for changing an existing variable.
"""

from environment import Environment
from expression import Expression
from statement import Statement


class Assignment(Statement):
    """! @brief <tt>x = expr;</tt> changes an existing variable.
    Grammar: assignment
    """

    def __init__(self, name: str, value: Expression, line: int = 0) -> None:
        """! @brief Creates an assignment.
        @param name  Variable name.
        @param value New value expression.
        """
        self._name = name    ##< variable being assigned
        self._value = value  ##< new value
        self._line = line    ##< line number of the assignment

    def execute(self, env: Environment) -> None:
        """! @brief Evaluates the new value and stores it in the variable.
        @param env The environment in which to find the variable.
        @throws RoyalError if the variable is not declared.
        """
        env.assign(self._name, self._value.interpret(env), self._line)

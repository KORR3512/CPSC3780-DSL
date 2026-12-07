"""! @file return_statement.py
@brief The return statement.
"""

from environment import Environment
from expression import Expression
from return_signal import ReturnSignal
from statement import Statement


class ReturnStatement(Statement):
    """! @brief return = "render", expression, ";" """

    def __init__(self, value: Expression) -> None:
        """! @brief Creates the node.
        @param value The expression whose value is returned.
        """
        self._value = value

    def execute(self, env: Environment) -> None:
        """! @brief Evaluates the value and unwinds to the enclosing call.
        @param env The current environment.
        @throws ReturnSignal always; FunctionCall catches it.
        """
        raise ReturnSignal(self._value.interpret(env))
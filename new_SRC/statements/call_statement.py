"""! @file call_statement.py
@brief AST node for calling a function when not within an expression. A stand alone call.
"""

from environment import Environment
from expression import Expression
from statement import Statement
from expressions.function_call import FunctionCall

class CallStatement(Statement):
    """! @brief Executes a function call as a standalone statement.
    Grammar: Function_call_statement = Function_call, ";"
    """

    def __init__(self, function: FunctionCall) -> None:
        """! @brief Creates a standalone function call statement.
        @param function Function call expression to execute.
        """
        self._function = function

    def execute(self, env: Environment) -> None:
        """! @brief Executes the function call.
        @param env The environment in which to execute the function.
        """
        self._function.interpret(env)
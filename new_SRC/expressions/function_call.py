"""! @file function_call.py
@brief AST node for calling a function.
"""

from environment import Environment
from expression import Expression
from return_signal import ReturnSignal
from royal_error import RoyalError
from values import check_type


class FunctionCall(Expression):
    """! @brief Calls a function and evaluates its return value.
    Grammar: identifier "(" [ArgumentList] ")"
    """

    def __init__(self, name: str, args: list[Expression],
                 line: int) -> None:
        """! @brief Creates a function call.
        @param name Name of the function being called.
        @param args List of argument expressions.
        @param line Source line where the function call occurs.
        """

        self._name = name
        self._args = args
        self._line = line

    def call(self, env: Environment) -> object:
        """! @brief Executes the function and retrieves its return value.
        @param env The caller's environment.
        @return The value returned by the function, or None if no value
                was returned.
        @throws RoyalError if the function cannot be found, the argument
                count is incorrect, the return type is invalid, or a
                function with a required return value finishes without one.
        """

        function = env.lookup_function(self._name, self._line)

        if len(self._args) != len(function.params):
            raise RoyalError(
                f"Wrong number of arguments for '{self._name}'",
                self._line
            )

        local_env = Environment(env.global_scope())

        for (type_name, name), arg in zip(
            function.params, self._args
        ):
            value = arg.interpret(env)

            local_env.define(
                name, value, type_name, self._line
            )

        try:
            function.body.execute(local_env)

        except ReturnSignal as signal:
            check_type(
                function.return_type,
                signal.value,
                f"Return value of '{self._name}'",
                self._line
            )

            return signal.value

        if function.return_type is not None:
            raise RoyalError(
                f"Function '{self._name}' must render a value",
                self._line
            )

        return None

    def interpret(self, env: Environment) -> object:
        """! @brief Evaluates the function call as an expression.
        @param env The environment in which to evaluate the function call.
        @return The value returned by the function.
        @throws RoyalError if the function does not return a value.
        """

        value = self.call(env)

        if value is None:
            raise RoyalError(
                f"Function '{self._name}' did not render a value",
                self._line
            )

        return value
from environment import Environment
from expression import Expression
from return_signal import ReturnSignal
from royal_error import RoyalError
from values import check_type


class FunctionCall(Expression):

    def __init__(self, name: str, args: list[Expression],
                 line: int) -> None:

        self._name = name
        self._args = args
        self._line = line

    def call(self, env: Environment) -> object:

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

        value = self.call(env)

        if value is None:
            raise RoyalError(
                f"Function '{self._name}' did not render a value",
                self._line
            )

        return value
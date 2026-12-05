"""! @file environment.py
@brief Variable bindings: the "context" of the Interpreter pattern.
"""

from .calc_error import CalcError


class Environment:
    """! @brief Holds the variables of a running Calc program.

    Every interpret() and execute() call receives an Environment, so any AST
    node can read or change variables. This is the Context role in the
    Interpreter pattern.

    Calc has no functions or blocks, so a single flat table of variables is
    enough. Your language will need more: think about what each function call
    needs, and how a variable inside a function relates to one with the same
    name outside it.
    """

    def __init__(self) -> None:
        """! @brief Creates an empty environment."""
        self._vars: dict[str, int] = {}  ##< variable name to value

    def define(self, name: str, value: int) -> None:
        """! @brief Creates a new variable.
        @param name  Variable name.
        @param value Initial value.
        @throws CalcError if the name is already declared.
        """
        if name in self._vars:
            raise CalcError(f"Variable '{name}' is already declared")
        self._vars[name] = value

    def assign(self, name: str, value: int) -> None:
        """! @brief Changes an existing variable.
        @param name  Variable name.
        @param value New value.
        @throws CalcError if the variable is not declared.
        """
        if name not in self._vars:
            raise CalcError(f"Assignment to undeclared variable '{name}'")
        self._vars[name] = value

    def lookup(self, name: str) -> int:
        """! @brief Looks up a variable.
        @param name Variable name.
        @return The variable's current value.
        @throws CalcError if the variable is not declared.
        """
        if name not in self._vars:
            raise CalcError(f"Undeclared variable '{name}'")
        return self._vars[name]

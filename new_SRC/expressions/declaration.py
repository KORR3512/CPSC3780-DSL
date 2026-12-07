"""! @file declaration.py
@brief AST node for declaring a new variable.
"""

from .environment import Environment
from .expression import Expression
from .statement import Statement


class Declaration(Statement):
    """! @brief <tt>let x = expr;</tt> creates a new variable.
    Grammar: declaration
    """

    def __init__(self, name: str, init: Expression) -> None:
        """! @brief Creates a declaration.
        @param name Variable name.
        @param init Initial value expression.
        """
        self._name = name  ##< variable being declared
        self._init = init  ##< initial value

    def execute(self, env: Environment) -> None:
        """! @brief Evaluates the initial value and binds it in the environment.
        @param env The environment in which to create the variable.
        @throws RoyalError if the variable is already declared.
        """
        env.define(self._name, self._init.interpret(env))

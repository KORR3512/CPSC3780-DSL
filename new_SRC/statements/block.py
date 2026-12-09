"""! @file block.py
@brief AST node for executing a list of statements.
"""

from environment import Environment
from statement import Statement

class Block(Statement):
    """! @brief List of statements to be executed.
    """

    def __init__(self, ls: list[Statement]) -> None:
        """! @brief Creates a list of statements.
        @param ls List of statements.
        """
        self._statements = ls  ##< List of statements

    def execute(self, env: Environment) -> None:
        """! @brief Executes the statements in the block.
        @param env The environment in which to executes the statements.
        """
        local_env = Environment(env)  # Create a new local environment for the block
        for statement in self._statements:
            statement.execute(local_env)
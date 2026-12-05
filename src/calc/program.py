"""! @file program.py
@brief Root of the AST: a whole Calc program.
"""

from .environment import Environment
from .statement import Statement


class Program:
    """! @brief A whole program: a list of statements run in order.
    Grammar: program
    """

    def __init__(self, statements: list[Statement]) -> None:
        """! @brief Creates a program.
        @param statements The program's statements, in order.
        """
        self._statements = statements  ##< the program's statements

    def run(self, env: Environment) -> None:
        """! @brief Runs every statement in order.
        @param env The program's environment.
        """
        for stmt in self._statements:
            stmt.execute(env)

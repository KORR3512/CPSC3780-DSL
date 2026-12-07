"""! @file if_statement.py
@brief AST node for deciding a control path.
"""

from environment import Environment
from expression import Expression
from statement import Statement
from .block import Block

class IfStatement(Statement):
    """! @brief Executes a block of statements depending on a condition.
    Grammar: should_it_be_so condition { statements }
             [lest_it_be { statements }]
    """

    def __init__(
        self,
        condition: Expression,
        then_block: Block,
        else_block: Block | None = None
    ) -> None:
        """! @brief Creates an if statement.
        @param condition Expression determining which branch executes.
        @param then_branch Statements executed if condition is true.
        @param else_branch Optional statements executed if condition is false.
        """
        self._condition = condition
        self._then_block = then_block
        self._else_block = else_block

    def execute(self, env: Environment) -> None:
        """! @brief Evaluates the condition and executes the appropriate branch.
        @param env The environment in which to execute the statements.
        """
        if self._condition.interpret(env):
            self._then_block.execute(env)
        elif self._else_block is not None:
            self._else_block.execute(env)
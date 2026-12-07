"""! @file while_loop.py
@brief AST node for repeating statments.
"""

from environment import Environment
from expression import Expression
from statement import Statement
from block import Block

class WhileStatment(Statement):
    """! @brief Repeatedly executes a block while its condition is true.
    Grammar: yea_though condition { statements }
    """

    def __init__(self, expr: Expression, blck: Block) -> None:
        """! @brief Creates a while loop.
        @param expr Expression to loop.
        @param blck Block to repeat.
        """
        self._expr = expr  ##< Continue loop if true
        self._block = blck ##< Repeat this

    def execute(self, env: Environment) -> None:
        """! @brief Evaluates the expression and continues looping block while true.
        @param env The environment in which to evaluate the expression and block.
        """
        while self._expr.interpret(env):
            self._block.execute(env)
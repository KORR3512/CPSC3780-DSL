"""! @file print_statement.py
@brief AST node for printing a value.
"""

from environment import Environment
from expression import Expression
from statement import Statement
from values import to_text

class PrintStatement(Statement):
    """! @brief <tt>print expr;</tt> writes a value to the terminal.
    Grammar: print
    """

    def __init__(self, expr: Expression) -> None:
        """! @brief Creates a print statement.
        @param expr Expression to print.
        """
        self._expr = expr  ##< value to print

    def execute(self, env: Environment) -> None:
        """! @brief Evaluates the expression and writes it, followed by a
        newline.
        @param env The environment in which to evaluate the expression.
        """
        print(to_text(self._expr.interpret(env)))
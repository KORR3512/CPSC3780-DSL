"""! @file logical_not.py
@brief AST node logical NOT.
"""

from environment import Environment
from expression import Expression

class LogicalNot(Expression):
    """! @brief Creates a logical NOT operation.
    
    Grammar:
    negation = "nary", negation | comparison ;  (* NEW: not *)
    """

    def __init__(self, expr: Expression) -> None:
        """! @brief Creates a logical operation.

        @param expr Operand for NOT operation.
        """
        self._expr = expr    ##< left operand

    def interpret(self, env: Environment) -> bool:
        """! @brief Evaluates a logical NOT operation.

        @param env The environment in which to evaluate the operands.
        @return The logical inverse of the operand's truth value.
        """
        a = self._expr.interpret(env)
        return not bool(a)

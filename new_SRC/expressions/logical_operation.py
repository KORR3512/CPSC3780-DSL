"""! @file logical_operation.py
@brief AST node logical operations.
"""

from environment import Environment
from expression import Expression
from royal_error import RoyalError


class LogicalOperation(Expression):
    """! @brief Performs a logical AND or OR operation.
    Grammar:
    disjunction = conjunction, { "or mayhap", conjunction } ;      (* NEW: or  *)
    conjunction = negation, { "and eke", negation } ;              (* NEW: and *)
    """

    def __init__(self, left: Expression, 
                op: str,
                right: Expression
                ) -> None:
        """! @brief Creates a logical operation.
        @param left  Left operand.
        @param op    Logical operator.
        @param right Right operand.
        """
        self._left = left    ##< left operand
        self._op = op        ##< operator character
        self._right = right  ##< right operand

    def interpret(self, env: Environment) -> bool:
        """! @brief Evaluates both operands, then applies the operation.

        @param env The environment in which to evaluate the operands.
        @return The result of the operation.
        @throws RoyalError if the operator is unknown.
        """
        a = self._left.interpret(env)

        if self._op == "or mayhap":
            return bool(a) or bool(self._right.interpret(env))

        if self._op == "and eke":
            return bool(a) and bool(self._right.interpret(env))

        raise RoyalError(f"Unknown logical operator '{self._op}'")

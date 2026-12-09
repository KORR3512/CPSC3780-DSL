"""! @file comparison.py
@brief AST node for comparing two numbers, or if a number is zero.
"""

from environment import Environment
from expression import Expression
from royal_error import RoyalError


class Comparison(Expression):
    """! @brief Compares two numbers occording to an operator, if there is only one number returns true on all except zero.
    Grammar: comparison = sum, [ relational_op, sum ]
    """

    def __init__(self, left: Expression, 
                op: str | None = None, 
                right: Expression | None = None,
                line: int = 0
                ) -> None:
        """! @brief Creates a comparison operation.
        @param left  Left operand.
        @param op    Operator: 
                    "should it be"            (* ==  *)
                    "should it not be"        (* !=  *)
                    "is superior to"          (* >   *)
                    "is inferior to"          (* <   *)
                    "may be superior to"      (* >=  *)
                    "may be inferior to"      (* <=  *)
        @param right Right operand.
        @throw Throws if only one of two 'op' and 'right' are present.
        """

        if op is None and right is not None:
            raise RoyalError("Missing operator", line)
        if op is not None and right is None:
            raise RoyalError("Missing operand", line)

        self._left = left    ##< left operand
        self._op = op        ##< operator character
        self._right = right  ##< right operand
        self._line = line    ##< line number of the comparison

    def interpret(self, env: Environment) -> bool:
        """! @brief Evaluates both operands, then applies the comparison.

        @param env The environment in which to evaluate the operands.
        @return The result of the comparison.
        @throw If th operator is not recognized.
        """
        if self._op is None:
            a = self._left.interpret(env)
            return a != 0
        else:
            a = self._left.interpret(env)
            b = self._right.interpret(env)
            if self._op == "should it be":
                return a == b
            if self._op == "should it not be":
                return a != b
            if self._op == "is superior to":
                return a > b
            if self._op == "is inferior to":
                return a < b
            if self._op == "may be superior to":
                return a >= b
            if self._op == "may be inferior to":
                return a <= b

            raise RoyalError(f"Unknown comparison operator '{self._op}'")

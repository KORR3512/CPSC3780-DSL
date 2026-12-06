"""! @package calc
@brief The interpreter for His Majesty's Programming Language.

The package keeps the name of the Calc starter it grew from. It has the
three stages every interpreter needs (lexer -> parser -> evaluator), with
the evaluator built on the Interpreter design pattern: one class per
grammar construct, each with interpret() (Expression) or execute()
(Statement), and an Environment passed through as the context.
"""


"""! @file main.py
@brief Entry point for the Calc starter interpreter. Run with
<tt>make run</tt>, or <tt>PYTHONPATH=src python3 src/project/main.py FILE</tt>.

Calc is a worked example of the three stages every project interpreter
needs (lexer -> parser -> evaluator) and of the Interpreter design pattern.
It deliberately supports very little, so that your group's own language
is not already written for you. It has no conditionals, loops, functions,
strings or booleans. Adding those is your job.

@par Grammar (EBNF)
@verbatim
   program     = { statement } ;
   statement   = declaration | assignment | print ;
   declaration = "let", identifier, "=", expression, ";" ;
   assignment  = identifier, "=", expression, ";" ;
   print       = "print", expression, ";" ;
   expression  = term, { ( "+" | "-" ), term } ;
   term        = factor, { ( "*" | "/" ), factor } ;
   factor      = number | identifier | "(", expression, ")" | "-", factor ;
   identifier  = letter, { letter | digit | "_" } ;
   number      = digit, { digit } ;
   comment     = "#", { any character except newline } ;   (ignored)
@endverbatim

Precedence: unary minus > * / > + - ; binary operators are left-associative.
All values are integers.
"""

import sys

from calc.calc_error import CalcError
from calc.environment import Environment
from calc.lexer import Lexer
from calc.parser import Parser


def read_file(path: str) -> str:
    """! @brief Reads an entire file into a string.
    @param path File to read.
    @return The file's contents.
    @throws CalcError if the file cannot be read.
    """
    try:
        with open(path, encoding="utf-8") as f:
            return f.read()
    except OSError:
        raise CalcError(f"Cannot open file '{path}'") from None


def main(argv: list[str]) -> int:
    """! @brief Runs a Calc program.
    @param argv Command-line arguments; argv[1] is the source file.
    @return 0 on success, 1 on any error.
    """
    if len(argv) != 2:
        print("Usage: python3 src/project/main.py <source-file>",
              file=sys.stderr)
        return 1
    try:
        source = read_file(argv[1])
        tokens = Lexer(source).tokenize()         # stage 1
        program = Parser(tokens).parse_program()  # stage 2
        program.run(Environment())                # stage 3
    except CalcError as e:
        print(f"Error: {e}", file=sys.stderr)
        return 1
    return 0


if __name__ == "__main__":
    sys.exit(main(sys.argv))

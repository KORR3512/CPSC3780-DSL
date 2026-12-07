"""! @file main.py
@brief Entry point for the His Majesty's Programming Language interpreter.
Run with <tt>make run FILE=programs/hello_world.hmpl</tt>, or
<tt>PYTHONPATH=src python3 src/project/main.py FILE</tt>.

The interpreter has three stages: the Lexer turns text into tokens, the
Parser builds an abstract syntax tree, and the tree evaluates itself
(the Interpreter design pattern) in an Environment.

The full grammar is in grammar.ebnf at the top of the repository.
"""

import sys
import threading

from calc.royal_error import RoyalError
from calc.environment import Environment
from calc.lexer import Lexer
from calc.parser import Parser

## Python stack depth allowed while running a program. Each call in the
## user's program uses several Python frames, so this is set high and the
## program runs on a thread with a large stack (see main()).
RECURSION_LIMIT = 60_000

## Stack size, in bytes, for the thread that runs the user's program.
STACK_SIZE = 512 * 1024 * 1024


def read_file(path: str) -> str:
    """! @brief Reads an entire file into a string.
    @param path File to read.
    @return The file's contents.
    @throws RoyalError if the file cannot be read.
    """
    try:
        with open(path, encoding="utf-8") as f:
            return f.read()
    except (OSError, UnicodeDecodeError):
        raise RoyalError(f"Cannot open file '{path}'") from None


def run_file(path: str) -> int:
    """! @brief Lexes, parses and runs one program, reporting any error.
    @param path The source file.
    @return 0 on success, 1 on any error.
    """
    try:
        source = read_file(path)
        tokens = Lexer(source).tokenize()         # stage 1
        program = Parser(tokens).parse_program()  # stage 2
        program.run(Environment())                # stage 3
    except RoyalError as e:
        sys.stdout.flush()
        print(f"Royal error! {e}", file=sys.stderr)
        return 1
    except RecursionError:
        sys.stdout.flush()
        print("Royal error! The king's patience is exhausted: recursion too "
              "deep (doth thy function ever stop calling itself?)",
              file=sys.stderr)
        return 1
    except Exception as e:  # pylint: disable=broad-exception-caught
        # A safety net: a bug in the interpreter must never show a Python
        # traceback to the user.
        sys.stdout.flush()
        print(f"Royal error! Internal interpreter error: {e}",
              file=sys.stderr)
        return 1
    return 0


def main(argv: list[str]) -> int:
    """! @brief Runs a program given on the command line.

    Deep recursion in the user's program needs a deep Python stack, so the
    program runs on a separate thread created with a large stack size.
    @param argv Command-line arguments; argv[1] is the source file.
    @return 0 on success, 1 on any error.
    """
    if len(argv) != 2:
        print("Usage: python3 src/project/main.py <source-file>",
              file=sys.stderr)
        return 1
    result = [1]
    sys.setrecursionlimit(RECURSION_LIMIT)
    threading.stack_size(STACK_SIZE)
    worker = threading.Thread(target=lambda: result.__setitem__(
        0, run_file(argv[1])))
    worker.start()
    worker.join()
    return result[0]


if __name__ == "__main__":
    sys.exit(main(sys.argv))


"""! @file program.py
@brief Root of the AST: a whole program.
"""

from environment import Environment
from statements.function_declaration import FunctionDeclaration
from expressions.function_call import FunctionCall
from statement import Statement


class Program:
    """! @brief A whole program: function declarations and top-level
    statements. Grammar: program

    Running a program:
      1. registers every function first, so a function may be called
         before (above) the place it is declared;
      2. runs the top-level statements in order in the global scope
         (this is where global variables are declared);
      3. if a function named main exists, calls it with no arguments.
    """

    ## Name of the function that is called automatically.
    MAIN = "main"

    def __init__(self, functions: list[FunctionDeclaration],
                 statements: list[Statement]) -> None:
        """! @brief Creates a program.
        @param functions  The program's function declarations.
        @param statements The program's top-level statements, in order.
        """
        self._functions = functions    ##< function declarations
        self._statements = statements  ##< top-level statements

    def run(self, env: Environment) -> None:
        """! @brief Runs the program.
        @param env The global environment.
        @throws RoyalError on any run-time error.
        """
        for function in self._functions:
            function.execute(env)
        for stmt in self._statements:
            stmt.execute(env)
        if env.has_function(self.MAIN):
            FunctionCall(self.MAIN, [], env.lookup_function(self.MAIN).line
                         ).call(env)


"""! @file royal_error.py
@brief Exception type for errors in the user's program (a "royal error").
"""

from typing import Optional


class RoyalError(Exception):
    """! @brief Error in the user's program: bad syntax, an undeclared
    variable, division by zero, a wrong number of arguments, and so on.

    main.py catches it and prints the message, so the interpreter never
    crashes with an unhandled Python exception.
    """

    def __init__(self, message: str, line: Optional[int] = None) -> None:
        """! @brief Creates an error.
        @param message Description shown to the user.
        @param line    Source line where the error happened, if known.
        """
        if line:
            message = f"line {line}: {message}"
        super().__init__(message)
        self.line = line  ##< source line of the error, or None


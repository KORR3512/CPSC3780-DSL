"""! @file calc_error.py
@brief Exception type for errors in the user's Calc program.
"""


class CalcError(Exception):
    """! @brief Error in the user's program (bad syntax, undeclared variable,
    division by zero).

    __main__ catches it and prints the message, so the interpreter never
    crashes with an unhandled Python exception.
    """

    def __init__(self, message: str) -> None:
        """! @brief Creates an error.
        @param message Description shown to the user.
        """
        super().__init__(message)

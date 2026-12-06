"""! @file return_signal.py
@brief Control-flow signal used to carry a "render" value out of a function.
"""


class ReturnSignal(Exception):
    """! @brief Raised by ReturnStatement and caught by FunctionCall.

    A render can sit deep inside loops and conditionals; raising an
    exception unwinds all of them at once and delivers the value to the
    function call that is waiting for it. It is never shown to the user.
    """

    def __init__(self, value: object) -> None:
        """! @brief Creates the signal.
        @param value The rendered value.
        """
        super().__init__("render")
        self.value = value  ##< the value being returned


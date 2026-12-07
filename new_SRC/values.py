"""! @file values.py
@brief Helpers shared by the AST nodes for working with run-time values.

The language has three kinds of value, each stored as a Python value:
  - count  (integer)  -> Python int
  - scroll (string)   -> Python str; a rune is a scroll of length 1
  - truth  (boolean)  -> Python bool, written Aye / Nay

Python's bool is a subclass of int, so these helpers compare with
<tt>type(v) is int</tt> rather than isinstance() to keep the two apart.
"""

from .royal_error import RoyalError

## Type keyword of the language -> description used in error messages.
TYPE_NAMES = {
    "count": "a count",
    "scroll": "a scroll",
    "truth": "a truth",
    "rune": "a rune",
}


def is_count(value: object) -> bool:
    """! @brief Tells whether a value is an integer (and not a boolean).
    @param value The value to test.
    @return True for a count.
    """
    return type(value) is int  # pylint: disable=unidiomatic-typecheck


def kind_of(value: object) -> str:
    """! @brief Names the language type of a value, for error messages.
    @param value A run-time value.
    @return "count", "scroll", "truth" or "nothing".
    """
    if isinstance(value, bool):
        return "truth"
    if is_count(value):
        return "count"
    if isinstance(value, str):
        return "scroll"
    return "nothing"


def to_text(value: object) -> str:
    """! @brief Converts a value to the text Hearye prints.
    @param value A run-time value.
    @return Aye/Nay for truths, the digits for counts, the text for scrolls.
    """
    if isinstance(value, bool):
        return "Aye" if value else "Nay"
    return str(value)


def is_true(value: object) -> bool:
    """! @brief Decides whether a condition holds.

    Every value that is not false counts as true. False values are Nay,
    the count 0 and the empty scroll "".
    @param value A run-time value.
    @return The value's truth.
    """
    if isinstance(value, bool):
        return value
    if is_count(value):
        return value != 0
    if isinstance(value, str):
        return value != ""
    return False


def matches_type(type_name: str, value: object) -> bool:
    """! @brief Tells whether a value fits a declared type.
    @param type_name One of count, scroll, truth, rune.
    @param value     A run-time value.
    @return True if the value may be stored under that type.
    """
    if type_name == "count":
        return is_count(value)
    if type_name == "scroll":
        return isinstance(value, str)
    if type_name == "truth":
        return isinstance(value, bool)
    if type_name == "rune":
        return isinstance(value, str) and len(value) == 1
    return True


def check_type(type_name: str | None, value: object, what: str,
               line: int) -> None:
    """! @brief Raises an error if a value does not fit a declared type.
    @param type_name Declared type, or None when no type was given.
    @param value     The value being stored.
    @param what      What is being stored, e.g. "variable 'x'".
    @param line      Source line for the error message.
    @throws RoyalError if the value has the wrong type.
    """
    if type_name is not None and not matches_type(type_name, value):
        raise RoyalError(
            f"{what} is {TYPE_NAMES[type_name]}, but was given "
            f"{to_text(value)!r} ({kind_of(value)})", line)


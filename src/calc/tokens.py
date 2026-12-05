"""! @file tokens.py
@brief Token types produced by the Lexer and consumed by the Parser.

(Named tokens.py rather than token.py, which would hide Python's own
standard-library module of that name.)
"""

from dataclasses import dataclass
from enum import Enum, auto


class TokenType(Enum):
    """! @brief The kinds of token the lexer can produce."""

    NUMBER = auto()       ##< integer literal, e.g. 42
    IDENTIFIER = auto()   ##< variable name, e.g. width
    LET = auto()          ##< keyword "let"
    PRINT = auto()        ##< keyword "print"
    PLUS = auto()         ##< "+"
    MINUS = auto()        ##< "-"
    STAR = auto()         ##< "*"
    SLASH = auto()        ##< "/"
    EQUALS = auto()       ##< "="
    LPAREN = auto()       ##< "("
    RPAREN = auto()       ##< ")"
    SEMICOLON = auto()    ##< ";"
    END_OF_FILE = auto()  ##< marks the end of the token stream


@dataclass(frozen=True)
class Token:
    """! @brief One token: its kind and the exact text it came from."""

    type: TokenType  ##< kind of token
    text: str        ##< source text of the token

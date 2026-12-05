"""! @file tokens.py
@brief Token types produced by the Lexer and consumed by the Parser.

(Named tokens.py rather than token.py, which would hide Python's own
standard-library module of that name.)
"""

from dataclasses import dataclass
from enum import Enum, auto


class TokenType(Enum):
    """! @brief The kinds of token the lexer can produce."""

    NUMBER = auto()
    STRING = auto()

    IDENTIFIER = auto()

    END_OF_FILE = auto()

    BEHOLD = auto()
    SHALL_BE = auto()
    HEARYE = auto()
    GIVETH = auto()
    TAKETH = auto()
    MULTIPLIEN = auto()
    DEVEN = auto()
    AYE = auto()
    NAY = auto()
    SHOULD_IT_BE_SO = auto()
    LEST_IT_BE = auto()
    YEA_THOUGH = auto()
    SHOULD_IT_BE = auto()
    SHOULD_IT_NOT_BE = auto()
    IS_SUPERIOR_TO = auto()
    IS_INFERIOR_TO = auto()
    MAY_BE_INFERIOR_TO = auto()
    MAY_BE_SUPERIOR_TO = auto()
    BY_ORDER_OF_THE_KING = auto()
    RENDER = auto()
    COUNT = auto()
    SCROLL = auto()
    RUNE = auto()

    LPAREN = auto()
    RPAREN = auto()
    LBRACE = auto()
    RBRACE = auto()
    COMMA = auto()
    SEMICOLON = auto()
    MINUS = auto()


@dataclass(frozen=True)
class Token:
    """! @brief One token: its kind and the exact text it came from."""

    type: TokenType  ##< kind of token
    text: str        ##< source text of the token

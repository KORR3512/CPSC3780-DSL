"""! @file tokens.py
@brief Token types produced by the Lexer and consumed by the Parser.

(Named tokens.py rather than token.py, which would hide Python's own
standard-library module of that name.)
"""

from dataclasses import dataclass
from enum import Enum, auto


class TokenType(Enum):
    """! @brief The kinds of token the lexer can produce."""

    # Literals and names
    NUMBER = auto()
    STRING = auto()
    IDENTIFIER = auto()
    AYE = auto()                   # true
    NAY = auto()                   # false

    # Statements
    BEHOLD = auto()                # declaration
    SHALL_BE = auto()              # = (and the end of a loop)
    HEARYE = auto()                # print
    SHOULD_IT_BE_SO = auto()       # if
    LEST_IT_BE = auto()            # else
    YEA_THOUGH = auto()            # while
    BY_ORDER_OF_THE_KING = auto()  # function declaration
    RENDER = auto()                # return

    # Types
    COUNT = auto()                 # integer
    SCROLL = auto()                # string
    TRUTH = auto()                 # boolean
    RUNE = auto()                  # single character

    # Arithmetic
    GIVETH = auto()                # +  (also string concatenation)
    TAKETH = auto()                # -
    MULTIPLIEN = auto()            # *
    DEVEN = auto()                 # /
    LEAVETH = auto()               # %

    # Relational
    SHOULD_IT_BE = auto()          # ==
    SHOULD_IT_NOT_BE = auto()      # !=
    IS_SUPERIOR_TO = auto()        # >
    IS_INFERIOR_TO = auto()        # <
    MAY_BE_INFERIOR_TO = auto()    # <=
    MAY_BE_SUPERIOR_TO = auto()    # >=

    # Logical
    AND_EKE = auto()               # and
    OR_MAYHAP = auto()             # or
    NARY = auto()                  # not

    # Strings
    MEASURE_OF = auto()            # length
    RUNE_OF = auto()               # character at ...
    AT = auto()                    # ... position

    # Punctuation
    LPAREN = auto()
    RPAREN = auto()
    LBRACE = auto()
    RBRACE = auto()
    COMMA = auto()
    SEMICOLON = auto()
    MINUS = auto()                 # unary minus

    END_OF_FILE = auto()


@dataclass(frozen=True)
class Token:
    """! @brief One token: its kind, the exact text it came from, and the
    line it started on (used in error messages)."""

    type: TokenType
    text: str        ##< source text of the token
    line: int = 0    ##< 1-based source line of the token


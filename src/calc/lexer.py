"""! @file lexer.py
@brief Stage 1 of the interpreter: turns source text into tokens.
"""

from .calc_error import CalcError
from .tokens import Token, TokenType

## Keywords and the token type each one produces.
KEYWORDS = {
    "behold": TokenType.BEHOLD,
    "shall be": TokenType.SHALL_BE,
    "Hearye": TokenType.HEARYE,
    "giveth": TokenType.GIVETH,
    "taketh": TokenType.TAKETH,
    "multiplien": TokenType.MULTIPLIEN,
    "aye": TokenType.AYE,
    "nay": TokenType.NAY,
    "should_it_be_so": TokenType.SHOULD_IT_BE_SO,
    "lest_it_be": TokenType.LEST_IT_BE,
    "yea_though": TokenType.YEA_THOUGH,
    "should_it_be": TokenType.SHOULD_IT_BE,
    "should_it_not_be": TokenType.SHOULD_IT_NOT_BE,
    "is_superior_to": TokenType.IS_SUPERIOR_TO,
    "is_inferior_to": TokenType.IS_INFERIOR_TO,
    "may_be_inferior_to": TokenType.MAY_BE_INFERIOR_TO,
    "may_be_superior_to": TokenType.MAY_BE_SUPERIOR_TO,
    "by_order_of_the_king": TokenType.BY_ORDER_OF_THE_KING,
    "render": TokenType.RENDER,
    "count": TokenType.COUNT,
    "scroll": TokenType.SCROLL,
    "rune": TokenType.RUNE
    }

## Single-character symbols and the token type each one produces.
SYMBOLS = {
    #"+": TokenType.PLUS,
    "-": TokenType.MINUS,
    #"*": TokenType.STAR,
    #"/": TokenType.SLASH,
    #"=": TokenType.EQUALS,
    "(": TokenType.LPAREN,
    ")": TokenType.RPAREN,
    ";": TokenType.SEMICOLON,
    "{": TokenType.LBRACE,
    "}": TokenType.RBRACE,
    ",": TokenType.COMMA
}


class Lexer:
    """! @brief Converts source text into a sequence of tokens."""

    def __init__(self, source: str) -> None:
        """! @brief Creates a lexer over a program.
        @param source The complete text of the program.
        """
        self._src = source  ##< the program text
        self._pos = 0       ##< index of the next character to examine

    def tokenize(self) -> list[Token]:
        """! @brief Scans the whole source.

        Whitespace is skipped, and a # starts a comment that runs to the end
        of the line.
        @return The tokens, ending with an END_OF_FILE token.
        @throws CalcError if an unrecognized character is found.
        """
        tokens: list[Token] = []
        while self._pos < len(self._src):
            c = self._src[self._pos]

            if c.isspace():
                self._pos += 1
            elif c == "aside":  # comment: skip to end of line
                while (self._pos < len(self._src)
                       and self._src[self._pos] != "\n"):
                    self._pos += 1
            elif c.isdigit():
                tokens.append(self._read_number())
            elif c.isalpha():
                tokens.append(self._read_word())
            else:
                tokens.append(self._read_symbol())
        tokens.append(Token(TokenType.END_OF_FILE, ""))
        return tokens

    def _read_number(self) -> Token:
        """! @brief Reads a run of digits.
        @return A NUMBER token.
        """
        start = self._pos
        while self._pos < len(self._src) and self._src[self._pos].isdigit():
            self._pos += 1
        return Token(TokenType.NUMBER, self._src[start:self._pos])

    def _read_word(self) -> Token:
        """! @brief Reads a word and decides whether it is a keyword or an
        identifier.
        @return A LET, PRINT or IDENTIFIER token.
        """
        start = self._pos
        while self._pos < len(self._src) and (
            self._src[self._pos].isalnum() or self._src[self._pos] == "_"
        ):
            self._pos += 1
        word = self._src[start:self._pos]
        return Token(KEYWORDS.get(word, TokenType.IDENTIFIER), word)

    def _read_symbol(self) -> Token:
        """! @brief Reads a single-character operator or punctuation mark.
        @return The matching token.
        @throws CalcError if the character is not part of the language.
        """
        c = self._src[self._pos]
        self._pos += 1
        if c not in SYMBOLS:
            raise CalcError(f"Unexpected character '{c}'")
        return Token(SYMBOLS[c], c)

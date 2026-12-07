"""! @file lexer.py
@brief Stage 1 of the interpreter: turns source text into tokens.
"""

from .royal_error import RoyalError
from .tokens import Token, TokenType

## Keywords, written in lower case, and the token each one produces.
## Many keywords are several words long ("shall be", "is superior to").
## Keywords are matched without regard to case, so "Hearye", "hearye" and
## "HEARYE" are the same keyword.
KEYWORDS = {
    "behold": TokenType.BEHOLD,
    "shall be": TokenType.SHALL_BE,
    "hearye": TokenType.HEARYE,
    "should it be so": TokenType.SHOULD_IT_BE_SO,
    "lest it be": TokenType.LEST_IT_BE,
    "yea though": TokenType.YEA_THOUGH,
    "by order of the king": TokenType.BY_ORDER_OF_THE_KING,
    "render": TokenType.RENDER,
    "count": TokenType.COUNT,
    "scroll": TokenType.SCROLL,
    "truth": TokenType.TRUTH,
    "rune": TokenType.RUNE,
    "aye": TokenType.AYE,
    "nay": TokenType.NAY,
    "giveth": TokenType.GIVETH,
    "taketh": TokenType.TAKETH,
    "multiplien": TokenType.MULTIPLIEN,
    "deven": TokenType.DEVEN,
    "leaveth": TokenType.LEAVETH,
    "should it be": TokenType.SHOULD_IT_BE,
    "should it not be": TokenType.SHOULD_IT_NOT_BE,
    "is superior to": TokenType.IS_SUPERIOR_TO,
    "is inferior to": TokenType.IS_INFERIOR_TO,
    "may be inferior to": TokenType.MAY_BE_INFERIOR_TO,
    "may be superior to": TokenType.MAY_BE_SUPERIOR_TO,
    "and eke": TokenType.AND_EKE,
    "or mayhap": TokenType.OR_MAYHAP,
    "nary": TokenType.NARY,
    "measure of": TokenType.MEASURE_OF,
    "rune of": TokenType.RUNE_OF,
    "at": TokenType.AT,
}

## The keywords split into words, longest first, so that the lexer always
## prefers the longest keyword that matches ("should it be so" before
## "should it be").
_PHRASES = sorted(((tuple(k.split()), t) for k, t in KEYWORDS.items()),
                  key=lambda p: len(p[0]), reverse=True)

## The word that starts a comment; the rest of the line is ignored.
COMMENT_WORD = "aside"

## Single-character symbols and the token type each one produces.
SYMBOLS = {
    "-": TokenType.MINUS,
    "(": TokenType.LPAREN,
    ")": TokenType.RPAREN,
    ";": TokenType.SEMICOLON,
    "{": TokenType.LBRACE,
    "}": TokenType.RBRACE,
    ",": TokenType.COMMA,
}

## Opening quote -> closing quote. Curly quotes are accepted because word
## processors often turn "..." into them.
QUOTES = {'"': '"', "“": "”", "”": "”"}

## Escape sequences allowed inside a scroll literal.
ESCAPES = {"n": "\n", "t": "\t", '"': '"', "\\": "\\"}


class Lexer:
    """! @brief Converts source text into a sequence of tokens.

    Words are read one at a time. When a word could begin a multi-word
    keyword, the lexer looks ahead at the following words (skipping the
    whitespace between them, including line breaks) and takes the longest
    keyword that matches. If none matches, the word is an identifier.
    """

    def __init__(self, source: str) -> None:
        """! @brief Creates a lexer over a program.
        @param source The complete text of the program.
        """
        self._src = source  ##< the program text
        self._pos = 0       ##< index of the next character to examine
        self._line = 1      ##< line number of _pos

    def tokenize(self) -> list[Token]:
        """! @brief Scans the whole source.

        Whitespace is skipped, and the word "aside" starts a comment that
        runs to the end of the line.
        @return The tokens, ending with an END_OF_FILE token.
        @throws RoyalError if an unrecognized character or an unterminated
        scroll is found.
        """
        tokens: list[Token] = []
        while self._pos < len(self._src):
            c = self._src[self._pos]
            if c == "\n":
                self._line += 1
                self._pos += 1
            elif c.isspace():
                self._pos += 1
            elif c.isdigit():
                tokens.append(self._read_number())
            elif c.isalpha() or c == "_":
                token = self._read_word()
                if token is not None:
                    tokens.append(token)
            elif c in QUOTES:
                tokens.append(self._read_string())
            else:
                tokens.append(self._read_symbol())
        tokens.append(Token(TokenType.END_OF_FILE, "end of file", self._line))
        return tokens

    def _read_number(self) -> Token:
        """! @brief Reads a run of digits.
        @return A NUMBER token.
        @throws RoyalError if letters follow the digits directly (e.g. 12ab).
        """
        start = self._pos
        while self._pos < len(self._src) and self._src[self._pos].isdigit():
            self._pos += 1
        if self._pos < len(self._src) and (self._src[self._pos].isalpha()
                                           or self._src[self._pos] == "_"):
            raise RoyalError("A name may not begin with a digit", self._line)
        return Token(TokenType.NUMBER, self._src[start:self._pos], self._line)

    def _word_at(self, pos: int) -> tuple[str, int]:
        """! @brief Reads the word (letters, digits, underscores) at a
        position.
        @param pos Index where the word starts.
        @return The word and the index just after it.
        """
        end = pos
        while end < len(self._src) and (self._src[end].isalnum()
                                        or self._src[end] == "_"):
            end += 1
        return self._src[pos:end], end

    def _read_word(self) -> Token | None:
        """! @brief Reads a keyword (possibly several words long), a comment,
        or an identifier.
        @return The token, or None if the word started a comment.
        """
        line = self._line
        first, end = self._word_at(self._pos)
        if first.lower() == COMMENT_WORD:
            while self._pos < len(self._src) and self._src[self._pos] != "\n":
                self._pos += 1
            return None
        for words, type_ in _PHRASES:
            if words[0] != first.lower():
                continue
            match_end = self._match_rest(end, words[1:])
            if match_end is not None:
                text = self._src[self._pos:match_end]
                self._line += text.count("\n")
                self._pos = match_end
                return Token(type_, " ".join(text.split()), line)
        self._pos = end
        return Token(TokenType.IDENTIFIER, first, line)

    def _match_rest(self, pos: int, words: tuple[str, ...]) -> int | None:
        """! @brief Checks whether the given words follow a position,
        separated by whitespace.
        @param pos   Index just after the first word of a keyword.
        @param words The remaining words of the keyword, in lower case.
        @return The index just after the last word, or None if they do not
        all match.
        """
        for word in words:
            start = pos
            while pos < len(self._src) and self._src[pos].isspace():
                pos += 1
            if pos == start:
                return None  # words must be separated by whitespace
            found, pos = self._word_at(pos)
            if found.lower() != word:
                return None
        return pos

    def _read_string(self) -> Token:
        """! @brief Reads a scroll literal between double quotes.

        Supports the escapes \\n, \\t, \\" and \\\\.
        @return A STRING token whose text is the scroll's contents.
        @throws RoyalError if the closing quote is missing.
        """
        line = self._line
        close = QUOTES[self._src[self._pos]]
        self._pos += 1
        chars: list[str] = []
        while True:
            if self._pos >= len(self._src) or self._src[self._pos] == "\n":
                raise RoyalError("Unterminated scroll: missing closing quote",
                                line)
            c = self._src[self._pos]
            self._pos += 1
            if c == close or (close == '"' and c == "”"):
                break
            if c == "\\" and self._pos < len(self._src):
                nxt = self._src[self._pos]
                if nxt not in ESCAPES:
                    raise RoyalError(f"Unknown escape '\\{nxt}' in scroll",
                                    line)
                chars.append(ESCAPES[nxt])
                self._pos += 1
            else:
                chars.append(c)
        return Token(TokenType.STRING, "".join(chars), line)

    def _read_symbol(self) -> Token:
        """! @brief Reads a single-character punctuation mark.
        @return The matching token.
        @throws RoyalError if the character is not part of the language.
        """
        c = self._src[self._pos]
        self._pos += 1
        if c not in SYMBOLS:
            hint = ""
            if c in "+*/%=<>!":
                hint = (" (His Majesty's tongue useth words such as giveth, "
                        "taketh, multiplien, deven, leaveth and shall be)")
            raise RoyalError(f"Unexpected character '{c}'{hint}", self._line)
        return Token(SYMBOLS[c], c, self._line)


"""! @file parser.py
@brief Stage 2 of the interpreter: builds the AST from the tokens.
"""

from .assignment import Assignment
from .binary_operation import BinaryOperation
from .calc_error import CalcError
from .declaration import Declaration
from .expression import Expression
from .negation import Negation
from .number_literal import NumberLiteral
from .print_statement import PrintStatement
from .program import Program
from .statement import Statement
from .tokens import Token, TokenType
from .variable_reference import VariableReference


class Parser:
    """! @brief Builds the AST from the tokens using recursive descent.

    There is one method per EBNF rule, and each method's body follows its rule:
    {...} becomes a while loop, | becomes an if/else on the current token,
    and a terminal becomes a call to _expect().
    """

    def __init__(self, tokens: list[Token]) -> None:
        """! @brief Creates a parser.
        @param tokens Tokens produced by the Lexer.
        """
        self._tokens = tokens  ##< the token stream
        self._pos = 0          ##< index of the current token

    def parse_program(self) -> Program:
        """! @brief Parses a whole program.
        Rule: <tt>program = { statement } ;</tt>
        @return The program's AST.
        @throws CalcError on a syntax error.
        """
        statements: list[Statement] = []
        while self._peek().type != TokenType.END_OF_FILE:
            statements.append(self._parse_statement())
        return Program(statements)

    def _peek(self) -> Token:
        """! @brief Looks at the current token without consuming it.
        @return The current token.
        """
        return self._tokens[self._pos]

    def _advance(self) -> Token:
        """! @brief Consumes the current token.
        @return The token that was consumed.
        """
        token = self._tokens[self._pos]
        self._pos += 1
        return token

    def _expect(self, type_: TokenType, what: str) -> Token:
        """! @brief Consumes the current token if it has the expected type.
        @param type_ The token type required here.
        @param what  Description of what was expected, for the error message.
        @return The token that was consumed.
        @throws CalcError if the current token has a different type.
        """
        if self._peek().type != type_:
            raise CalcError(
                f"Syntax error: expected {what} but found '{self._peek().text}'"
            )
        return self._advance()

    def _parse_statement(self) -> Statement:
        """! @brief Parses one statement.
        Rule: <tt>statement = declaration | assignment | print ;</tt>
        @return The statement's AST node.
        @throws CalcError on a syntax error.
        """
        if self._peek().type == TokenType.LET:  # declaration
            self._advance()
            name = self._expect(TokenType.IDENTIFIER, "a variable name").text
            self._expect(TokenType.EQUALS, "'='")
            value = self._parse_expression()
            self._expect(TokenType.SEMICOLON, "';'")
            return Declaration(name, value)
        if self._peek().type == TokenType.PRINT:  # print
            self._advance()
            value = self._parse_expression()
            self._expect(TokenType.SEMICOLON, "';'")
            return PrintStatement(value)
        if self._peek().type == TokenType.IDENTIFIER:  # assignment
            name = self._advance().text
            self._expect(TokenType.EQUALS, "'='")
            value = self._parse_expression()
            self._expect(TokenType.SEMICOLON, "';'")
            return Assignment(name, value)
        raise CalcError(
            f"Syntax error: unexpected '{self._peek().text}' "
            "at start of statement"
        )

    def _parse_expression(self) -> Expression:
        """! @brief Parses addition and subtraction.
        Rule: <tt>expression = term, { ( "+" | "-" ), term } ;</tt>

        Building the tree inside the loop makes the operators left-associative.
        @return The expression's AST node.
        """
        left = self._parse_term()
        while self._peek().type in (TokenType.PLUS, TokenType.MINUS):
            op = self._advance().text
            right = self._parse_term()
            left = BinaryOperation(left, op, right)
        return left

    def _parse_term(self) -> Expression:
        """! @brief Parses multiplication and division.
        Rule: <tt>term = factor, { ( "*" | "/" ), factor } ;</tt>

        Because _parse_expression() calls _parse_term(), * and / bind tighter
        than + and -.
        @return The term's AST node.
        """
        left = self._parse_factor()
        while self._peek().type in (TokenType.STAR, TokenType.SLASH):
            op = self._advance().text
            right = self._parse_factor()
            left = BinaryOperation(left, op, right)
        return left

    def _parse_factor(self) -> Expression:
        """! @brief Parses a single operand.
        Rule: <tt>factor = number | identifier | "(", expression, ")"
        | "-", factor ;</tt>
        @return The factor's AST node.
        @throws CalcError if no valid operand is found.
        """
        t = self._peek()
        if t.type == TokenType.NUMBER:
            self._advance()
            return NumberLiteral(int(t.text))
        if t.type == TokenType.IDENTIFIER:
            self._advance()
            return VariableReference(t.text)
        if t.type == TokenType.LPAREN:
            self._advance()
            inner = self._parse_expression()
            self._expect(TokenType.RPAREN, "')'")
            return inner
        if t.type == TokenType.MINUS:
            self._advance()
            return Negation(self._parse_factor())
        raise CalcError(
            "Syntax error: expected a number, variable or '(' but found "
            f"'{t.text}'"
        )

"""! @file parser.py
@brief Stage 2 of the interpreter: builds the AST from the tokens.
"""

from typing import Optional

# Overall classes
from royal_error import RoyalError
from expression import Expression
from statement import Statement
from tokens import Token, TokenType
from program import Program

# Implmented
from statements.if_statement import IfStatement
from statements.print_statement import PrintStatement
from statements.while_loop import WhileLoop
from statements.block import Block
from statements.assignment import Assignment
from statements.declaration import Declaration
from statements.char_at import CharAt
from statements.return_statement import ReturnStatement
from statements.function_declaration import FunctionDeclaration
from statements.call_statement import CallStatement

from expressions.variable_reference import VariableReference
from expressions.binary_operation import BinaryOperation
from expressions.string_literal import StringLiteral
from expressions.boolean_literal import BooleanLiteral
from expressions.number_literal import NumberLiteral
from expressions.negation import Negation
from expressions.function_call import FunctionCall
from expressions.comparison import Comparison
from expressions.logical_operation import LogicalOperation
from expressions.logical_not import LogicalNot

# Statements and expressions that need implementation
from .string_length import StringLength


T = TokenType

## Type keywords and the type name each one stands for.
TYPES = {T.COUNT: "count", T.SCROLL: "scroll", T.TRUTH: "truth",
         T.RUNE: "rune"}

## Relational operator tokens.
RELATIONAL = (T.SHOULD_IT_BE, T.SHOULD_IT_NOT_BE, T.IS_SUPERIOR_TO,
              T.IS_INFERIOR_TO, T.MAY_BE_SUPERIOR_TO, T.MAY_BE_INFERIOR_TO)


class Parser:
    """! @brief Builds the AST from the tokens using recursive descent.

    There is one method per EBNF rule in grammar.ebnf, and each method's
    body follows its rule: {...} becomes a while loop, [...] becomes an if,
    | becomes an if/else on the current token, and a terminal becomes a
    call to _expect(). Operator precedence comes from the chain of calls:
    disjunction -> conjunction -> negation -> comparison -> sum -> term ->
    unary -> factor, lowest precedence first.
    """

    def __init__(self, tokens: list[Token]) -> None:
        """! @brief Creates a parser.
        @param tokens Tokens produced by the Lexer.
        """
        self._tokens = tokens  ##< the token stream
        self._pos = 0          ##< index of the current token
        self._in_function = False  ##< True while parsing a function body

    # ------------------------------------------------------------ helpers

    def _peek(self, ahead: int = 0) -> Token:
        """! @brief Looks at a token without consuming it.
        @param ahead How many tokens past the current one to look.
        @return That token (END_OF_FILE if past the end).
        """
        index = min(self._pos + ahead, len(self._tokens) - 1)
        return self._tokens[index]

    def _advance(self) -> Token:
        """! @brief Consumes the current token.
        @return The token that was consumed.
        """
        token = self._tokens[self._pos]
        if token.type != T.END_OF_FILE:
            self._pos += 1
        return token

    def _error(self, expected: str,
               line: Optional[int] = None) -> RoyalError:
        """! @brief Builds a syntax error at the current token.
        @param expected What was expected here.
        @param line     Line to report; defaults to the current token's.
        @return The error, ready to raise.
        """
        t = self._peek()
        found = "the end of the file" if t.type == T.END_OF_FILE \
            else f"'{t.text}'"
        return RoyalError(f"Syntax error: expected {expected} but found "
                         f"{found}", line or t.line)

    def _expect(self, type_: TokenType, what: str) -> Token:
        """! @brief Consumes the current token if it has the expected type.
        @param type_ The token type required here.
        @param what  Description of what was expected, for the error message.
        @return The token that was consumed.
        @throws RoyalError if the current token has a different type.
        """
        if self._peek().type != type_:
            line = None
            if type_ == T.SEMICOLON and self._pos > 0:
                # A missing ';' belongs on the line of the token before it.
                line = self._tokens[self._pos - 1].line
            raise self._error(what, line)
        return self._advance()

    def _optional_type(self) -> Optional[str]:
        """! @brief Reads a type keyword if one is next.
        Rule: <tt>type = "count" | "scroll" | "truth" | "rune" ;</tt>
        @return The type name, or None if there is no type keyword.
        """
        if self._peek().type in TYPES:
            return TYPES[self._advance().type]
        return None

    # ---------------------------------------------------------- program

    def parse_program(self) -> Program:
        """! @brief Parses a whole program.
        Rule: <tt>program = { function_declaration | statement } ;</tt>
        @return The program's AST.
        @throws RoyalError on a syntax error.
        """
        functions: list[FunctionDeclaration] = []
        statements: list[Statement] = []
        while self._peek().type != T.END_OF_FILE:
            if self._peek().type == T.BY_ORDER_OF_THE_KING:
                functions.append(self._parse_function())
            else:
                statements.append(self._parse_statement())
        return Program(functions, statements)

    def _parse_function(self) -> FunctionDeclaration:
        """! @brief Parses a function declaration.
        Rule: <tt>function_declaration = "by order of the king", [ type ],
        identifier, "(", [ parameter_list ], ")", block ;</tt>
        @return The declaration.
        """
        line = self._advance().line
        return_type = self._optional_type()
        name = self._expect(T.IDENTIFIER, "a function name").text
        self._expect(T.LPAREN, "'(' after the function name")
        params: list[tuple[Optional[str], str]] = []
        if self._peek().type != T.RPAREN:
            params.append(self._parse_parameter())
            while self._peek().type == T.COMMA:
                self._advance()
                params.append(self._parse_parameter())
        names = [p[1] for p in params]
        for p in names:
            if names.count(p) > 1:
                raise RoyalError(f"Parameter '{p}' is named twice in "
                                f"function '{name}'", line)
        self._expect(T.RPAREN, "')' or ',' in the parameter list")
        self._in_function = True
        body = self._parse_block()
        self._in_function = False
        return FunctionDeclaration(return_type, name, params, body, line)

    def _parse_parameter(self) -> tuple[Optional[str], str]:
        """! @brief Parses one parameter.
        Rule: <tt>parameter = [ type ], identifier ;</tt>
        @return (type or None, name).
        """
        type_name = self._optional_type()
        return type_name, self._expect(T.IDENTIFIER, "a parameter name").text

    def _parse_block(self) -> Block:
        """! @brief Parses statements between braces.
        Rule: <tt>block = "{", { statement }, "}" ;</tt>
        @return The block.
        """
        self._expect(T.LBRACE, "'{'")
        statements: list[Statement] = []
        while self._peek().type not in (T.RBRACE, T.END_OF_FILE):
            if self._peek().type == T.BY_ORDER_OF_THE_KING:
                raise RoyalError("Functions may only be decreed at the top "
                                "level, not inside a block", self._peek().line)
            statements.append(self._parse_statement())
        self._expect(T.RBRACE, "'}' to close the block")
        return Block(statements)

    # -------------------------------------------------------- statements

    def _parse_statement(self) -> Statement:
        """! @brief Parses one statement.
        Rule: <tt>statement = declaration | assignment | print | while_loop
        | if_statement | return | call_statement ;</tt>
        @return The statement's AST node.
        @throws RoyalError on a syntax error.
        """
        t = self._peek()
        if t.type == T.BEHOLD:
            return self._parse_declaration()
        if t.type == T.HEARYE:
            self._advance()
            value = self._parse_expression()
            self._expect(T.SEMICOLON, "';' after the Hearye")
            return PrintStatement(value)
        if t.type == T.SHOULD_IT_BE_SO:
            return self._parse_if()
        if t.type == T.YEA_THOUGH:
            return self._parse_while()
        if t.type == T.RENDER:
            return self._parse_return()
        if t.type == T.IDENTIFIER and self._peek(1).type == T.LPAREN:
            call = self._parse_call()
            self._expect(T.SEMICOLON, "';' after the call")
            return CallStatement(call)
        if t.type == T.IDENTIFIER:
            name = self._advance().text
            self._expect(T.SHALL_BE, f"'shall be' after '{name}'")
            value = self._parse_expression()
            self._expect(T.SEMICOLON, "';' after the assignment")
            return Assignment(name, value, t.line)
        if t.type == T.LEST_IT_BE:
            raise RoyalError("'Lest it be' must follow the '}' of a "
                            "'Should it be so'", t.line)
        raise self._error("a statement (behold, Hearye, Should it be so, "
                          "yea though, render, an assignment or a call)")

    def _parse_declaration(self) -> Declaration:
        """! @brief Parses a declaration.
        Rule: <tt>declaration = "behold", [ type ], identifier, "shall be",
        expression, ";" ;</tt>
        @return The declaration.
        """
        line = self._advance().line
        type_name = self._optional_type()
        name = self._expect(T.IDENTIFIER, "a variable name").text
        self._expect(T.SHALL_BE, "'shall be' (every variable needeth an "
                     "initial value)")
        value = self._parse_expression()
        self._expect(T.SEMICOLON, "';' after the declaration")
        return Declaration(type_name, name, value, line)

    def _parse_if(self) -> IfStatement:
        """! @brief Parses a conditional with optional else-if and else
        parts.
        Rule: <tt>if_statement = "should it be so", expression, block,
        [ "lest it be", ( if_statement | block ) ] ;</tt>
        @return The conditional.
        """
        self._advance()
        condition = self._parse_expression()
        then_branch = self._parse_block()
        else_branch: Optional[Statement] = None
        if self._peek().type == T.LEST_IT_BE:
            self._advance()
            if self._peek().type == T.SHOULD_IT_BE_SO:
                else_branch = self._parse_if()
            else:
                else_branch = self._parse_block()
        return IfStatement(condition, then_branch, else_branch)

    def _parse_while(self) -> WhileLoop:
        """! @brief Parses a loop.
        Rule: <tt>while_loop = "yea though", expression, block,
        [ "shall be" ] ;</tt>
        @return The loop.
        """
        self._advance()
        condition = self._parse_expression()
        body = self._parse_block()
        if self._peek().type == T.SHALL_BE:  # optional closing words
            self._advance()
            if self._peek().type == T.SEMICOLON:
                self._advance()
        return WhileLoop(condition, body)

    def _parse_return(self) -> ReturnStatement:
        """! @brief Parses a return.
        Rule: <tt>return = "render", expression, ";" ;</tt>
        @return The return statement.
        @throws RoyalError if used outside a function.
        """
        t = self._advance()
        if not self._in_function:
            raise RoyalError("'render' may only be used inside a function",
                            t.line)
        value = self._parse_expression()
        self._expect(T.SEMICOLON, "';' after the render")
        return ReturnStatement(value)

    def _parse_call(self) -> FunctionCall:
        """! @brief Parses a function call.
        Rule: <tt>function_call = identifier, "(", [ argument_list ], ")"
        ;</tt> and <tt>argument_list = expression, { ",", expression }
        ;</tt>
        @return The call.
        """
        t = self._advance()
        self._expect(T.LPAREN, "'('")
        args: list[Expression] = []
        if self._peek().type != T.RPAREN:
            args.append(self._parse_expression())
            while self._peek().type == T.COMMA:
                self._advance()
                args.append(self._parse_expression())
        self._expect(T.RPAREN, "')' or ',' in the argument list")
        return FunctionCall(t.text, args, t.line)

    # ------------------------------------------------------- expressions

    def _parse_expression(self) -> Expression:
        """! @brief Parses an expression.
        Rule: <tt>expression = disjunction ;</tt>
        @return The expression's AST node.
        """
        return self._parse_disjunction()

    def _parse_disjunction(self) -> Expression:
        """! @brief Parses logical or.
        Rule: <tt>disjunction = conjunction, { "or mayhap", conjunction }
        ;</tt>
        @return The AST node.
        """
        left = self._parse_conjunction()
        while self._peek().type == T.OR_MAYHAP:
            self._advance()
            left = LogicalOperation(left, "or mayhap",
                                    self._parse_conjunction())
        return left

    def _parse_conjunction(self) -> Expression:
        """! @brief Parses logical and.
        Rule: <tt>conjunction = negation, { "and eke", negation } ;</tt>
        @return The AST node.
        """
        left = self._parse_negation()
        while self._peek().type == T.AND_EKE:
            self._advance()
            left = LogicalOperation(left, "and eke", self._parse_negation())
        return left

    def _parse_negation(self) -> Expression:
        """! @brief Parses logical not.
        Rule: <tt>negation = "nary", negation | comparison ;</tt>
        @return The AST node.
        """
        if self._peek().type == T.NARY:
            self._advance()
            return LogicalNot(self._parse_negation())
        return self._parse_comparison()

    def _parse_comparison(self) -> Expression:
        """! @brief Parses an optional relational operator. Comparisons do
        not chain: <tt>a is inferior to b is inferior to c</tt> is an error.
        Rule: <tt>comparison = sum, [ relational_operator, sum ] ;</tt>
        @return The AST node.
        """
        left = self._parse_sum()
        if self._peek().type in RELATIONAL:
            t = self._advance()
            left = Comparison(left, t.text.lower(), self._parse_sum(), t.line)
            if self._peek().type in RELATIONAL:
                raise RoyalError("Comparisons may not be chained; join them "
                                "with 'and eke'", self._peek().line)
        return left

    def _parse_sum(self) -> Expression:
        """! @brief Parses addition and subtraction.
        Rule: <tt>sum = term, { ( "giveth" | "taketh" ), term } ;</tt>

        Building the tree inside the loop makes the operators
        left-associative.
        @return The AST node.
        """
        left = self._parse_term()
        while self._peek().type in (T.GIVETH, T.TAKETH):
            t = self._advance()
            left = BinaryOperation(left, t.text.lower(), self._parse_term(),
                                   t.line)
        return left

    def _parse_term(self) -> Expression:
        """! @brief Parses multiplication, division and remainder.
        Rule: <tt>term = unary, { ( "multiplien" | "deven" | "leaveth" ),
        unary } ;</tt>
        @return The AST node.
        """
        left = self._parse_unary()
        while self._peek().type in (T.MULTIPLIEN, T.DEVEN, T.LEAVETH):
            t = self._advance()
            left = BinaryOperation(left, t.text.lower(), self._parse_unary(),
                                   t.line)
        return left

    def _parse_unary(self) -> Expression:
        """! @brief Parses unary minus.
        Rule: <tt>unary = "-", unary | factor ;</tt>
        @return The AST node.
        """
        if self._peek().type == T.MINUS:
            t = self._advance()
            return Negation(self._parse_unary(), t.line)
        return self._parse_factor()

    def _parse_factor(self) -> Expression:
        """! @brief Parses a single operand.
        Rule: <tt>factor = number | string | boolean | function_call
        | identifier | "(", expression, ")" | "measure of", factor
        | "rune of", factor, "at", factor ;</tt>
        @return The AST node.
        @throws RoyalError if no valid operand is found.
        """
        t = self._peek()
        if t.type == T.NUMBER:
            self._advance()
            return NumberLiteral(int(t.text))
        if t.type == T.STRING:
            self._advance()
            return StringLiteral(t.text)
        if t.type in (T.AYE, T.NAY):
            self._advance()
            return BooleanLiteral(t.type == T.AYE)
        if t.type == T.IDENTIFIER and self._peek(1).type == T.LPAREN:
            return self._parse_call()
        if t.type == T.IDENTIFIER:
            self._advance()
            return VariableReference(t.text, t.line)
        if t.type == T.LPAREN:
            self._advance()
            inner = self._parse_expression()
            self._expect(T.RPAREN, "')'")
            return inner
        if t.type == T.MEASURE_OF:
            self._advance()
            return StringLength(self._parse_factor(), t.line)
        if t.type == T.RUNE_OF:
            self._advance()
            scroll = self._parse_factor()
            self._expect(T.AT, "'at' after 'rune of ...'")
            return CharAt(scroll, self._parse_factor(), t.line)
        raise self._error("a value (a number, scroll, Aye/Nay, variable, "
                          "call or '(')")


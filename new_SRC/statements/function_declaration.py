from typing import Optional
from environment import Environment
from statement import Statement
from statements.block import Block


class FunctionDeclaration(Statement):

    def __init__(self, return_type: Optional[str],
                 name: str,
                 params: list[tuple[Optional[str], str]],
                 body: Block,
                 line: int) -> None:

        self.return_type = return_type
        self.name = name
        self.params = params
        self.body = body
        self.line = line

    def execute(self, env: Environment) -> None:
        env.define_function(self)
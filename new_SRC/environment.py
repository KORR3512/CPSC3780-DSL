"""! @file environment.py
@brief Variable bindings: the "context" of the Interpreter pattern.
"""

from __future__ import annotations

from typing import TYPE_CHECKING, Optional

from royal_error import RoyalError
from values import check_type

if TYPE_CHECKING:
    from statements.function_declaration import FunctionDeclaration


class Environment:
    """! @brief One scope of variables, linked to the scope around it.

    Every interpret() and execute() call receives an Environment, so any AST
    node can read or change variables. This is the Context role in the
    Interpreter pattern.

    Scopes form a chain through @c parent:
      - the global scope holds variables declared outside any function, and
        every function of the program;
      - each function call gets a fresh scope whose parent is the global
        scope (not the caller's), so a function sees only its parameters,
        its own locals and the globals. Because every call has its own
        scope, recursion works: each call has its own copy of its locals;
      - each block <tt>{ ... }</tt> gets a fresh scope whose parent is the
        enclosing scope, so a variable declared inside a block disappears
        when the block ends and never overwrites an outer one.

    Lookup and assignment walk outward along the chain until they find the
    name. Declaration always creates the name in the innermost scope, so it
    shadows (and does not change) a variable of the same name further out.
    """

    def __init__(self, parent: Optional[Environment] = None) -> None:
        """! @brief Creates an empty scope.
        @param parent The enclosing scope, or None for the global scope.
        """
        self._parent = parent                       ##< enclosing scope
        self._vars: dict[str, object] = {}          ##< name to value
        self._types: dict[str, Optional[str]] = {}  ##< name to declared type
        ## function name to declaration (used in the global scope only)
        self._functions: dict[str, FunctionDeclaration] = {}

    def global_scope(self) -> Environment:
        """! @brief Finds the outermost scope.
        @return The global scope.
        """
        env = self
        while env._parent is not None:
            env = env._parent
        return env

    def _find(self, name: str) -> Optional[Environment]:
        """! @brief Finds the innermost scope that holds a variable.
        @param name Variable name.
        @return That scope, or None if the name is not declared anywhere.
        """
        env: Optional[Environment] = self
        while env is not None:
            if name in env._vars:
                return env
            env = env._parent
        return None

    def define(self, name: str, value: object, type_name: Optional[str] = None,
               line: int = 0) -> None:
        """! @brief Creates a new variable in this scope.
        @param name      Variable name.
        @param value     Initial value.
        @param type_name Declared type (count, scroll, truth, rune) or None.
        @param line      Source line, for error messages.
        @throws RoyalError if the name is already declared in this scope, or
        the value does not fit the declared type.
        """
        if name in self._vars:
            raise RoyalError(
                f"'{name}' hath already been declared in this scope", line)
        check_type(type_name, value, f"Variable '{name}'", line)
        self._vars[name] = value
        self._types[name] = type_name

    def assign(self, name: str, value: object, line: int = 0) -> None:
        """! @brief Changes an existing variable in the nearest scope that
        holds it.
        @param name  Variable name.
        @param value New value.
        @param line  Source line, for error messages.
        @throws RoyalError if the variable is not declared, or the value does
        not fit its declared type.
        """
        env = self._find(name)
        if env is None:
            raise RoyalError(
                f"Cannot assign to '{name}': no such variable hath been "
                "declared (use 'behold' first)", line)
        check_type(env._types[name], value, f"Variable '{name}'", line)
        env._vars[name] = value

    def lookup(self, name: str, line: int = 0) -> object:
        """! @brief Looks up a variable.
        @param name Variable name.
        @param line Source line, for error messages.
        @return The variable's current value.
        @throws RoyalError if the variable is not declared.
        """
        env = self._find(name)
        if env is None:
            raise RoyalError(f"Undeclared variable '{name}'", line)
        return env._vars[name]

    def define_function(self, function: FunctionDeclaration) -> None:
        """! @brief Registers a function in the global scope.
        @param function The function's declaration.
        @throws RoyalError if a function of that name already exists.
        """
        functions = self.global_scope()._functions
        if function.name in functions:
            raise RoyalError(
                f"The king hath already decreed a function named "
                f"'{function.name}'", function.line)
        functions[function.name] = function

    def lookup_function(self, name: str,
                        line: int = 0) -> FunctionDeclaration:
        """! @brief Finds a function by name.
        @param name Function name.
        @param line Source line, for error messages.
        @return The function's declaration.
        @throws RoyalError if no such function exists.
        """
        functions = self.global_scope()._functions
        if name not in functions:
            raise RoyalError(f"No function named '{name}' hath been decreed",
                            line)
        return functions[name]

    def has_function(self, name: str) -> bool:
        """! @brief Tells whether a function exists.
        @param name Function name.
        @return True if the program declares it.
        """
        return name in self.global_scope()._functions


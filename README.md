# His Majesty's Programming Language

A small interpreted language with medieval keywords, written in Python for
CPSC 3780. Programs use the `.mj` file extension.

## Running a program

Needs Python 3.10 or newer. From this folder:

```
python3 new_SRC/main.py new_SRC/test_files/helloWorld.mj
```

or, with make:

```
make run FILE=new_SRC/test_files/fact.mj
```

## Make targets

| Command      | What it does                                                   |
|--------------|----------------------------------------------------------------|
| `make run`   | Runs one program (`FILE=...`, default hello world)             |
| `make demos` | Runs the five demo programs                                    |
| `make test`  | Runs every `tests/*.mj` and compares it with its `.expected`   |
| `make clean` | Deletes `__pycache__` folders                                  |

## Layout

- `grammar.ebnf`: the full grammar.
- `new_SRC/`: the interpreter.
  - `main.py`: entry point (lexer, then parser, then run).
  - `lexer.py`, `tokens.py`: turn source text into tokens.
  - `parser.py`: builds the syntax tree.
  - `expressions/`, `statements/`: one class per grammar construct
    (Interpreter design pattern).
  - `environment.py`: variable and function scopes.
  - `values.py`: type names, type checks and printing of values.
  - `project/`, `test_files/`: example programs.
- `tests/`: one `.mj` program and one `.expected` output per test case.
- `src/`: an older, unfinished version built on the Calc starter. It is
  not used.

## Demo programs

| Program                           | Shows                                     |
|-----------------------------------|-------------------------------------------|
| `project/helloWorld.mj`           | Output, scrolls                           |
| `test_files/odd_or_even.mj`       | `leaveth` (remainder), if / else          |
| `project/fact.mj`                 | Functions, recursion, negative input      |
| `project/max_char.mj`             | `measure of`, `rune of ... at`, loops     |
| `project/fascinating.mj`          | Everything together                       |

## Language at a glance

```
aside This is a comment.
behold count n shall be 5;                 aside declare (count, scroll, rune, truth)
n shall be n giveth 1;                     aside assign; giveth taketh multiplien deven leaveth
Hearye "n is " giveth n;                   aside print; giveth also joins scrolls

Should it be so n is superior to 3 { ... }
Lest it be should it be so n should it be 3 { ... }
Lest it be { ... }

yea though n is inferior to 10 { n shall be n giveth 1; } shall be;

By order of the king count square(count x) { render x multiplien x; }
By order of the king count main() { Hearye square(4); render 0; }
```

Comparisons: `should it be`, `should it not be`, `is superior to`,
`is inferior to`, `may be superior to`, `may be inferior to`.
Logic: `and eke`, `or mayhap`, `nary`. Booleans: `Aye`, `Nay`.
Keywords are not case sensitive. Top-level statements run first, then `main()`.

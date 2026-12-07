import sys
from pathlib import Path

# add <repo>/src to the module search path (Claude)
sys.path.insert(0, str(Path(__file__).resolve().parents[2] / "src"))
# Claude

from exp_grammar import *
from ast_printer import AstPrinter
from token import Token
from type_token import TokenType



if __name__ == "__main__":
    def tok(ttype, lexeme): # calling this function on each 
        return Token(ttype, lexeme, None, 1)

# AI
    test_suite = [
            # 1. -(12 + 3.5) * 4 / (10 - 2)
            Binary(
                Binary(
                    Unary(tok(TokenType.MINUS, "-"),
                        Grouping(Binary(Literal(12), tok(TokenType.PLUS, "+"), Literal(3.5)))),
                    tok(TokenType.STAR, "*"),
                    Literal(4),
                ),
                tok(TokenType.F_SLASH, "/"),
                Grouping(Binary(Literal(10), tok(TokenType.MINUS, "-"), Literal(2))),
            ),
# AI
            # 2. 1 < 2 == 3 <= 4 != (5 > 6 == 7 >= 8)
            Binary(
                Binary(
                    Binary(Literal(1), tok(TokenType.LESS, "<"), Literal(2)),
                    tok(TokenType.EQUAL_EQUAL, "=="),
                    Binary(Literal(3), tok(TokenType.LESS_EQUAL, "<="), Literal(4)),
                ),
                tok(TokenType.EXCL_EQUAL, "!="),
                Binary(
                    Binary(Literal(5), tok(TokenType.GREATER, ">"), Literal(6)),
                    tok(TokenType.EQUAL_EQUAL, "=="),
                    Binary(Literal(7), tok(TokenType.GREATER_EQUAL, ">="), Literal(8)),
                ),
            ),

            # 3. !(nau == false) == (true != "lox")
            Binary(
                Unary(tok(TokenType.EXCL, "!"),
                    Grouping(Binary(Literal(None), tok(TokenType.EQUAL_EQUAL, "=="), Literal(False)))),
                tok(TokenType.EQUAL_EQUAL, "=="),
                Grouping(Binary(Literal(True), tok(TokenType.EXCL_EQUAL, "!="), Literal("lox"))),
            ),
        ]

printer = AstPrinter()
for i, tree in enumerate(test_suite, 1):
    print(f"Example {i}: {printer.print(tree)}")
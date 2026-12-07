import sys 

from exp_grammar import *
from token import Token
from type_token import TokenType

class AstPrinter(ExpVisitor):
    def print(self, expr: Expr):
        return expr.accept(self)


    def parenthesize(self, name, *exprs):
        fragments = []
        fragments.append('(')
        fragments.append(name)
        for expr in exprs:
            fragments.append(' ')
            fragments.append(expr.accept(self))
        fragments.append(')')   # append last due to closing parenthesis

        return ''.join(fragments)
    
# AI
    def visit_literal(self, expr): # this is so the print isn't defined by python's rules but mine
        value = expr.value
        if value is None: 
            return "nau"
        if value is True: 
            return "true"
        if value is False: 
            return "false"
        if isinstance(value, str):
            return '"' + value + '"'
        return str(value)
# AI
    def visit_unary(self, expr):
        return self.parenthesize(expr.operator.lexeme, expr.right)

    def visit_binary(self, expr):
            return self.parenthesize(expr.operator.lexeme, expr.left, expr.right)

    def visit_grouping(self, expr):
        return self.parenthesize("group", expr.expression)

if __name__ == "__main__": # below, a test print
    # AI
    tree = Binary(
        Unary(Token(TokenType.MINUS, "-", None, 1), Literal(123)),
        Token(TokenType.STAR, "*", None, 1),
        Grouping(Literal(45.67)),
    )
    # AI
    print(AstPrinter().print(tree))   # (* (- 123) (group 45.67))
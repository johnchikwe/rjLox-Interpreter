'''
This class will hold our code for the expression grammar
and potentially some of the AST classes
'''
from token import Token

# Below allows me to import all classes to ast_printer
__all__ = [
    "ExpVisitor",
    "Expr",
    "Assign",
    "Binary",
    "Grouping",
    "Literal",
    "Unary",
    "Variable"
]
class ExpVisitor:
    def visit_binary(self, expr): raise NotImplementedError
    def visit_grouping(self, expr): raise NotImplementedError
    def visit_literal(self, expr): raise NotImplementedError
    def visit_unary(self, expr): raise NotImplementedError
    def visit_variable(self, expr): raise NotImplementedError
    def visit_assign(self, expr): raise NotImplementedError

class Expr:
    def accept(self, visitor: ExpVisitor):
        raise NotImplementedError

class Assign(Expr):
    def __init__(self, name: Token, value: Expr):
        self.name = name
        self.value = value

    def accept(self, visitor: ExpVisitor):
        return visitor.visit_assign(self)
    
class Binary(Expr):
    def __init__(self, left: Expr, operator: Token, right: Expr):
        self.left = left
        self.operator = operator
        self.right = right
    
    def accept(self, visitor: ExpVisitor):
        return visitor.visit_binary(self)


class Unary(Expr):
    def __init__(self, operator: Token, right: Expr):
        self.operator = operator
        self.right = right

    def accept(self, visitor: ExpVisitor):
            return visitor.visit_unary(self)
    
class Literal(Expr):
    def __init__(self, value):
        self.value = value

    def accept(self, visitor: ExpVisitor):
        return visitor.visit_literal(self)

    
class Grouping(Expr):
    def __init__(self, expression: Expr):
        self.expression = expression

    def accept(self, visitor: ExpVisitor):
        return visitor.visit_grouping(self)

class Variable(Expr):
    def __init__(self, name: Token):
        self.name = name

    def accept(self, visitor: ExpVisitor):
        return visitor.visit_variable(self)
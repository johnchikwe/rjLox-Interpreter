from type_token import TokenType


class Token:
    
    def __init__(self, type: TokenType, lexeme, literal, line):
        # stores type, lexeme, literal, and line as public attributes.
        self.type = type
        self.lexeme = lexeme
        self.literal = literal
        self.line = line
        

    def __str__(self):
        # returns a string containing the type, lexeme, and literal.
        return f"Type: {self.type} Lexeme: {self.lexeme} Literal {self.literal}"

    
    def __repr__(self):
        args = f'{self.type}, {self.lexeme}, {self.literal}, {self.line}'
        return f'{self.__class__.__name__}({args})'
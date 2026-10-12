from error_manager import ErrorManager
from token import Token
from type_token import TokenType as t_type


class Scanner:
    keywords = {

        'class': t_type.CLASS,
        'and': t_type.AND,
        'if': t_type.IF,
        'or': t_type.OR,
        'for': t_type.FOR,
        'until': t_type.UNTIL,
        'nau': t_type.NAU,
        'else': t_type.ELSE,
        'false': t_type.FALSE,
        'true': t_type.TRUE,
        'procs': t_type.PROCS,
        'print': t_type.PRINT,
        'var': t_type.VAR,
        'this': t_type.THIS,
        'super': t_type.SUPER,




    }
    def __init__(self, source):
        self.source = source
        # TODO: initialize the scanner's state.
        self.start = 0
        self.current = 0
        self.line = 1
        self.tokens = []

    def scan_tokens(self): # MIGHT NEED SOME HELPER FUNCTIONS HERE LIKE IN BOOK
        """Return a list of Token objects, ending with one EOF token.

        Report lexical errors through ErrorHandler.error(line, message).
        Scanning begins at line 1. Ignore whitespace and // comments.

        """
        while not self.is_end():
            self.start = self.current
            self.scan_token()

            # TODO: Remember that you must add an EOF token here once you reach the end of the scanning
            # TODO: Also, make sure to call scan_token() inside this function
        self.tokens.append(Token(t_type.EOF, '', None, self.line))
        return self.tokens  # returning the final list of tokens after scan
            


    def scan_token(self): # helper class that maps each individual character
        ch = self.advance
        if   ch == '(': self.add_token(t_type.LEFT_PAREN)
        elif ch == ')': self.add_token(t_type.RIGHT_PAREN)
        elif ch == '{': self.add_token(t_type.LEFT_BRACE)
        elif ch == '}': self.add_token(t_type.RIGHT_BRACE)
        elif ch == ',': self.add_token(t_type.COMMA)
        elif ch == '.': self.add_token(t_type.DOT)
        elif ch == '-': self.add_token(t_type.MINUS)
        elif ch == '+': self.add_token(t_type.PLUS)
        elif ch == ';': self.add_token(t_type.SEMICOLON)
        elif ch == '*': self.add_token(t_type.STAR)

        elif ch == '!':
            # TODO: More integrated logic with what happens with >, <, =
            pass

    '''
    Below, there will be more functions, but is_alpha and is_digit are the starters
    for simplicity
    '''

    def is_alpha(self, ch):
        return 'a' <= ch <= 'z' or 'A' <= ch <= 'Z' or ch == '_'

    def is_digit(self, ch):
         return '0' <= ch <= '9'

    def advance(self):
        self.current += 1
        return self.source[self.current-1]
        

    def is_end(self):
        '''
        below will be true if current spot is greater than entire length of file 
        '''
        return bool(self.current >= len(self.source)) # need to be the length

    def add_token(self, type: t_type, literal=None):
        text = self.source[self.start:self.current]
        self.tokens.append(Token(type, text, literal, self.line))
    

class Interpreter: 
    # TODO: Define meaning of the tokens you wish to have. 
    pass
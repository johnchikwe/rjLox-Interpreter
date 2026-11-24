from error_manager import ErrorManager
from token import Token
from type_token import TokenType as t_type


class Scanner: # if identifier matches any of these keys in dictionary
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
        ch = self.advance()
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
            if self.match('='): self.add_token(t_type.EXCL_EQUAL)
            else:               self.add_token(t_type.EXCL)
        elif ch == '=':
            if self.match('='): self.add_token(t_type.EQUAL_EQUAL)
            else:               self.add_token(t_type.EQUAL)
        elif ch == '<':
            if self.match('='): self.add_token(t_type.LESS_EQUAL)
            else:               self.add_token(t_type.LESS)
        elif ch == '>':
            if self.match('='): self.add_token(t_type.GREATER_EQUAL)
            else:               self.add_token(t_type.GREATER)
        elif ch == '/':
            if self.math('/'): # commenting logic
                while self.peek() != '\n' and not self.is_end():
                    self.advance()
            else:
                self.add_token(t_type.F_SLASH)
        elif ch in (' ', '\r', '\t'): 
            #ignoring whitespace
            pass
        elif ch == '\n': self.line += 1
        elif ch == '"': self.string() # --> enter string logic
        elif ch == "'": 
            ErrorManager.error(self.line, "Strings must have double quotes.")
        elif self.is_digit(ch): self.number() # number logic
        elif self.is_alpha(ch): self.identifier()
        else:
            ErrorManager.error(self.line, 'Unexpected character.') # TODO: implement error logic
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

    def peek(self):
        if self.current >= len(self.source):
            return '\0'
        return self.source[self.current]

    def peek_next(self):
        if self.current + 1 >= len(self.source):
            return '\0'
        return self.source[self.current + 1]

    def is_end(self):
        '''
        below will be true if current spot is greater than entire length of file 
        '''
        return bool(self.current >= len(self.source)) # need to be the length

    def match(self, expected: str):
        if self.is_at_end(): return False
        if self.source[self.current] != expected:
            return False

        self.current += 1
        return True

    def add_token(self, type: t_type, literal=None):
        text = self.source[self.start:self.current]
        self.tokens.append(Token(type, text, literal, self.line))

    def string(self): # handles string literal side
        
        while self.peek() != '"' and not self.is_end():  # the goal is to go from the starting quote to the end quote and to add everything in between
            if self.peek() == '\n':
                self.line += 1
            self.advance
        if self.is_end():
            ErrorManager.error(self.line, 'String Unterminated')
            return

        self.advance()

        # Trimming surrounding quotes
        value = self.source[self.start+1 : self.current-1]
        self.add_token(t_type.STRING, value) # adding the string literal

    def number(self):  # for number literals
        while self.is_digit(self.peek()):
            self.advance()

        # Look for fractional part.
        if self.peek() == '.' and self.is_digit(self.peek_next()):
            # Consume the '.'
            self.advance()

            while self.is_digit(self.peek()):
                self.advance()

        self.add_token(t_type.NUMBER, float(self.source[self.start:self.current]))

    def identifier(self):  # for identifier literals
        while self.is_alpha(self.peek()):
            self.advance()

        normal_text = self.source[self.start:self.current]
        type = self.keywords.get(normal_text, t_type.IDENTIFIER)
        self.add_token(type)

    
# use hard coded nodes to generate the tree
# the nodes will be custom class(s).
class Interpreter: 
    # TODO: Define meaning of the tokens you wish to have. 
    pass
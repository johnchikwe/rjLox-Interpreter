
from enum import Enum

'''
For sake of time and starting, this will be empty for now
'''

# EXCL is !
# PROCS = process (for our functions)
# NAU will be None

'''
Remember that STAR will be your multiplication, so it's assigned the multiplication function if there's numbers surrounding
but this is for the AST
'''
TokenType = Enum(
    'TokenType', 
    [
        'LEFT_PAREN', 'RIGHT_PAREN', 'LEFT_BRACE', 'RIGHT_BRACE',
        'COMMA', 'DOT', 'MINUS', 'PLUS', 'SEMICOLON', 'F_SLASH', 'STAR',
        'EXCL', 'EXCL_EQUAL',
        'EQUAL', 'EQUAL_EQUAL',
        'GREATER', 'GREATER_EQUAL',
        'LESS', 'LESS_EQUAL',
        'IDENTIFIER', 'STRING', 'NUMBER',
        'AND', 'CLASS', 'ELSE', 'FALSE', 'PROCS', 'FOR', 'IF', 'NAU', 'OR',
        'PRINT', 'RETURN', 'SUPER', 'THIS', 'TRUE', 'VAR', 'UNTIL',
        'EOF'
        

    ]
)


# a = {3, 4, 3, 2}
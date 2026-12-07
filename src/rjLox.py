import sys
from scanner import Scanner

from error_manager import ErrorManager

# Entry Point --> Main class and function
# This will be written using lox and for reminder, the report should be inside of 
# You're implementing a custom language using the language python with the lox framework

'''
Lox's syntax is a member of the c family

Make interactive mode where user can type directly into terminal
'''


# print ("List of arguments: {sys.argv}")


# there needs to be more for below but 
class rjLox: 

    def run(self, source):
        ErrorManager.is_error = False
        for token in Scanner(source).scan_tokens():
          print(token)

    def run_file(self, path): # should be ran if len of arg is 2
        with open(path, encoding="utf-8") as source_file:
           self.run(source_file.read())
        return 65 if ErrorManager.had_error else 0

    def run_prompt(self): #repl mode for when length of argument is 1
      while True:
        try:
          source = input("> ") # this is displayed in cmd line terminal as prompt for user
        except (EOFError, KeyboardInterrupt):
          print()
          return 0
        self.run(source)



def main():
  lox = rjLox()
  if len(sys.argv) > 2:
    print("Usage: python test/lab1/jLox.py")
    sys.exit(64)
  elif len(sys.argv) == 2:
     lox.run_file(sys.argv[1]) # When executing script file
  else:
    lox.run_prompt()

  
if __name__ == "__main__":
    sys.exit(main())
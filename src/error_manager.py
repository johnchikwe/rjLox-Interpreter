import sys


class ErrorManager:
    is_error = False


    @staticmethod # this method is defined inside class that doesn't operate an instance or class itself
    def error(line, message):
        ErrorManager.report(line, "", message)

    @staticmethod
    def report(line, where, message):
        print(f"[line {line} Error{where}: {message}]")
        ErrorManager.had_error = True


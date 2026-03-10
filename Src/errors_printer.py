from colorama import Fore, Style
import sys


class ErrorsPrinter:
    @staticmethod
    def print_error(message: str) -> None:
        print(f"{Fore.RED}Error: {Fore.YELLOW}{message}{Style.RESET_ALL}",
              file=sys.stderr)

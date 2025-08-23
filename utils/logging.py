from colorama import Fore, Style


def success_print(msg):
    print(Fore.GREEN + msg + Style.RESET_ALL)


def error_print(msg):
    print(Fore.RED + msg + Style.RESET_ALL)


def warning_print(msg):
    print(Fore.YELLOW + msg + Style.RESET_ALL)
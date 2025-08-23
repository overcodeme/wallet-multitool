from colorama import Fore, Style
from utils.logging import error_print
import os


def menu():
    choice_dict = {}
    while True:
        os.system('cls' if os.name == 'nt' else 'clear')
        print(Fore.BLUE + '1. Ethereum' + Style.RESET_ALL)
        print(Fore.BLUE + '2. Solana' + Style.RESET_ALL)
        try:
            blockchain_choice = int(input('>> '))

            if blockchain_choice == 1:
                choice_dict['blockchain'] = 'EVM'
            elif blockchain_choice == 2:
                choice_dict['blockchain'] = 'Solana'
            else:
                raise ValueError()
        except ValueError:
            error_print('Wrong option!')
            input()
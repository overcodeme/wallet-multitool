from colorama import Fore, Style
from utils.logging import error_print, warning_print
from utils.files_manager import save_json, load_json
import os


evm_data, sol_data = load_json('data/evm_data.json'), load_json('data/sol_data.json')
def main_menu():
    choice_dict = {}
    while True:
        os.system('cls' if os.name == 'nt' else 'clear')
        print(Fore.BLUE + '1. Ethereum' + Style.RESET_ALL)
        print(Fore.BLUE + '2. Solana' + Style.RESET_ALL)
        try:
            print()
            blockchain_choice = int(input('>> '))

            if blockchain_choice == 1:
                choice_dict['blockchain'] = 'Ethereum'
                blockchain_menu(evm_data)
            elif blockchain_choice == 2:
                choice_dict['blockchain'] = 'Solana'
                blockchain_menu(sol_data)
            else:
                raise ValueError()
            
            
        except ValueError:
            error_print('Wrong option!')
            input("Press ENTER to continue")
        except KeyboardInterrupt:
            warning_print('Soft was finished')


def blockchain_menu(blockchain_data: dict):
    while True:
        os.system('cls' if os.name == 'nt' else 'clear')
        chains = [c for c in blockchain_data.keys()]
        print(Fore.LIGHTCYAN_EX + '1. Add new chain' + Style.RESET_ALL)
        for idx, chain in enumerate(chains, start=2):
            print(Fore.BLUE + f'{idx}. {chain}' + Style.RESET_ALL)
        print(Fore.LIGHTCYAN_EX + f'{len(blockchain_data) + 2}. Back' + Style.RESET_ALL)
        try:
            print()
            chain_choice = int(input('>> '))

            if chain_choice == 1:
                pass
            elif chain_choice == len(blockchain_data) + 2:
                pass
            elif 1 < chain_choice < len(blockchain_data) + 2:
                pass
            else:
                raise ValueError()
            

        except ValueError:
            error_print('Wrong option')
            input("Press ENTER to continue")
        except KeyboardInterrupt:
            pass
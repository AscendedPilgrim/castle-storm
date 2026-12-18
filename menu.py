import os
from logo import TITLE_BANNER

def main_menu():
    menu_active:bool = True
    message:str = ''
    while menu_active == True:
        os.system('clear')
        print(TITLE_BANNER)
        print('Welcome to Castle Storm.\n\n      MAIN MENU')
        choice = input('Please select an option,\n1. New Game\n2. Continue(WIP)\n3. Quit\n>>')
        match choice:
            case "1":
                message = 'First option was selected'
            case "2":
                message = 'Second option was selected, this is a Work In Progress!!'
            case "3":
                message = 'Quitting the application'
                menu_active = False
            case _:
                message = 'Option does not exist, please select an existing option'

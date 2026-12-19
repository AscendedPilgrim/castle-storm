import os
import time
from characters import select_character, create_character
from logo import TITLE_BANNER

def main_menu():
    menu_active:bool = True
    message:str = ''
    while menu_active == True:
        os.system('clear')
        print(TITLE_BANNER)
        print('Welcome to Castle Storm.\n\n      MAIN MENU')
        if message != '':
            print(message)
        choice = input('Please select an option,\n1. New Game\n2. Continue(WIP)\n3. Quit\n>>')
        match choice:
            case "1":
                char_choice = select_character()
                player = create_character(char_choice)
                print(player.name)
                break
            case "2":
                message = 'Second option was selected, this is a Work In Progress!!'
            case "3":
                print('Quitting the application')
                time.sleep(3)
                menu_active = False
            case _:
                message = 'Option does not exist, please select an existing option'

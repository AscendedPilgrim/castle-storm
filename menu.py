import os

def main_menu():
    menu_active:bool = True
    while menu_active == True:
        os.system('clear')
        print('Welcome to Castle Storm.')
        choice = input('\nPlease select an option,\n1. New Game\n2. Continue(WIP)\n3. Quit\n>>')
        match choice:
            case "1":
                print("First option was selected")
            case "2":
                print("Second option was selected, this is a Work In Progress!!")
            case "3":
                print("Quitting the application")
                menu_active = False
            case _:
                print("Option does not exist, please select an existing option")
    
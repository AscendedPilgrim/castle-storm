import os
from game.world import rooms
#from game.engine import process_action

def game_loop(hero) -> None:
    game_active:bool = True
    message:str = ''
    action:str = ''
    while game_active:
        os.system('clear')
        if message != '':
            print(f'Last action: {message}')
        action = input('What would you like to do?\n>>')
        if action.strip().lower() in ('q', 'quit'):
            game_active = quit_menu()
        else:
            message = 'Action invalid, please input a valid action'

def quit_menu() -> bool:
    quit_active:bool = True
    while quit_active:
        quit_input:str = input('Are you sure you want to quit? Y/N\n>>')
        if quit_input.strip().lower() == 'y':
            quit_active = False
            return False
        elif quit_input == 'n':
            quit_active = False
            return True
        else:
            print('Invalid entry, please try again')

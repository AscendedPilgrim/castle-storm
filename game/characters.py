import os
from game.player import Player

def select_character() -> Player:
    character_menu_active:bool = True
    message:str = ''
    while character_menu_active:
        os.system('clear')
        print('Please select your character from the below list.')
        if message != '':
            print(message)
        print('1. Baelon, the Warrior\n2. Devlan, a Ranger\n3. Gwydion, the Wizard\n4. Back')
        char_input:str = input('>>')
        if char_input in ['1', '2', '3']:
            character_menu_active = False
            return char_input
        if char_input == '4':
            character_menu_active = False
        else:
            message = 'Invalid input, please try again'

def create_character(option) -> Player:
    match option:
        case '1':
            return Player('Baelon', 'Warrior', '2H Axe')
        case '2':
            return Player('Devlan', 'Ranger', 'Bow')
        case '3':
            return Player('Gwydion', 'Wizard', 'Fireball')

def load_character() -> Player:
    pass
        

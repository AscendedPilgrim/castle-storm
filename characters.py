import os

def select_character():
    character_menu_active:bool = True
    message:str = ''
    while character_menu_active:
        os.system('clear')
        print('Please select your character from the below list.')
        if message != '':
            print(message)
        print('1. Warrior\n2. Ranger\n3. Wizard\n4. Back')
        char_input:str = input('>>')
        match char_input:
            case '1':
                print('You have selected the Warrior')
            case '2':
                print('You have selected the Ranger')
            case '3':
                print('You have selectd the Wizard')
            case '4':
                character_menu_active = False
                break
            case _:
                message = 'Invalid option. Please try again'
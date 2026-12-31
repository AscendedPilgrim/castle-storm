import os
from game.engine import process_action
from game.world import Room

def game_loop(game_state) -> None:
    game_active:bool = True
    message:str = ''
    action:str = ''
    while game_active:
        os.system('clear')
        action = action_menu(game_state, message)
        if action.strip().lower() in ['q', 'quit']:
            game_active = quit_menu()
            if game_active == True:
                message = 'Quit cancelled'
        else:
            message = process_action(game_state, action)

def quit_menu() -> bool:
    quit_active:bool = True
    while quit_active:
        quit_input:str = input('Are you sure you want to quit? Y/N\n>>')
        if quit_input.strip().lower() == 'y':
            quit_active = False
            return False
        elif quit_input.strip().lower() == 'n':
            quit_active = False
            return True
        else:
            print('Invalid entry, please try again')

def action_menu(game_state, message):
    # Display room description
    current_room:Room = game_state.current_room
    print(current_room.description)

    # Display hero status
    print(f'{game_state.hero.name}\'s status - Health: {game_state.hero.health}, Mana: {game_state.hero.mana}')

    # Builds available directions into start of action list. 
    # action_list:str = f'Move: ({current_room.directions[0][0]}){current_room.directions[0][1:]}'
    # if len(current_room.directions) > 1:
    #     for each in current_room.directions[1:]:
    #         action_list += f', ({each[0]}){each[1:]}'

    action_list:str = current_room.move_prompt

    # Display any enemies - "You see {enemy} in the room"
    if current_room.enemies != []:
        enemy_list:str = ", ".join(current_room.enemies)
        print(f'You see a {enemy_list} in the room')
        action_list += f'; Attack: {", ".join(current_room.enemies)}'

    # Display any items - If searched then "You find: list"
    if current_room.searched == True and current_room.items:
        print(f'You have found: {", ".join(current_room.items)}')
        action_list += f'; Pick up: {", ".join(current_room.items)}'
    elif current_room.searched == False:
        action_list += '; Search'   
    # Display previous action
    if message != '':
        print(message)

    # Request for action
    print('What would you like to do?')

    # List of available actions - Move: {list directions}, If enemy then Attack: enemy
    action_list += '; (inv)entory; (Q)uit'
    print(action_list)

    # Do action
    action:str = input('>>')

    # Return what action was done.
    return action
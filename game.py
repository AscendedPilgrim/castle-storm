from world import rooms
import os

def game_loop(hero):
    game_active:bool = True
    action:str = ''
    while game_active:
        os.system('clear')
        room = rooms[hero.location] #No type just yet. Need to figure that one out. May need to just import Rooms
        print(room.description)
        available_directions:str[str] = room.directions
        print(f'Available actions are: {available_directions}, (q)uit')
        action = input('What would you like to do?\n>>')
        if action == 'q':
            quit_check:str = input('Are you sure you want to quit? Y/N\n>>')
            if quit_check.strip().lower() == 'y':
                game_active = False
            
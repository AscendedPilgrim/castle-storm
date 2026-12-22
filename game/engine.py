from game.player import Player
from game.world import rooms

def process_action(game_state, action:str) -> str:
    action = action.strip().lower()
    if action in ['n', 'north', 'e', 'east', 's', 'south', 'w', 'west', 'u', 'up', 'd', 'down']:
        return move_location(game_state, action)
    if action in ['a', 'attack']:
        attack(game_state)
    if action == 'search':
        search_room(game_state)
    if action[0:7] == 'pick up':
        pickup_item(game_state)
    else:
        return 'Invalid action'

def move_location(game_state, direction) -> str:
    # Validations to check if the direction exists in the room. 
    current_room = game_state.current_room
    if direction in current_room.connections:
        game_state.hero.location = current_room.connections[direction]    
        return 'Player has moved'
    else:
        return 'Invalid direction'

def attack(game_state) -> str:
    return 'Hero attacked'

def search_room(game_state) -> str:
    return 'Hero searched the room'

def pickup_item(game_state) -> str:
    return 'Hero picked up item'
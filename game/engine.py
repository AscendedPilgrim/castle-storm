from game.player import Player
from game.world import rooms

def process_action(hero:Player, action:str) -> str:
    action = action.lower()
    if action in ['n', 'north', 'e', 'east', 's', 'south', 'w', 'west', 'u', 'up', 'd', 'down']:
        move_location(hero, action)
    if action == 'a' | 'attack':
        attack()
    if action == 'search':
        search_room()
    if action[0:7] == 'pick up':
        pickup_item()
    else:
        return 'Invalid action'

def move_location(hero, direction) -> str:    
    return 'Player has moved'

def attack(hero, target) -> str:
    return 'Hero attacked'

def search_room() -> str:
    return 'Hero searched the room'

def pickup_item(hero, item) -> str:
    return 'Hero picked up item'
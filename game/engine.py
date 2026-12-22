from game.player import Player
from game.world import rooms

def process_action(hero:Player, action:str) -> str:
    action = action.lower()
    return 'No action taken'

def move_location(hero, target) -> None:    
    pass
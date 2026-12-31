from game.player import Player
from game.world import rooms

def process_action(game_state, action:str) -> str:
    action = action.strip().lower()
    if action in ['n', 'north', 'e', 'east', 's', 'south', 'w', 'west', 'u', 'up', 'd', 'down']:
        return move_location(game_state, action)
    if action in ['a', 'attack']:
        return attack(game_state)
    if action == 'search':
        return search_room(game_state)
    if action[0:7] == 'pick up':
        return pickup_item(game_state)
    if action in ['inv', 'inventory']:
        return check_inventory(game_state)
    if action[0:4] == 'use ':
        return use_item(game_state, action[4:])
    else:
        return 'Invalid action'

def move_location(game_state, direction) -> str:
    # Validations to check if the direction exists in the room. 
    current_room = game_state.current_room
    if direction[0] in current_room.connections:
        game_state.hero.location = current_room.connections[direction[0]]
        direction_name:str = direction
        if len(direction_name) < 2:
            match direction_name:
                case 'n':
                    direction_name = 'north'
                case 's':
                    direction_name = 'south'
                case 'w':
                    direction_name = 'west'
                case 'e':
                    direction_name = 'east'
                case 'u':
                    direction_name = 'up'
                case 'd':
                    direction_name = 'down'
        return f'You have moved {direction_name}'
    else:
        return 'Invalid direction'

def attack(game_state) -> str:
    return 'Hero attacked'

def search_room(game_state) -> str:
    current_room:str = game_state.current_room
    if getattr(current_room, 'enemies', []):
        return 'There are enemies in this room. You cannot search it yet'
    if current_room.searched == True:
        return 'You have already searched this room'
    else:
        current_room.searched = True
        return 'You search the room'

def pickup_item(game_state) -> str:
    return 'Hero picked up item'

def use_item(game_state, item) -> str:
    inventory:list[str] = [item.lower() for item in game_state.hero.inventory]
    item = item.lower()
    item_index:int = 0
    message:str = ''
    if item in inventory:
        item_index = inventory.index(item)
        if item == 'health potion':
            heal_hero(game_state)
            message = 'You have used a health potion'
        elif item == 'mana potion':
            recharge_hero(game_state)
            message = 'You have used a mana potion'
        del game_state.hero.inventory[item_index]
        return message
    else:
        return 'No such item exists' 

def check_inventory(game_state) -> str:
    inventory:list[str] = game_state.hero.inventory
    return f'You have the following in your inventory: {", ".join(inventory)}'

def heal_hero(game_state):
    current_health:int = game_state.hero.health
    current_health += 50
    if current_health > 100:
        current_health = 100
    game_state.hero.health = current_health

def recharge_hero(game_state):
    current_mana:int = game_state.hero.mana
    current_mana += 100
    if current_mana > 200:
        current_mana = 200
    game_state.hero.mana = current_mana
import unittest
from unittest.mock import patch
from game.player import Player
from game.world import Room
from game.state import GameState
from game.engine import process_action

class TestEngine(unittest.TestCase):
    def setUp(self):
        self.hero = Player("Test Hero", "Tester", "Fireball")
        self.hero.location = "Test Room"
        self.hero.inventory = ['health potion', 'mana potion']
        self.rooms = {
            "Test Room": Room(
            name = 'Test Room 1',
            description = 'Test Room',
            directions = ['north', 'south'],
            connections = {'n': 'Test Room 2', 's': 'south'},
            enemies = [],
            searched = False
            ), 
            "Test Room 2": Room(
                name = 'Test Room 2',
                description = 'Test Room',
                directions = ['north', 'south', 'west'],
                connections = {'n': 'north', 's': 'Test Room 1', 'w': 'west'},
                enemies = [],
                searched = False
            )
        }
        self.state = GameState(hero=self.hero, rooms=self.rooms)

    def test_action_move_single_letter(self):
        result_message:str = process_action(self.state, 'n')
        self.assertEqual(result_message, 'You have moved north')

    def test_action_move_full_direction(self):
        result_message:str = process_action(self.state, 'north')
        self.assertEqual(result_message, 'You have moved north')

    def test_action_move_invalid_direction(self):
        result_message:str = process_action(self.state, 'east')
        self.assertEqual(result_message, 'Invalid direction')

    def test_action_invalid_command(self):
        result_message:str = process_action(self.state, 'walking')
        self.assertEqual(result_message, 'Invalid action')

    def test_action_search_room(self):
        result_message:str = process_action(self.state, 'search')
        self.assertEqual(result_message, 'You search the room')

    def test_action_search_room_already_searched(self):
        self.state.current_room.searched = True
        result_message:str = process_action(self.state, 'search')
        self.assertEqual(result_message, 'You have already searched this room')

    def test_action_search_room_enemy(self):
        pass

    def test_action_pickup(self):
        pass

    def test_action_pickup_no_search(self):
        pass

    def test_action_check_inventory(self):
        result_message:str = process_action(self.state, 'inv')
        self.assertEqual(result_message, 'You have the following in your inventory: health potion, mana potion')

    def test_action_use_item_health_potion_healing(self):
        self.hero.health = 34
        result_message:str = process_action(self.state, 'use health potion')
        self.assertEqual(result_message, 'You have used a health potion')
        self.assertEqual(self.hero.health, 84)

    def test_action_use_item_health_potion_already_max(self):
        self.hero.health = 100
        result_message:str = process_action(self.state, 'use health potion')
        self.assertEqual(result_message, 'You have used a health potion')
        self.assertEqual(self.hero.health, 100)

    def test_action_use_item_health_potion_almost_max(self):
        self.hero.health = 80
        result_message:str = process_action(self.state, 'use health potion')
        self.assertEqual(result_message, 'You have used a health potion')
        self.assertEqual(self.hero.health, 100)

    def test_action_use_item_mana_potion_recharging(self):
        self.hero.mana = 66
        result_message:str = process_action(self.state, 'use mana potion')
        self.assertEqual(result_message, 'You have used a mana potion')
        self.assertEqual(self.hero.mana, 166)

    def test_action_use_item_mana_potion_mana_maxed(self):
        self.hero.mana = 200
        result_message:str = process_action(self.state, 'use mana potion')
        self.assertEqual(result_message, 'You have used a mana potion')
        self.assertEqual(self.hero.mana, 200)

    def test_action_use_item_mana_potion_almost_maxed(self):
        self.hero.mana = 150
        result_message:str = process_action(self.state, 'use mana potion')
        self.assertEqual(result_message, 'You have used a mana potion')
        self.assertEqual(self.hero.mana, 200)

    def test_action_use_item_not_in_inventory(self):
        self.hero.inventory = ['health potion']
        result_message:str = process_action(self.state, 'use mana potion')
        self.assertEqual(result_message, 'No such item exists')

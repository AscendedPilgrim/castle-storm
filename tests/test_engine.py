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
        self.hero.inventory = ['Health Potion', 'Mana Potion']
        self.rooms = {
            "Test Room": Room(
            name = 'Test Room 1',
            description= 'Test Room',
            directions= ['north', 'south'],
            connections= {'n': 'Test Room 2', 's': 'south'},
            enemy='',
            searched=False
            ), 
            "Test Room 2": Room(
                name = 'Test Room 2',
                description= 'Test Room',
                directions= ['north', 'south', 'west'],
                connections= {'n': 'north', 's': 'Test Room 1', 'w': 'west'},
                enemy='',
                searched=False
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

    def test_action_pickup(self):
        pass

    def test_action_pickup_no_search(self):
        pass

    def test_action_check_inventory(self):
        result_message:str = process_action(self.state, 'inv')
        self.assertEqual(result_message, 'You have the following in your inventory: Health Potion, Mana Potion')


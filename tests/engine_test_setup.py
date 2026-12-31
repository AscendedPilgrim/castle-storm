import unittest
from unittest.mock import patch
from game.player import Player
from game.world import Room
from game.state import GameState
from game.engine import process_action

class EngineTestSetup(unittest.TestCase):
    def setUp(self):
        self.hero = Player("Test Hero", "Tester", "Fireball")
        self.hero.location = "Test Room"
        self.hero.inventory = ['health potion', 'mana potion']
        self.rooms = {
            "Test Room": Room(
            name = 'Test Room 1',
            description = 'Test Room',
            connections = {'n': 'Test Room 2', 's': 'south'},
            enemies = [],
            searched = False
            ), 
            "Test Room 2": Room(
                name = 'Test Room 2',
                description = 'Test Room',
                connections = {'n': 'north', 's': 'Test Room 1', 'w': 'west'},
                enemies = [],
                searched = False
            )
        }
        self.state = GameState(hero=self.hero, rooms=self.rooms)

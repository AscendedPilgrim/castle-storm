import io
import unittest
from unittest.mock import patch
from game.ui import action_menu
from game.world import Room
from game.player import Player
from game.state import GameState

class ActionMenu (unittest.TestCase):
    def setUp(self):
        self.hero = Player('Test Hero', 'Tester', 'Fireball')
        self.hero.location = 'TestRoom'

    def run_action_menu(self, room: Room, message:str = '') -> str:
        state = GameState(hero=self.hero, rooms={'TestRoom': room})
        with patch("builtins.input", return_value="north"), \
             patch('sys.stdout', new_callable=io.StringIO) as printout:
            action_menu(state, message)
            return printout.getvalue()

    def test_room_nothing_extra (self):
        room = Room (
            name = 'Test Room 1',
            description= 'Test Room',
            directions= ['north', 'south'],
            connections= {'n': 'north', 's': 'south'},
            enemies=[],
            searched=False
        )
        actual_output = self.run_action_menu(room)
        expected_output = (
            'Test Room\n'
            'Test Hero\'s status - Health: 100, Mana: 100\n'
            'What would you like to do?\n'
            'Move: (n)orth, (s)outh; Search; (inv)entory; (Q)uit\n'
        )
        self.assertEqual(actual_output, expected_output)

    def test_room_enemy_only(self):
        room = Room (
            name = 'Test Room 1',
            description = 'Test Room',
            directions = ['north', 'south'],
            connections = {'n': 'north', 's': 'south'},
            enemies = ['Goblin'],
            searched = False
        )
        actual_output = self.run_action_menu(room)
        expected_output = (
            'Test Room\n'
            'Test Hero\'s status - Health: 100, Mana: 100\n'
            'You see a Goblin in the room\n'
            'What would you like to do?\n'
            'Move: (n)orth, (s)outh; Attack: Goblin; Search; (inv)entory; (Q)uit\n'
        )
        self.assertEqual(actual_output, expected_output)

    def test_room_one_item_only(self):
        room = Room (
            name = 'Test Room 1',
            description= 'Test Room',
            directions= ['north', 'south'],
            connections= {'n': 'north', 's': 'south'},
            enemies = [],
            searched=True,
            items=['Potion']
        )
        actual_output = self.run_action_menu(room)
        expected_output = (
            'Test Room\n'
            'Test Hero\'s status - Health: 100, Mana: 100\n'
            'You have found: Potion\n'
            'What would you like to do?\n'
            'Move: (n)orth, (s)outh; Pick up: Potion; (inv)entory; (Q)uit\n'
        )
        self.assertEqual(actual_output, expected_output)

    def test_room_items_only(self):
        room = Room (
            name = 'Test Room 1',
            description= 'Test Room',
            directions= ['north', 'south'],
            connections= {'n': 'north', 's': 'south'},
            enemies = [],
            searched=True,
            items=['Potion', 'Parchment', 'Orb']
        )
        actual_output = self.run_action_menu(room)
        expected_output = (
            'Test Room\n'
            'Test Hero\'s status - Health: 100, Mana: 100\n'
            'You have found: Potion, Parchment, Orb\n'
            'What would you like to do?\n'
            'Move: (n)orth, (s)outh; Pick up: Potion, Parchment, Orb; (inv)entory; (Q)uit\n'
        )
        self.assertEqual(actual_output, expected_output)

    def test_room_items_and_enemy(self):
        room = Room (
            name = 'Test Room 1',
            description= 'Test Room',
            directions= ['north', 'south'],
            connections= {'n': 'north', 's': 'south'},
            enemies = ['Goblin'],
            searched=True,
            items=['Potion']
        )
        actual_output = self.run_action_menu(room)
        expected_output = (
            'Test Room\n'
            'Test Hero\'s status - Health: 100, Mana: 100\n'
            'You see a Goblin in the room\n'
            'You have found: Potion\n'
            'What would you like to do?\n'
            'Move: (n)orth, (s)outh; Attack: Goblin; Pick up: Potion; (inv)entory; (Q)uit\n'
        )
        self.assertEqual(actual_output, expected_output)

    def test_room_items_unsearched(self):
        room = Room (
            name = 'Test Room 1',
            description= 'Test Room',
            directions= ['north', 'south'],
            connections= {'n': 'north', 's': 'south'},
            enemies = ['Goblin'],
            searched=False,
            items=['Potion']
        )
        actual_output = self.run_action_menu(room)
        expected_output = (
            'Test Room\n'
            'Test Hero\'s status - Health: 100, Mana: 100\n'
            'You see a Goblin in the room\n'
            'What would you like to do?\n'
            'Move: (n)orth, (s)outh; Attack: Goblin; Search; (inv)entory; (Q)uit\n'
        )
        self.assertEqual(actual_output, expected_output)

    def test_room_one_direction (self):
        room = Room (
            name = 'Test Room 1',
            description= 'Test Room',
            directions= ['north'],
            connections= {'n': 'north'},
            enemies = [],
            searched=False
        )
        actual_output = self.run_action_menu(room)
        expected_output = (
            'Test Room\n'
            'Test Hero\'s status - Health: 100, Mana: 100\n'
            'What would you like to do?\n'
            'Move: (n)orth; Search; (inv)entory; (Q)uit\n'
        )
        self.assertEqual(actual_output, expected_output)

    def test_room_searched_no_items(self):
        room = Room (
            name = 'Test Room 1',
            description= 'Test Room',
            directions= ['north', 'south'],
            connections= {'n': 'north', 's': 'south'},
            enemies = [],
            searched=True,
            items=[]
        )
        actual_output = self.run_action_menu(room)
        expected_output = (
            'Test Room\n'
            'Test Hero\'s status - Health: 100, Mana: 100\n'
            'What would you like to do?\n'
            'Move: (n)orth, (s)outh; (inv)entory; (Q)uit\n'
        )
        self.assertEqual(actual_output, expected_output)
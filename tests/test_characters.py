import unittest
from game.characters import create_character

class PlayerCharacters(unittest.TestCase):
    def test_warrior_option(self):
        result = create_character('1')
        self.assertEqual(result.name, 'Baelon')
        self.assertEqual(result.char_class, 'Warrior')
        self.assertEqual(result.weapon, '2H Axe')

    def test_ranger_option(self):
        result = create_character('2')
        self.assertEqual(result.name, 'Devlan')
        self.assertEqual(result.char_class, 'Ranger')
        self.assertEqual(result.weapon, 'Bow')

    def test_wizard_option(self):
        result = create_character('3')
        self.assertEqual(result.name, 'Gwydion')
        self.assertEqual(result.char_class, 'Wizard')
        self.assertEqual(result.weapon, 'Fireball')
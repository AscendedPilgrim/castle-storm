from game.engine import process_action
from engine_test_setup import EngineTestSetup

class TestMovement(EngineTestSetup):
    def test_action_move_single_letter(self):
        result_message:str = process_action(self.state, 'n')
        self.assertEqual(result_message, 'You have moved north')

    def test_action_move_full_direction(self):
        result_message:str = process_action(self.state, 'north')
        self.assertEqual(result_message, 'You have moved north')

    def test_action_move_invalid_direction(self):
        result_message:str = process_action(self.state, 'east')
        self.assertEqual(result_message, 'Invalid direction')
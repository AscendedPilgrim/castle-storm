from game.engine import process_action
from engine_test_setup import EngineTestSetup

class TestMovement(EngineTestSetup):
    def test_action_move_single_letter_north(self):
        result_message:str = process_action(self.state, 'n')
        self.assertEqual(result_message, 'You have moved north')

    def test_action_move_full_direction_north(self):
        result_message:str = process_action(self.state, 'north')
        self.assertEqual(result_message, 'You have moved north')

    def test_action_move_single_letter_south(self):
        result_message:str = process_action(self.state, 's')
        self.assertEqual(result_message, 'You have moved south')

    def test_action_move_full_direction_south(self):
        result_message:str = process_action(self.state, 'south')
        self.assertEqual(result_message, 'You have moved south')

    def test_action_move_single_letter_west(self):
        self.state.current_room.connections['w'] = 'west'
        result_message:str = process_action(self.state, 'w')
        self.assertEqual(result_message, 'You have moved west')

    def test_action_move_full_direction_west(self):
        self.state.current_room.connections['w'] = 'west'
        result_message:str = process_action(self.state, 'west')
        self.assertEqual(result_message, 'You have moved west')

    def test_action_move_single_letter_east(self):
        self.state.current_room.connections['e'] = 'east'
        result_message:str = process_action(self.state, 'e')
        self.assertEqual(result_message, 'You have moved east')

    def test_action_move_full_direction_east(self):
        self.state.current_room.connections['e'] = 'east'
        result_message:str = process_action(self.state, 'east')
        self.assertEqual(result_message, 'You have moved east')

    def test_action_move_single_letter_up(self):
        self.state.current_room.connections['u'] = 'up'
        result_message:str = process_action(self.state, 'u')
        self.assertEqual(result_message, 'You have moved up')

    def test_action_move_full_direction_up(self):
        self.state.current_room.connections['u'] = 'up'
        result_message:str = process_action(self.state, 'up')
        self.assertEqual(result_message, 'You have moved up')

    def test_action_move_single_letter_down(self):
        self.state.current_room.connections['d'] = 'down'
        result_message:str = process_action(self.state, 'd')
        self.assertEqual(result_message, 'You have moved down')

    def test_action_move_full_direction_down(self):
        self.state.current_room.connections['d'] = 'down'
        result_message:str = process_action(self.state, 'down')
        self.assertEqual(result_message, 'You have moved down')

    def test_action_move_invalid_direction(self):
        result_message:str = process_action(self.state, 'east')
        self.assertEqual(result_message, 'Invalid direction')
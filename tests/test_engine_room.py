from game.engine import process_action
from engine_test_setup import EngineTestSetup

class TestRoom(EngineTestSetup):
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

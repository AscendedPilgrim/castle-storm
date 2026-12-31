from game.world import rooms
import unittest

# This is just a quick test suite to cover that any rooms added to the world file all connect to a valid room. 

class TestRoomsExist(unittest.TestCase):
    def test_all_rooms_exist(self):
        for room_id, room in rooms.items():
            for direction, destination_id in room.connections.items():
                with self.subTest(room=room_id, direction=direction, destination=destination_id):
                    self.assertIn(destination_id, rooms)
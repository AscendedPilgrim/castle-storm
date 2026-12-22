from dataclasses import dataclass, field
from game.player import Player
from game.world import Room

@dataclass
class GameState:
    hero: Player
    rooms: dict[str, Room]

    @property
    def current_room(self) -> Room:
        return self.rooms[self.hero.location]
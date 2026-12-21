from dataclasses import dataclass

@dataclass
class Room:
    description:str
    directions:str

rooms:dict[str, Room] = {
    "a1": Room(
        description = 'You gaze into the maw of the castle, its dark walls imposing',
        directions = 'north'
    )
}


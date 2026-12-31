from dataclasses import dataclass, field

DIRECTION_LABELS = {
    'n': '(n)orth',
    's': '(s)outh',
    'w': '(w)est',
    'e': '(e)ast',
    'up': 'up',
    'down': 'down',
}

@dataclass
class Room:
    name: str
    description:str
    directions:list[str]
    connections:dict[str, str]
    searched: bool
    enemies:list[str] =  field(default_factory=list)
    items:list[str] = field(default_factory=list)

    @property
    def move_prompt(self) -> str:
        exits = [DIRECTION_LABELS[d] for d in self.connections]
        return f"Move: {', '.join(exits)}"


rooms:dict[str, Room] = {
    "b1": Room(
        name = "Outer Courtyard",
        description = 'You gaze into the maw of the castle, its dark walls imposing',
        directions = ['north'],
        connections = {'n': 'b2'},
        enemies = [],
        searched = False
    ),
    "b2": Room(
        name = "Inner Courtyard",
        description = 'You are inside the castle grounds. There is a set of great, double doors marking the entrance to the castle. A gateway with a portcullis marks the exit.',
        directions = ['north', 'south'],
        connections = {'n': 'b3', 's': 'b1'},
        enemies = [],
        searched = False
    ),
    "b3": Room(
        name = "Castle Hall",
        description = 'You stand in the main hallway of the castle. Doors to both the east and west are closed, hiding their occupants. To the north, a corridor leads further into the castle.',
        directions = ['north', 'south', 'east', 'west'],
        connections = {'n': 'b4', 's': 'b2', 'e': 'c3', 'w': 'a3'},
        enemies = [],
        searched = False,
        items = ['health potion']
    ),
    "b4": Room(
        name = "Staircase to next level",
        description = 'Two staircases on either side of the room ascend, meeting in the middle of the room like a glamorous archway.',
        directions = ['south', 'up'],
        connections = {'s': 'b3', 'u': 'Error'},
        enemies = [],
        searched = False
    ),
    "a3": Room(
        name = "Dining Hall",
        description = 'A great table stretches the length of the room, it\'s surface set with plates as though awaiting guests',
        directions = ['east'],
        connections = {'e': 'b3'},
        enemies = [],
        searched = False
    ),
    "c3": Room(
        name = "Kitchen",
        description = 'The kitchen is empty, but food and drink cover the many shelves and counters. It is as though the cook just stepped away for a moment.',
        directions = ['north', 'west'],
        connections = {'n': 'c4', 'w': 'b3'},
        enemies = [],
        searched = False
    ),
    "c4": Room(
        name = "Larder",
        description = 'The larder contains even more food, from smoked sausages and hams dangling from the ceiling, to bags of potatoes and carrots hiding in the shadows under the shelves',
        directions = ['south'],
        connections = {'s': 'c3'},
        enemies = [],
        searched = False
    )
}


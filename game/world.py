from dataclasses import dataclass, field

@dataclass
class Room:
    name: str
    description:str
    directions:list[str]
    enemy:str #May change this to a list if more than one enemy in a room is needed. 
    searched: bool
    items:list[str] = field(default_factory=list)


rooms:dict[str, Room] = {
    "a1": Room(
        name = "Outside Courtyard",
        description = 'You gaze into the maw of the castle, its dark walls imposing',
        directions = ['north'],
        enemy = 'skeleton',
        searched = False,
        items = ['knife', 'health potion']
    )
}


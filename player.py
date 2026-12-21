from database import weapons

class Player:
    def __init__(self, name, char_class, weapon):
        self.name:str = name
        self.char_class:str = char_class
        self.weapon:str = weapon
        self.inventory:list[str] = []
        self.health:int = 100
        self.mana: int = 100
        self.damage:int = weapons[weapon[1]]


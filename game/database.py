from dataclasses import dataclass

@dataclass
class weapon:
    description:str
    damage:int
    mana_cost:int

weapons:dict[str, weapon] = {
    "2H Axe": weapon(
        description = 'A heavy, two-handed axe with a curved axe-head',
        damage = 10,
        mana_cost = 0,
    ),
    "Bow": weapon(
        description = 'A bow designed to defeat enemies at range',
        damage = 10,
        mana_cost = 0,
    ),
    "Fireball": weapon(
        description = 'A powerful spell wielding the element of fire',
        damage = 20,
        mana_cost = 20,
    )
}

@dataclass
class Potion:
    description: str
    type: str
    value: int

potions:dict[str, Potion] = {
    "health": Potion(
        description = 'A potion which can health the drinker',
        type = 'heath',
        value = 50
    ),
    "mana": Potion(
      description = 'A potion which can restore the mana points of the drinker',
      type = 'mana',
      value = 50  
    )
}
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

from game.engine import process_action
from engine_test_setup import EngineTestSetup

class TestInventory(EngineTestSetup):
    def test_action_pickup(self):
        pass

    def test_action_pickup_no_search(self):
        pass

    def test_action_check_inventory(self):
        result_message:str = process_action(self.state, 'inv')
        self.assertEqual(result_message, 'You have the following in your inventory: health potion, mana potion')

    def test_action_use_item_health_potion_healing(self):
        self.hero.health = 34
        result_message:str = process_action(self.state, 'use health potion')
        self.assertEqual(result_message, 'You have used a health potion')
        self.assertEqual(self.hero.health, 84)

    def test_action_use_item_health_potion_already_max(self):
        self.hero.health = 100
        result_message:str = process_action(self.state, 'use health potion')
        self.assertEqual(result_message, 'You have used a health potion')
        self.assertEqual(self.hero.health, 100)

    def test_action_use_item_health_potion_almost_max(self):
        self.hero.health = 80
        result_message:str = process_action(self.state, 'use health potion')
        self.assertEqual(result_message, 'You have used a health potion')
        self.assertEqual(self.hero.health, 100)

    def test_action_use_item_mana_potion_recharging(self):
        self.hero.mana = 66
        result_message:str = process_action(self.state, 'use mana potion')
        self.assertEqual(result_message, 'You have used a mana potion')
        self.assertEqual(self.hero.mana, 166)

    def test_action_use_item_mana_potion_mana_maxed(self):
        self.hero.mana = 200
        result_message:str = process_action(self.state, 'use mana potion')
        self.assertEqual(result_message, 'You have used a mana potion')
        self.assertEqual(self.hero.mana, 200)

    def test_action_use_item_mana_potion_almost_maxed(self):
        self.hero.mana = 150
        result_message:str = process_action(self.state, 'use mana potion')
        self.assertEqual(result_message, 'You have used a mana potion')
        self.assertEqual(self.hero.mana, 200)

    def test_action_use_item_not_in_inventory(self):
        self.hero.inventory = ['health potion']
        result_message:str = process_action(self.state, 'use mana potion')
        self.assertEqual(result_message, 'No such item exists')
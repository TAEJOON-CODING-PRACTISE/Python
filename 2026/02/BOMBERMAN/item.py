import random

ITEM_POWER = 3
ITEM_BOMB_UP = 4

class ItemManager:
    def __init__(self):
        self.drop_rate = 0.3

    def get_drop_item(self):
        if random.random() < self.drop_rate:
            return random.choice([ITEM_POWER, ITEM_BOMB_UP])
        
        return 0
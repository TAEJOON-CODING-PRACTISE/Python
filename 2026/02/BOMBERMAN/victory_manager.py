class VictoryManager:
    def __init__(self):
        self.conditions = {
            "destroy_all_soft_blocks": True,
            "defeat_all_enemies": True,
        }

    def check_victory(self, map_mgr, enemies, player=None):       
        if self.conditions.get("destroy_all_soft_blocks"):
            if map_mgr.count_soft_blocks() == 0:
                return True

        if self.conditions.get("defeat_all_enemies"):
            if len(enemies) == 0:
                return True

        return False
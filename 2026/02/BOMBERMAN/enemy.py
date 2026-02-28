import random
from bomb import Bomb
from item import ITEM_POWER, ITEM_BOMB_UP

class Enemy:
    def __init__(self, x, y):
        self.x = x
        self.y = y
        self.power = 1
        self.max_bombs = 1
        
        self.move_cooldown = 0
        self.bomb_cooldown = 0

    def update(self, map_mgr, bombs, player):
        if self.move_cooldown > 0:
            self.move_cooldown -= 1
        if self.bomb_cooldown > 0:
            self.bomb_cooldown -= 1

        if self.move_cooldown <= 0:
            danger_zone = set()
            for b in bombs:
                flames = b.get_flame_coords(map_mgr.data)
                for fx, fy in flames:
                    danger_zone.add((fx, fy))

            i_am_in_danger = (self.x, self.y) in danger_zone

            directions = [(0, -1), (0, 1), (-1, 0), (1, 0)]
            random.shuffle(directions)
            action_taken = False

            if i_am_in_danger:
                queue = [[(self.x, self.y)]]
                visited = set([(self.x, self.y)])
                escape_step = None
                
                while queue:
                    path = queue.pop(0)
                    cx, cy = path[-1]
                    
                    if (cx, cy) not in danger_zone:
                        if len(path) > 1:
                            escape_step = path[1]
                        break
                        
                    for dx, dy in directions:
                        nx, ny = cx + dx, cy + dy
                        if 0 <= nx < map_mgr.cols and 0 <= ny < map_mgr.rows:
                            if map_mgr.is_walkable(nx, ny) and (nx, ny) not in visited:
                                if nx == player.x and ny == player.y:
                                    continue
                                visited.add((nx, ny))
                                queue.append(path + [(nx, ny)])
                
                if escape_step:
                    self.x, self.y = escape_step
                    self.move_cooldown = 12
                    action_taken = True

            if not action_taken:
                for dx, dy in directions:
                    nx, ny = self.x + dx, self.y + dy
                    
                    if not (0 <= nx < map_mgr.cols and 0 <= ny < map_mgr.rows):
                        continue
                    if nx == player.x and ny == player.y:
                        continue
                        
                    tile = map_mgr.data[ny][nx]

                    if tile == 2 and not i_am_in_danger:
                        if self.bomb_cooldown <= 0:
                            my_bombs = sum(1 for b in bombs if getattr(b, 'owner', None) == self)
                            if my_bombs < self.max_bombs: 
                                if not any(b.x == self.x and b.y == self.y for b in bombs): 
                                    bombs.append(Bomb(self.x, self.y, self.power, owner=self))
                                    self.bomb_cooldown = max(40, 120 // self.max_bombs) 
                                    self.move_cooldown = 15 
                                    action_taken = True
                                    break

                    if map_mgr.is_walkable(nx, ny):
                        if (nx, ny) not in danger_zone: 
                            self.x, self.y = nx, ny
                            self.move_cooldown = 20 
                            
                            if tile == ITEM_POWER:
                                self.power += 1
                                map_mgr.data[ny][nx] = 0
                            elif tile == ITEM_BOMB_UP:
                                self.max_bombs += 1
                                map_mgr.data[ny][nx] = 0
                                
                            action_taken = True
                            break

            if not action_taken:
                self.move_cooldown = 10
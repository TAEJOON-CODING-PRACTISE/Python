class Bomb:
    def __init__(self, x, y, power=1, owner=None):
        self.x = x
        self.y = y
        self.timer = 120
        self.power = power
        self.owner = owner
        self.exploded = False

    def update(self):
        self.timer -= 1
        if self.timer <= 0:
            self.exploded = True

    def get_flame_coords(self, map_data):
        coords = [(self.x, self.y)]
        directions = [(0, -1), (0, 1), (-1, 0), (1, 0)]

        for dx, dy in directions:
            for i in range(1, self.power + 1):
                nx, ny = self.x + dx * i, self.y + dy * i
                
                if not (0 <= nx < len(map_data[0]) and 0 <= ny < len(map_data)):
                    break
                
                tile = map_data[ny][nx]
                
                if tile == 1:
                    break
                    
                coords.append((nx, ny))
                
                if tile == 2 or tile >= 3: 
                    break
                    
        return coords
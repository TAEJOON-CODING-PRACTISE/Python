import random

EMPTY = 0
WALL = 1
SOFT_BLOCK = 2

class MapManager:
    def __init__(self, cols, rows):
        self.cols = cols
        self.rows = rows
        self.data = [[EMPTY for _ in range(cols)] for _ in range(rows)]
        self.generate_base_map()

    def generate_base_map(self):
        for r in range(self.rows):
            for c in range(self.cols):
                if r == 0 or r == self.rows-1 or c == 0 or c == self.cols-1 or (r%2 == 0 and c%2 == 0):
                    self.data[r][c] = WALL
                
                elif self.data[r][c] == EMPTY:
                    if (r <= 2 and c <= 2) or \
                       (r <= 2 and c >= self.cols - 3) or \
                       (r >= self.rows - 3 and c <= 2) or \
                       (r >= self.rows - 3 and c >= self.cols - 3):
                        continue
                        
                    if random.random() < 0.5:
                        self.data[r][c] = SOFT_BLOCK

    def is_walkable(self, x, y):
        if 0 <= x < self.cols and 0 <= y < self.rows:
            tile = self.data[y][x]
            return tile == 0 or tile >= 3
        return False
    
    def count_soft_blocks(self):
        count = 0
        for row in self.data:
            count += row.count(SOFT_BLOCK)
        return count
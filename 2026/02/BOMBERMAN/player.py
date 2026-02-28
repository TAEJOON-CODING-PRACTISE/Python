class Player:
    def __init__(self, x, y):
        self.x = x
        self.y = y
        self.life = 5
        self.power = 1
        self.max_bombs = 1
        self.invincible_timer = 0

        self.move_cooldown = 0  
        self.bomb_cooldown = 0

    def update(self):
        if self.invincible_timer > 0:
            self.invincible_timer -= 1
        if self.move_cooldown > 0:
            self.move_cooldown -= 1
        if self.bomb_cooldown > 0:
            self.bomb_cooldown -= 1

    def take_damage(self):
        if self.invincible_timer <= 0:
            self.life -= 1
            self.invincible_timer = 60
            
    def is_dead(self):
        return self.life <= 0
import pygame
from item import ITEM_POWER, ITEM_BOMB_UP

COLOR_GRASS = (34, 139, 34)
COLOR_WALL = (80, 80, 80)
COLOR_SOFT_BLOCK = (139, 69, 19)
COLOR_PLAYER = (0, 200, 255)
COLOR_BOMB = (255, 50, 50)
COLOR_FLAME = (255, 140, 0)
COLOR_ITEM_POWER = (255, 215, 0)
COLOR_ITEM_BOMB_UP = (0, 255, 255)
COLOR_ENEMY = (200, 0, 200)

class Renderer:
    def __init__(self, screen, grid_size, ui_height=80):
        self.screen = screen
        self.grid_size = grid_size
        self.ui_height = ui_height
        
        pygame.font.init()
        self.font_title = pygame.font.SysFont("Arial", 64, bold=True)
        self.font_menu = pygame.font.SysFont("Arial", 32)

    def draw_title_screen(self):
        self.screen.fill((20, 20, 20))
        
        title_surf = self.font_title.render("BOMBER Pyton", True, (255, 255, 255))
        title_rect = title_surf.get_rect(center=(self.screen.get_width()//2, 150))
        self.screen.blit(title_surf, title_rect)

        start_surf = self.font_menu.render("Press SPACE to Start", True, (200, 200, 200))
        start_rect = start_surf.get_rect(center=(self.screen.get_width()//2, 300))
        
        if pygame.time.get_ticks() % 1000 < 600:
            self.screen.blit(start_surf, start_rect)

    def draw_map(self, map_data):
        pygame.draw.rect(self.screen, COLOR_GRASS, (0, self.ui_height, self.screen.get_width(), self.screen.get_height() - self.ui_height))
        rows = len(map_data)
        cols = len(map_data[0])

        for r in range(rows):
            for c in range(cols):
                tile = map_data[r][c]
                rect = (c * self.grid_size, r * self.grid_size + self.ui_height, self.grid_size - 2, self.grid_size - 2)

                if tile == 1:
                    pygame.draw.rect(self.screen, COLOR_WALL, rect)
                elif tile == 2:
                    pygame.draw.rect(self.screen, COLOR_SOFT_BLOCK, rect)

                elif tile == ITEM_POWER:
                    center = (c * self.grid_size + self.grid_size // 2, r * self.grid_size + self.grid_size // 2 + self.ui_height)
                    pygame.draw.circle(self.screen, COLOR_ITEM_POWER, center, self.grid_size // 3)
                elif tile == ITEM_BOMB_UP:
                    center = (c * self.grid_size + self.grid_size // 2, r * self.grid_size + self.grid_size // 2 + self.ui_height)
                    pygame.draw.circle(self.screen, COLOR_ITEM_BOMB_UP, center, self.grid_size // 3)

    def draw_player(self, player):
        if player.invincible_timer > 0 and pygame.time.get_ticks() % 200 < 100:
            return
            
        rect = (player.x * self.grid_size + 5, player.y * self.grid_size + 5 + self.ui_height, self.grid_size - 10, self.grid_size - 10)
        pygame.draw.rect(self.screen, COLOR_PLAYER, rect)

    def draw_enemies(self, enemies):
            for e in enemies:
                rect = (e.x * self.grid_size + 5, e.y * self.grid_size + 5 + self.ui_height, self.grid_size - 10, self.grid_size - 10)
                pygame.draw.rect(self.screen, COLOR_ENEMY, rect)

    def draw_bombs(self, bombs):
        for b in bombs:
            color = COLOR_BOMB if pygame.time.get_ticks() % 400 < 200 else (150, 0, 0)
            center = (b.x * self.grid_size + self.grid_size // 2, b.y * self.grid_size + self.grid_size // 2 + self.ui_height)
            pygame.draw.circle(self.screen, color, center, self.grid_size // 3)

    def draw_flames(self, flames):
        for fx, fy in flames:
            rect = (fx * self.grid_size, fy * self.grid_size + self.ui_height, self.grid_size - 2, self.grid_size - 2)
            pygame.draw.rect(self.screen, COLOR_FLAME, rect)
    
    def draw_game_over_screen(self):
        self.screen.fill((50, 0, 0))
        
        gameover_surf = self.font_title.render("GAME OVER", True, (255, 50, 50))
        gameover_rect = gameover_surf.get_rect(center=(self.screen.get_width()//2, 200))
        self.screen.blit(gameover_surf, gameover_rect)

        msg_surf = self.font_menu.render("Press SPACE to Restart", True, (200, 200, 200))
        msg_rect = msg_surf.get_rect(center=(self.screen.get_width()//2, 350))
        
        if pygame.time.get_ticks() % 1000 < 600:
            self.screen.blit(msg_surf, msg_rect)

    def draw_game_clear_screen(self):
        
        self.screen.fill((50, 50, 0))
        
        clear_surf = self.font_title.render("GAME CLEAR!", True, (255, 215, 0))
        clear_rect = clear_surf.get_rect(center=(self.screen.get_width()//2, 200))
        self.screen.blit(clear_surf, clear_rect)

        msg_surf = self.font_menu.render("Press SPACE to Play Again", True, (200, 200, 200))
        msg_rect = msg_surf.get_rect(center=(self.screen.get_width()//2, 350))
        
        if pygame.time.get_ticks() % 1000 < 600:
            self.screen.blit(msg_surf, msg_rect)
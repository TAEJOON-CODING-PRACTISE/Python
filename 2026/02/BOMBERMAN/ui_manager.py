import pygame

COLOR_PLAYER = (0, 200, 255)
COLOR_ITEM_POWER = (255, 215, 0)
COLOR_ITEM_BOMB_UP = (0, 255, 255)

class UIManager:
    def __init__(self, screen, ui_height=80):
        self.screen = screen
        self.ui_height = ui_height
        
        pygame.font.init()
        self.font_ui = pygame.font.SysFont("meiryo", 24, bold=True)

    def draw(self, player, time_str):
        ui_rect = (0, 0, self.screen.get_width(), self.ui_height)
        pygame.draw.rect(self.screen, (30, 30, 30), ui_rect)
        pygame.draw.line(self.screen, (255, 255, 255), (0, self.ui_height), (self.screen.get_width(), self.ui_height), 2)
        pygame.draw.rect(self.screen, COLOR_PLAYER, (20, 20, 40, 40))

        life_str = "❤" * player.life + "♡" * (5 - player.life)
        life_surf = self.font_ui.render(f"LIFE: {life_str}", True, (255, 100, 100))
        self.screen.blit(life_surf, (80, 23))

        time_color = (255, 50, 50) if time_str.startswith("00:") else (255, 255, 255)
        time_surf = self.font_ui.render(time_str, True, time_color) 
        self.screen.blit(time_surf, (270, 23))

        pygame.draw.circle(self.screen, COLOR_ITEM_POWER, (380, 40), 15)
        pow_surf = self.font_ui.render(f"x {player.power}", True, (255, 255, 255))
        self.screen.blit(pow_surf, (405, 23))

        pygame.draw.circle(self.screen, COLOR_ITEM_BOMB_UP, (480, 40), 15)
        bomb_surf = self.font_ui.render(f"x {player.max_bombs}", True, (255, 255, 255))
        self.screen.blit(bomb_surf, (505, 23))
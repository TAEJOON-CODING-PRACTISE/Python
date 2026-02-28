import pygame

class GameClearManager:
    def __init__(self):
        self.restart_game = False

    def handle_input(self, event):
        if event.type == pygame.KEYDOWN:
            if event.key == pygame.K_SPACE:
                self.restart_game = True

    def reset(self):
        self.restart_game = False
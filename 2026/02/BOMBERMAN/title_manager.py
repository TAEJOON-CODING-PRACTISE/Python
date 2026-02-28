import pygame

class TitleManager:
    def __init__(self):
        self.start_game = False

    def handle_input(self, event):
        if event.type == pygame.KEYDOWN:
            if event.key == pygame.K_SPACE:
                self.start_game = True

    def reset(self):
        self.start_game = False
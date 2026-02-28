import pygame
import sys
import random

from map_manager import MapManager
from renderer import Renderer
from bomb import Bomb
from title_manager import TitleManager
from item import ItemManager, ITEM_POWER, ITEM_BOMB_UP
from player import Player
from game_over_manager import GameOverManager
from timer_manager import TimerManager
from ui_manager import UIManager
from victory_manager import VictoryManager
from game_clear_manager import GameClearManager
from enemy import Enemy

GRID_SIZE = 40
COLS, ROWS = 15, 13
UI_HEIGHT = 80
TIME_LIMIT = 300
MOVE_COOLDOWN = 10

STATE_TITLE = 0
STATE_PLAYING = 1
STATE_GAMEOVER = 2
STATE_GAMECLEAR = 3

def main():
    pygame.init()
    screen = pygame.display.set_mode((COLS * GRID_SIZE, ROWS * GRID_SIZE + UI_HEIGHT))
    clock = pygame.time.Clock()

    map_mgr = MapManager(COLS, ROWS)
    renderer = Renderer(screen, GRID_SIZE, UI_HEIGHT)
    ui_mgr = UIManager(screen, UI_HEIGHT)
    title_mgr = TitleManager()
    item_mgr = ItemManager()
    game_over_mgr = GameOverManager()
    game_clear_mgr = GameClearManager()
    victory_mgr = VictoryManager()
    timer_mgr = TimerManager(TIME_LIMIT) 
    
    player = Player(1, 1)
    enemies = [Enemy(COLS - 2, ROWS - 2)]

    bombs = []
    flames_to_draw = []

    current_state = STATE_TITLE

    while True:
        for event in pygame.event.get():
            if event.type == pygame.QUIT:
                pygame.quit()
                sys.exit()
            
            if current_state == STATE_TITLE:
                title_mgr.handle_input(event)
                if title_mgr.start_game:
                    current_state = STATE_PLAYING
                    title_mgr.reset()

            elif current_state == STATE_PLAYING:
                if event.type == pygame.KEYDOWN:
                    if event.key == pygame.K_SPACE:
                        player_bombs = sum(1 for b in bombs if getattr(b, 'owner', None) == player)
                        if player_bombs < player.max_bombs:
                            if not any(b.x == player.x and b.y == player.y for b in bombs):
                                bombs.append(Bomb(player.x, player.y, player.power, owner=player))

            elif current_state == STATE_GAMEOVER:
                game_over_mgr.handle_input(event)
                if game_over_mgr.restart_game:
                    map_mgr = MapManager(COLS, ROWS)
                    player = Player(1, 1)
                    enemies = [Enemy(COLS - 2, ROWS - 2)]
                    bombs = []
                    flames_to_draw = []
                    timer_mgr.reset()
                    current_state = STATE_PLAYING
                    game_over_mgr.reset()
            
            elif current_state == STATE_GAMECLEAR:
                game_clear_mgr.handle_input(event)
                if game_clear_mgr.restart_game:
                    map_mgr = MapManager(COLS, ROWS)
                    player = Player(1, 1)
                    enemies = [Enemy(COLS - 2, ROWS - 2)]
                    bombs = []
                    flames_to_draw = []
                    timer_mgr.reset()
                    current_state = STATE_PLAYING
                    game_clear_mgr.reset()
            
        if current_state == STATE_PLAYING:
            player.update()
            timer_mgr.update()
            if timer_mgr.is_time_up():
                current_state = STATE_GAMEOVER

            if victory_mgr.check_victory(map_mgr, enemies, player):
                current_state = STATE_GAMECLEAR

            keys = pygame.key.get_pressed()

            if player.move_cooldown <= 0:
                new_x, new_y = player.x, player.y
                moved = False
                
                if keys[pygame.K_UP]:      new_y -= 1; moved = True
                elif keys[pygame.K_DOWN]:  new_y += 1; moved = True
                elif keys[pygame.K_LEFT]:  new_x -= 1; moved = True
                elif keys[pygame.K_RIGHT]: new_x += 1; moved = True

                if moved and map_mgr.is_walkable(new_x, new_y):
                    if not any(e.x == new_x and e.y == new_y for e in enemies):
                        player.x, player.y = new_x, new_y
                        player.move_cooldown = MOVE_COOLDOWN
                        
                        tile = map_mgr.data[new_y][new_x]
                        if tile == ITEM_POWER:
                            player.power += 1
                            map_mgr.data[new_y][new_x] = 0
                        elif tile == ITEM_BOMB_UP:
                            player.max_bombs += 1
                            map_mgr.data[new_y][new_x] = 0
            for e in enemies[:]:
                e.update(map_mgr, bombs, player)

            for b in bombs[:]:
                b.update()
                if b.exploded:
                    flame_coords = b.get_flame_coords(map_mgr.data)
                    for fx, fy in flame_coords:
                        if 0 <= fx < COLS and 0 <= fy < ROWS:
                            tile = map_mgr.data[fy][fx]
                            
                            if tile == 2:
                                map_mgr.data[fy][fx] = item_mgr.get_drop_item()
                                    
                            elif tile >= 3:
                                map_mgr.data[fy][fx] = 0
                    
                    flames_to_draw.append([flame_coords, 20])
                    bombs.remove(b)

            for f in flames_to_draw[:]:
                if (player.x, player.y) in f[0]:
                    player.take_damage()
                    if player.is_dead():
                        current_state = STATE_GAMEOVER

                for e in enemies[:]:
                    if (e.x, e.y) in f[0]:
                        enemies.remove(e)

                f[1] -= 1 
                if f[1] <= 0:
                    flames_to_draw.remove(f)

        if current_state == STATE_TITLE:
            renderer.draw_title_screen()
            
        elif current_state == STATE_PLAYING:            
            renderer.draw_map(map_mgr.data)
            for f in flames_to_draw:
                renderer.draw_flames(f[0])
            renderer.draw_bombs(bombs)
            renderer.draw_player(player)
            renderer.draw_enemies(enemies)
            
            ui_mgr.draw(player, timer_mgr.get_time_string()) 
            
        elif current_state == STATE_GAMEOVER:
            renderer.draw_game_over_screen()
        elif current_state == STATE_GAMECLEAR:
            renderer.draw_game_clear_screen()
          
        pygame.display.flip()
        clock.tick(60)

if __name__ == "__main__":
    main()

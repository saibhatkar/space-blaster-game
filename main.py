import pygame
import sys
from game import Game

pygame.init()

WIDTH, HEIGHT = 800, 600
win = pygame.display.set_mode((WIDTH, HEIGHT))
pygame.display.set_caption("🚀 Space Blaster")

game = Game(win, WIDTH, HEIGHT)

while game.running:
    game.clock.tick(game.FPS)

    for event in pygame.event.get():
        if event.type == pygame.QUIT:
            game.running = False
            pygame.quit()
            sys.exit()

    if not game.game_over and not game.game_won:
        remaining = game.update()
        game.draw(remaining)
    else:
        keys = pygame.key.get_pressed()
        if keys[pygame.K_r]:
            game.reset()
        elif keys[pygame.K_q]:
            game.running = False

pygame.quit()

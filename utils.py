import pygame
import os

# --- Colors ---
WHITE = (255, 255, 255)
RED   = (255, 0, 0)
GREEN = (0, 255, 0)
BLACK = (0, 0, 0)
YELLOW = (255, 255, 0)

# --- Fonts ---
pygame.font.init()
font = pygame.font.Font(None, 36)
big_font = pygame.font.Font(None, 72)

def draw_text(win, text, font_used, color, x, y, center=False):
    text_obj = font_used.render(text, True, color)
    rect = text_obj.get_rect()
    if center:
        rect.center = (x, y)
    else:
        rect.topleft = (x, y)
    win.blit(text_obj, rect)

def load_high_score():
    if os.path.exists("highscore.txt"):
        with open("highscore.txt", "r") as f:
            return int(f.read())
    return 0

def save_high_score(score):
    with open("highscore.txt", "w") as f:
        f.write(str(score))

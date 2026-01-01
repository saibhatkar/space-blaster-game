import pygame
from utils import RED, GREEN, YELLOW, WHITE, draw_text

class Boss:
    def __init__(self, width, height):
        self.width = width
        self.height = height
        self.active = False
        self.health = 100
        self.x = width // 2 - 60
        self.y = 50
        self.direction = 1

    def update(self):
        if not self.active:
            return
        self.x += self.direction * 4
        if self.x <= 0 or self.x >= self.width - 120:
            self.direction *= -1

    def draw(self, win, font):
        if not self.active:
            return
        pygame.draw.rect(win, YELLOW, (self.x, self.y, 120, 60))
        hp_width = 300
        hp_x = self.width // 2 - hp_width // 2
        pygame.draw.rect(win, RED, (hp_x, 20, hp_width, 15))
        pygame.draw.rect(win, GREEN, (hp_x, 20, (self.health / 100) * hp_width, 15))
        draw_text(win, "Boss HP", font, WHITE, self.width // 2, 45, center=True)

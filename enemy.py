import pygame
import random
from utils import RED

class EnemyManager:
    def __init__(self, width, height):
        self.image = pygame.Surface((40, 30))
        self.image.fill(RED)
        self.width = width
        self.height = height
        self.enemies = []
        self.speed = 2
        self.spawn_rate = 30  # lower = faster

    def spawn(self, boss_active):
        if random.randint(1, self.spawn_rate) == 1 and not boss_active:
            self.enemies.append([random.randint(0, self.width - 40), -30])

    def update(self):
        for e in self.enemies[:]:
            e[1] += self.speed
            if e[1] > self.height:
                self.enemies.remove(e)

    def draw(self, win):
        for e in self.enemies:
            win.blit(self.image, (e[0], e[1]))

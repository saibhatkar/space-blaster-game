import pygame
from utils import GREEN

class Player:
    def __init__(self, width, height):
        self.image = pygame.Surface((50, 30))
        self.image.fill(GREEN)
        self.x = width // 2
        self.y = height - 80
        self.speed = 5
        self.visible = True
        self.is_invincible = False
        self.blink_timer = 0
        self.INVINCIBLE_TIME = 1000  # milliseconds
        self.bullets = []
        self.BULLET_SPEED = -7

    def move(self, keys, screen_width):
        if keys[pygame.K_LEFT] and self.x > 0:
            self.x -= self.speed
        if keys[pygame.K_RIGHT] and self.x < screen_width - 50:
            self.x += self.speed

    def shoot(self):
        if len(self.bullets) < 10:
            self.bullets.append([self.x + 25, self.y])

    def update_bullets(self):
        for b in self.bullets[:]:
            b[1] += self.BULLET_SPEED
            if b[1] < 0:
                self.bullets.remove(b)

    def handle_invincibility(self, current_time):
        if self.is_invincible:
            if current_time - self.blink_timer > self.INVINCIBLE_TIME:
                self.is_invincible = False
                self.visible = True
            else:
                self.visible = (current_time // 100) % 2 == 0
        else:
            self.visible = True

    def draw(self, win):
        if self.visible:
            win.blit(self.image, (self.x, self.y))
        for b in self.bullets:
            pygame.draw.rect(win, (255, 255, 255), (*b, 5, 10))

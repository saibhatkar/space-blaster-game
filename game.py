import pygame
from player import Player
from enemy import EnemyManager
from boss import Boss
from utils import draw_text, WHITE, YELLOW, RED, font, big_font, load_high_score, save_high_score

class Game:
    def __init__(self, win, width, height):
        self.win = win
        self.width = width
        self.height = height
        self.clock = pygame.time.Clock()
        self.FPS = 60
        self.running = True

        self.player = Player(width, height)
        self.enemies = EnemyManager(width, height)
        self.boss = Boss(width, height)

        self.score = 0
        self.level = 1
        self.time_left = 60
        self.lives = 3
        self.start_ticks = pygame.time.get_ticks()
        self.game_over = False
        self.game_won = False
        self.HIGH_SCORE = load_high_score()

    def reset(self):
        self.__init__(self.win, self.width, self.height)

    def handle_collisions(self, current_time):
        # --- Player & Enemies ---
        player_rect = pygame.Rect(self.player.x, self.player.y, 50, 30)
        for e in self.enemies.enemies[:]:
            enemy_rect = pygame.Rect(e[0], e[1], 40, 30)

            # Collision with player
            if not self.player.is_invincible and player_rect.colliderect(enemy_rect):
                self.enemies.enemies.remove(e)
                self.lives -= 1
                self.player.is_invincible = True
                self.player.blink_timer = current_time
                if self.lives <= 0:
                    self.game_over = True
                continue

            # Bullet hits enemy
            for b in self.player.bullets[:]:
                if e[0] < b[0] < e[0] + 40 and e[1] < b[1] < e[1] + 30:
                    self.player.bullets.remove(b)
                    self.enemies.enemies.remove(e)
                    self.score += 10
                    break

        # --- Boss collisions ---
        if self.boss.active:
            boss_rect = pygame.Rect(self.boss.x, self.boss.y, 120, 60)
            if not self.player.is_invincible and boss_rect.colliderect(player_rect):
                self.lives -= 1
                self.player.is_invincible = True
                self.player.blink_timer = current_time
                if self.lives <= 0:
                    self.game_over = True

            for b in self.player.bullets[:]:
                if boss_rect.collidepoint(b[0], b[1]):
                    self.player.bullets.remove(b)
                    self.boss.health -= 5
                    if self.boss.health <= 0:
                        self.score += 500
                        self.boss.active = False
                        self.game_won = True

    def update(self):
        current_time = pygame.time.get_ticks()
        seconds = (current_time - self.start_ticks) / 1000
        remaining = max(0, self.time_left - int(seconds))

        keys = pygame.key.get_pressed()
        self.player.move(keys, self.width)
        if keys[pygame.K_SPACE]:
            self.player.shoot()

        self.player.handle_invincibility(current_time)
        self.player.update_bullets()
        self.enemies.spawn(self.boss.active)
        self.enemies.update()
        self.boss.update()
        self.handle_collisions(current_time)

        # --- Level progression ---
        if self.score > 100 and self.level == 1:
            self.level = 2
            self.enemies.speed = 3
            self.enemies.spawn_rate = 20
        if self.score > 300 and not self.boss.active:
            self.boss.active = True
            self.enemies.enemies = []

        if remaining <= 0:
            self.game_over = True

        return remaining
        
    def draw(self, remaining):
        # Always fill background first
        self.win.fill((10, 10, 30))

        # --- Draw active gameplay ---
        if not self.game_over and not self.game_won:
            self.player.draw(self.win)
            self.enemies.draw(self.win)
            self.boss.draw(self.win, font)

            # HUD (Score, Lives, Level, Time)
            draw_text(self.win, f"Score: {self.score}", font, WHITE, 50, 20)
            draw_text(self.win, f"Lives: {self.lives}", font, WHITE, self.width - 120, 20)
            draw_text(self.win, f"Level: {self.level}", font, WHITE, self.width // 2, 20, center=True)
            draw_text(self.win, f"High Score: {self.HIGH_SCORE}", font, YELLOW, self.width - 200, 50)
            draw_text(self.win, f"Time: {remaining}", font, WHITE, 50, 50)
        else:
            # --- Win or Game Over ---
            msg = "🎉 GAME COMPLETED! 🎉" if self.game_won else "GAME OVER"
            color = YELLOW if self.game_won else RED
            draw_text(self.win, msg, big_font, color, self.width // 2, self.height // 2 - 60, center=True)
            draw_text(self.win, f"Final Score: {self.score}", font, WHITE, self.width // 2, self.height // 2, center=True)
            draw_text(self.win, "Press R to Play Again or Q to Quit", font, WHITE, self.width // 2, self.height // 2 + 60, center=True)

            if self.score > self.HIGH_SCORE:
                self.HIGH_SCORE = self.score
                save_high_score(self.HIGH_SCORE)

        pygame.display.update()
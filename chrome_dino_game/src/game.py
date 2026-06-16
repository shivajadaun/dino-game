import random
import pygame
import os

from src.settings import *
from src.player import Dino
from src.obstacle import Cactus


class Game:

    def __init__(self):

        self.font = pygame.font.SysFont(
            "Arial",
            30
        )

        self.jump_sound = None
        self.hit_sound = None

        self.load_sounds()

        self.reset()

    def load_sounds(self):

        try:
            pygame.mixer.init()

            jump_path = os.path.join(
                "assets",
                "sounds",
                "jump.wav"
            )

            hit_path = os.path.join(
                "assets",
                "sounds",
                "hit.wav"
            )

            if os.path.exists(jump_path):
                self.jump_sound = pygame.mixer.Sound(
                    jump_path
                )
                self.jump_sound.set_volume(0.5)

            if os.path.exists(hit_path):
                self.hit_sound = pygame.mixer.Sound(
                    hit_path
                )
                self.hit_sound.set_volume(0.7)

        except Exception as e:
            print("Sound loading failed:", e)

    def reset(self):

        self.dino = Dino()

        self.obstacles = []

        self.score = 0

        self.speed = INITIAL_SPEED

        self.spawn_timer = 0

        self.game_over = False

    def handle_event(self, event):

        if event.type == pygame.KEYDOWN:

            if event.key == pygame.K_SPACE:

                if self.game_over:

                    self.reset()

                else:

                    self.dino.jump()

                    if self.jump_sound:
                        self.jump_sound.play()

    def update(self):

        if self.game_over:
            return

        self.dino.update()

        self.spawn_timer += 1

        if self.spawn_timer >= random.randint(70, 110):

            self.obstacles.append(
                Cactus(WIDTH)
            )

            self.spawn_timer = 0

        for obstacle in self.obstacles[:]:

            obstacle.update(
                self.speed
            )

            if obstacle.is_off_screen():

                self.obstacles.remove(
                    obstacle
                )

                self.score += 1

        self.speed = (
            INITIAL_SPEED
            + self.score * 0.1
        )

        for obstacle in self.obstacles:

            if self.dino.rect.colliderect(
                obstacle.rect
            ):

                if self.hit_sound:
                    self.hit_sound.play()

                self.game_over = True

                break

    def draw(self, screen):

        screen.fill(BLACK)

        pygame.draw.line(
            screen,
            WHITE,
            (0, GROUND_Y),
            (WIDTH, GROUND_Y),
            3
        )

        self.dino.draw(screen)

        for obstacle in self.obstacles:
            obstacle.draw(screen)

        score_text = self.font.render(
            f"Score: {self.score}",
            True,
            WHITE
        )

        screen.blit(
            score_text,
            (20, 20)
        )

        if self.game_over:

            over_text = self.font.render(
                "GAME OVER",
                True,
                WHITE
            )

            restart_text = self.font.render(
                "Press SPACE to Restart",
                True,
                WHITE
            )

            screen.blit(
                over_text,
                (
                    WIDTH // 2 - 100,
                    HEIGHT // 2 - 30
                )
            )

            screen.blit(
                restart_text,
                (
                    WIDTH // 2 - 160,
                    HEIGHT // 2 + 10
                )
            )
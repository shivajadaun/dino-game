import pygame
import os

from src.settings import (
    DINO_WIDTH,
    DINO_HEIGHT,
    DINO_START_X,
    GROUND_Y,
    GRAVITY,
    JUMP_FORCE
)


class Dino:
    def __init__(self):
        self.width = DINO_WIDTH
        self.height = DINO_HEIGHT

        self.x = DINO_START_X
        self.y = GROUND_Y - self.height

        self.velocity_y = 0
        self.is_jumping = False

        image1 = os.path.join(
            "assets",
            "images",
            "dino_run1.png"
        )

        image2 = os.path.join(
            "assets",
            "images",
            "dino_run2.png"
        )

        self.frames = [
            pygame.transform.scale(
                pygame.image.load(image1).convert_alpha(),
                (self.width, self.height)
            ),
            pygame.transform.scale(
                pygame.image.load(image2).convert_alpha(),
                (self.width, self.height)
            )
        ]

        self.current_frame = 0
        self.animation_timer = 0

        self.rect = pygame.Rect(
            self.x,
            self.y,
            self.width,
            self.height
        )

    def jump(self):
        if not self.is_jumping:
            self.velocity_y = JUMP_FORCE
            self.is_jumping = True

    def update(self):
        self.velocity_y += GRAVITY
        self.y += self.velocity_y

        if self.y >= GROUND_Y - self.height:
            self.y = GROUND_Y - self.height
            self.velocity_y = 0
            self.is_jumping = False

        self.rect.y = int(self.y)

        # Running animation
        if not self.is_jumping:
            self.animation_timer += 1

            if self.animation_timer >= 8:
                self.current_frame = (
                    self.current_frame + 1
                ) % len(self.frames)

                self.animation_timer = 0

    def draw(self, screen):
        screen.blit(
            self.frames[self.current_frame],
            self.rect
        )
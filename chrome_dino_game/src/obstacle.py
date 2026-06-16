import pygame
import os

from src.settings import GROUND_Y


class Cactus:
    def __init__(self, start_x):

        self.width = 40
        self.height = 60

        image_path = os.path.join(
            "assets",
            "images",
            "cactus.png"
        )

        self.image = pygame.image.load(
            image_path
        ).convert_alpha()

        self.image = pygame.transform.scale(
            self.image,
            (self.width, self.height)
        )

        self.rect = pygame.Rect(
            start_x,
            GROUND_Y - self.height,
            self.width,
            self.height
        )

    def update(self, speed):
        self.rect.x -= speed

    def draw(self, screen):
        screen.blit(
            self.image,
            self.rect
        )

    def is_off_screen(self):
        return self.rect.right < 0
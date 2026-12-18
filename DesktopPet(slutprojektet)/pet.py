import random
import pygame
from pathlib import Path

BASE_DIR = Path(__file__).resolve().parent

class Pet:
    x = 0
    y = 0
    speed = 30
    face_wait_timer = 20
    width = 460
    height = 460

    demon_jens = "demon_jens.png"
    glad_jens = "glad_jens.png"
    sur_jens = "sur_jens.png"
    jens = "jens.png"

    neutral_img = pygame.image.load(
    str(BASE_DIR / "assets" / "jens.png")
    )

    def change_sprite(self):
        rand = random.randint(0,3)
        print(rand)
        if rand == 0:
                self.neutral_img = pygame.image.load(
            str(BASE_DIR / "assets" / Pet.demon_jens)
            )
        elif rand == 1:
                self.neutral_img = pygame.image.load(
            str(BASE_DIR / "assets" / Pet.glad_jens)
            )
        elif rand == 2:
                self.neutral_img = pygame.image.load(
            str(BASE_DIR / "assets" / Pet.sur_jens)
            )
        elif rand == 3:
                self.neutral_img = pygame.image.load(
            str(BASE_DIR / "assets" / Pet.jens)
            )


import random
import pygame
from pathlib import Path


## Dumbshit pygame can't find the png; this is the universal search defined.
BASE_DIR = Path(__file__).resolve().parent

class Pet:

    ## Random class values to make code more readable (and configurable)
    x = 0
    y = 0
    speed = 30
    face_wait_timer = 20
    width = 460
    height = 460
    is_demon = False

    demon_jens = "demon_jens.png"
    glad_jens = "glad_jens.png"
    sur_jens = "sur_jens.png"
    jens = "jens.png"
    swollen_jens = "swollen_jens.png"

    neutral_img = pygame.image.load(
    str(BASE_DIR / "assets" / "jens.png")
    )


    ## Dice roll png pick
    def change_sprite(self):
        rand = random.randint(0,4)
        print(rand)

        if rand == 0:
            self.neutral_img = pygame.image.load(
                str(BASE_DIR / "assets" / Pet.demon_jens)
            )
            self.is_demon = True

        elif rand == 1:
            self.neutral_img = pygame.image.load(
                str(BASE_DIR / "assets" / Pet.glad_jens)
            )
            self.is_demon = False

        elif rand == 2:
            self.neutral_img = pygame.image.load(
                str(BASE_DIR / "assets" / Pet.sur_jens)
            )
            self.is_demon = False

        elif rand == 3:
            self.neutral_img = pygame.image.load(
                str(BASE_DIR / "assets" / Pet.jens)
            )
            self.is_demon = False

        elif rand == 4:
            self.neutral_img = pygame.image.load(
                str(BASE_DIR / "assets" / Pet.swollen_jens)
            )
            self.is_demon = False
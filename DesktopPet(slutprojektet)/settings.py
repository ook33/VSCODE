import pygame

## Native screen resolution window rezise
pygame.init()
info = pygame.display.Info()

WINDOW_WIDTH = info.current_w
WINDOW_HEIGHT = info.current_h
WINDOW_TITLE = "Desktop Pet"

FPS = 60

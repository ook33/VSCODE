import pygame
import settings
import pet
import random

pygame.init()


screen = pygame.display.set_mode((settings.WINDOW_WIDTH, settings.WINDOW_HEIGHT), pygame.NOFRAME)


running = True
jens = pet.Pet()

clock = pygame.time.Clock()

deltatime = 0.1

screen.set_colorkey((255,0,255,0))

face_timer = jens.face_wait_timer

jens_right = True
jens_down = True

while running:
    face_timer -= deltatime
    screen.fill((255,0,255,0))

    ## Def Jens border x and y
    if jens.x >= settings.WINDOW_WIDTH - jens.width:
        jens_right = False
    elif jens.x < 0:
        jens_right = True
    if jens.y >= settings.WINDOW_HEIGHT - jens.height:
        jens_down = False
    elif jens.y < 0:
        jens_down = True

    ## Def Jens move x
    if jens_right:
        jens.x += jens.speed * deltatime
    else:
        jens.x -= jens.speed * deltatime

    ## Def Jens move y
    if jens_down:
        jens.y += jens.speed * deltatime
    else:
        jens.y -= jens.speed * deltatime
    
    
    screen.blit(jens.neutral_img.convert_alpha(), (jens.x, jens.y))
    for event in pygame.event.get():
        if event.type == pygame.QUIT:
            running = False

    if face_timer < 0:
        face_timer = jens.face_wait_timer
        jens.change_sprite()
    pygame.display.flip()
    clock.tick(settings.FPS)



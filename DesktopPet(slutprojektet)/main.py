import pygame
import settings
import pet
import random



## Pygame window init
pygame.init()

screen = pygame.display.set_mode((settings.WINDOW_WIDTH, settings.WINDOW_HEIGHT), pygame.NOFRAME)
clock = pygame.time.Clock()

## Random defined variables
running = True
jens = pet.Pet()
face_timer = jens.face_wait_timer
deltatime = 0.1

## Movement bool standard values
jens_right = True
jens_down = True


while running:
    face_timer -= deltatime       ## Simple timer for sprite change
    screen.fill((0,0,0))      ## Removes ghosting image
    if jens.is_demon:
        pass ## woa vewy scawy :o
    else:
        ## (I don't have the motivation to compress) so in actuality: Def Jens border x and y 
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
    
    
    ## Draw png in pygame
    screen.blit(jens.neutral_img.convert_alpha(), (jens.x, jens.y))

    ## Allows you to stop the process by closing the window
    for event in pygame.event.get():
        if event.type == pygame.QUIT:
            running = False

    ## Checks the stopwatch function on line 25 reach 0: init change_sprite function in pet.py
    if face_timer < 0:
        face_timer = jens.face_wait_timer
        jens.change_sprite()
    
    ## Random pygame needed bs
    pygame.display.flip()

    ## Window timeline based on fps
    clock.tick(settings.FPS)



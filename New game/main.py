import pygame
from fighter import Fighter

pygame.init()

#display window
SCREEN_WIDTH = 600  
SCREEN_HEIGHT = 600

screen = pygame.display.set_mode((SCREEN_HEIGHT, SCREEN_WIDTH))
pygame.display.set_caption("Brawler")

#background image
bg_image = pygame.image.load("assets/images/background/background.jpg").convert_alpha()

#function for background image
def draw_bg():
    scaled_bg = pygame.transform.scale(bg_image,(SCREEN_WIDTH,SCREEN_HEIGHT))
    screen.blit(scaled_bg ,(0,0))

#create two instaces of fighter
fighter_1 = Fighter(100,310)
fighter_2 = Fighter(400,310)


#game loop
run = True
while run:

    #background
    draw_bg()

    #draw fighter
    fighter_1.draw(screen)
    fighter_2.draw(screen)

    #event handler
    for event in pygame.event.get():
        if event.type == pygame.QUIT:
            run = False

    #display update
    pygame.display.update()

#exit pyagame
pygame.quit()
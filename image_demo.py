import pygame
import sys

# pygame setup
pygame.init()
screen = pygame.display.set_mode((600, 400))
clock = pygame.time.Clock()
running = True
dt = 0
t = 0

# loading image
image = pygame.image.load("top-down-player.png").convert_alpha()

# position data
width = screen.get_width()
height = screen.get_height()
image_location = (width / 2, height / 2)

while running:
    # poll for events
    # pygame.QUIT event means the user clicked X to close your window
    for event in pygame.event.get():
        if event.type == pygame.QUIT:
            running = False

    # change the color of the screen to be the current color
    screen.fill("white")
    
    # this draws the text element on the screen now
    screen.blit(image, image_location)

    # flip() the display to put your work on screen
    pygame.display.flip()

    # limits FPS to 60
    # dt is delta time in seconds since last frame, used for framerate-
    # independent physics.
    dt = clock.tick(60) / 1000

pygame.quit()
sys.exit()

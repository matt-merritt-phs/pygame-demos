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
image = pygame.image.load("single-player.png").convert_alpha()

# position data
width = screen.get_width()
height = screen.get_height()
image_location = (width / 2 - image.get_width() / 2, height / 2 - image.get_height() / 2)

# rotation tracking
rotation = 0

while running:
    # poll for events
    # pygame.QUIT event means the user clicked X to close your window
    for event in pygame.event.get():
        if event.type == pygame.QUIT:
            running = False
        if event.type == pygame.MOUSEBUTTONDOWN:
            if event.button == 1:
                rotation += 45
                print("Rotate: " + str(rotation))
            

    # change the color of the screen to be the current color
    screen.fill("white")
    
    # important that we do the rotation outside of any if statements
    #   that way we always have a rotated image and rect variable
    rotated_image = pygame.transform.rotate(image, rotation)

    # getting a new rectangle to place the image inside, and centering
    #   it at the same point it was previously on
    # this may not work properly if your image is not centered
    rotated_rect = rotated_image.get_rect(center=image_location)

    # this draws the image element on the screen now
    #   notice that we use the rotated image, not original
    screen.blit(rotated_image, rotated_rect)

    # flip() the display to put your work on screen
    pygame.display.flip()

    # limits FPS to 60
    # dt is delta time in seconds since last frame, used for framerate-
    # independent physics.
    dt = clock.tick(60) / 1000

pygame.quit()
sys.exit()

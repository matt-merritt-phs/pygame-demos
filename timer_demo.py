import pygame
import sys

# pygame setup
pygame.init()
screen = pygame.display.set_mode((600, 400))
clock = pygame.time.Clock()
running = True
dt = 0

# creating tuples (essentially lists) for my colors
RED = (220, 50, 50)
BLUE = (50, 100, 220)
current_color = RED

# create a custom event and start a 5-second (5000 ms) repeating timer
SWITCH_COLOR_EVENT = pygame.event.custom_type()
pygame.time.set_timer(SWITCH_COLOR_EVENT, 5000)

while running:
    # poll for events
    # pygame.QUIT event means the user clicked X to close your window
    for event in pygame.event.get():
        if event.type == pygame.QUIT:
            running = False

        # can also check for events that we create, like so:
        elif event.type == SWITCH_COLOR_EVENT:
            if current_color == RED:
                color = BLUE
            else:
                color = RED

    # change the color of the screen to be the current color
    screen.fill(current_color)

    # flip() the display to put your work on screen
    pygame.display.flip()

    # limits FPS to 60
    # dt is delta time in seconds since last frame, used for framerate-
    # independent physics.
    dt = clock.tick(60) / 1000

pygame.quit()
sys.exit()

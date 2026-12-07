import pygame
import sys

# pygame setup
pygame.init()
screen = pygame.display.set_mode((600, 400))
clock = pygame.time.Clock()
running = True
dt = 0
t = 0

# font setup
pygame.font.init()
arial_font = pygame.font.SysFont('Arial', 24)

width = screen.get_width()
height = screen.get_height()
text_location = (width / 2, height / 2)

while running:
    # poll for events
    # pygame.QUIT event means the user clicked X to close your window
    for event in pygame.event.get():
        if event.type == pygame.QUIT:
            running = False

    # change the color of the screen to be the current color
    screen.fill("white")

    # draw text in the center of the screen with the current amount of time
    message = "Time: " + str(int(t))
    text_surface = arial_font.render(message, True, "black")

    # text is drawn starting at the top left corner
    #   if you want it to be centered, you will need to get the size
    text_size = arial_font.size(message)

    # subtract half of the width/height of the textbox to align around center
    centered_location = (text_location[0] - text_size[0] / 2, text_location[1] - text_size[1] / 2)
    
    # this draws the text element on the screen now
    screen.blit(text_surface, centered_location)

    # flip() the display to put your work on screen
    pygame.display.flip()

    # limits FPS to 60
    # dt is delta time in seconds since last frame, used for framerate-
    # independent physics.
    dt = clock.tick(60) / 1000

    # t will store the total amount of time that has passed
    t += dt

pygame.quit()
sys.exit()

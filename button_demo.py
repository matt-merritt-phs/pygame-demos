# Example file showing a circle moving on screen
import pygame

# pygame setup
pygame.init()
screen = pygame.display.set_mode((1280, 720))
clock = pygame.time.Clock()
running = True
dt = 0

BUTTON_WIDTH = 100
BUTTON_HEIGHT = 50
BUTTON_X = screen.get_width() / 2 - BUTTON_WIDTH / 2
BUTTON_Y = screen.get_height() / 2 - BUTTON_HEIGHT / 2

lightsOn = True

button_rect = pygame.Rect(BUTTON_X, BUTTON_Y, BUTTON_WIDTH, BUTTON_HEIGHT)

while running:
    # poll for events
    # pygame.QUIT event means the user clicked X to close your window
    for event in pygame.event.get():
        if event.type == pygame.QUIT:
            running = False
        if event.type == pygame.MOUSEBUTTONDOWN:
            # detect left click
            if event.button == 1:
                if button_rect.collidepoint(pygame.mouse.get_pos()):
                    lightsOn = not lightsOn

    # ------------------ RENDERING CODE ------------------
    # fill the screen with a color to wipe away anything from last frame
    if lightsOn:
        screen.fill("white")
    else:
        screen.fill("black")

    # draw the button with the rect
    pygame.draw.rect(screen, "blue", button_rect)

    # flip() the display to put your work on screen
    pygame.display.flip()

    # limits FPS to 60
    # dt is delta time in seconds since last frame, used for framerate-
    # independent physics.
    dt = clock.tick(60) / 1000

pygame.quit()
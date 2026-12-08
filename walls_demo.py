# Example file showing a circle moving on screen
import pygame

# pygame setup
pygame.init()
screen = pygame.display.set_mode((1280, 720))
clock = pygame.time.Clock()
running = True
dt = 0

# rather than using variables, we are going to use a Rect object 
#   to manage the player data once the game has started
PLAYER_START_X = screen.get_width() / 2
PLAYER_START_Y = screen.get_height() / 2
PLAYER_RADIUS = 40
move_speed = 300

# set up the walls as Rect objects as well
#   you can create them right in the list, you do not need variables
GAP_FROM_EDGE = 50
WALL_WIDTH = 50

walls = [
    pygame.Rect(GAP_FROM_EDGE, GAP_FROM_EDGE, screen.get_width() - GAP_FROM_EDGE * 2, WALL_WIDTH),
]

player_rect = pygame.Rect(PLAYER_START_X - PLAYER_RADIUS, PLAYER_START_Y - PLAYER_RADIUS, PLAYER_RADIUS * 2, PLAYER_RADIUS * 2)

while running:
    # poll for events
    # pygame.QUIT event means the user clicked X to close your window
    for event in pygame.event.get():
        if event.type == pygame.QUIT:
            running = False

    # ------------------ MOVEMENT CODE ------------------
    # dx and dy are the change in x and change in y
    dx = 0
    dy = 0

    keys = pygame.key.get_pressed()
    if keys[pygame.K_w]:
        dy -= move_speed * dt
    if keys[pygame.K_s]:
        dy += move_speed * dt
    if keys[pygame.K_a]:
        dx -= move_speed * dt
    if keys[pygame.K_d]:
        dx += move_speed * dt

    # look for horizontal collisions with walls
    player_rect.x += dx
    for wall in walls:
        if player_rect.colliderect(wall):
            # if moving right, push the player to the left of wall
            if dx > 0:
                player_rect.right = wall.left
            # if moving left, push the player to the right of wall
            elif dx < 0:
                player_rect.left = wall.right

    player_rect.y += dy
    for wall in walls:
        if player_rect.colliderect(wall):
            # if moving down, push the player to the top of wall
            if dy > 0:
                player_rect.bottom = wall.top
            # if moving up, push the player to the bottom of wall
            elif dy < 0:
                player_rect.top = wall.bottom

    # ------------------ RENDERING CODE ------------------
    # fill the screen with a color to wipe away anything from last frame
    screen.fill("purple")

    # drawing the walls from the list
    for wall in walls:
        pygame.draw.rect(screen, "black", wall)
    
    pygame.draw.circle(screen, "red", player_rect.center, PLAYER_RADIUS)

    # flip() the display to put your work on screen
    pygame.display.flip()

    # limits FPS to 60
    # dt is delta time in seconds since last frame, used for framerate-
    # independent physics.
    dt = clock.tick(60) / 1000

pygame.quit()
# Example file showing a basic pygame "game loop"
import pygame
import random
from tart import Tart

# pygame setup
pygame.init()
screen = pygame.display.set_mode((1440, 720))
clock = pygame.time.Clock()
running = True
player_pos = pygame.Vector2(screen.get_width() / 2, screen.get_height() / 2)
submarine_size = 80
tarts = []
for i in range(5):
    tarts.append(Tart(random.randrange(0, 200), random.randrange(0, 100), 1))

while running:
    for event in pygame.event.get():
        if event.type == pygame.QUIT:
            running = False

    # player
    screen.fill("white")
    pygame.draw.circle(screen, "black", player_pos, submarine_size)
    keys = pygame.key.get_pressed()
    if keys[pygame.K_w]:
        player_pos.y -= 300 * dt
    if keys[pygame.K_s]:
        player_pos.y += 300 * dt
    if keys[pygame.K_a]:
        player_pos.x -= 300 * dt
    if keys[pygame.K_d]:
        player_pos.x += 300 * dt

    for tart in tarts:
        tart.render(screen)

    # flip() the display to put your work on screen
    pygame.display.flip()

    dt = clock.tick(60) / 1000

pygame.quit()

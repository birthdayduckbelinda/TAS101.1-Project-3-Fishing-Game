from scene import Scene
import pygame
from tart import Tart
import random
from submarine import Submarine

class Game:
    scene: Scene
    state: int

    screen: pygame.Surface
    clock: pygame.time.Clock
    running: bool
    player_pos: pygame.Vector2

    # tarts: list
    def init(self):
        pygame.init()
        self.screen = pygame.display.set_mode((1200, 900))
        self.clock = pygame.time.Clock()
        self.running = True
        self.player_pos = pygame.Vector2(self.screen.get_width() / 2, self.screen.get_height() / 2)
        # self.tarts = []
        self.scene = Scene()

        for i in range(5):
            self.scene.spawn(Tart(random.randrange(0, 200), random.randrange(0, 100), 1))

        self.scene.spawn(Submarine(400, 300, 1))

    def tick(self):
        self.scene.render(self.screen)
        for event in pygame.event.get():
            if event.type == pygame.QUIT:
                self.running = False
    
        # # player
        # screen.fill("white")
        # keys = pygame.key.get_pressed()
        # if keys[pygame.K_w]:
        #     player_pos.y -= 300 * dt
        # if keys[pygame.K_s]:
        #     player_pos.y += 300 * dt
        # if keys[pygame.K_a]:
        #     player_pos.x -= 300 * dt
        # if keys[pygame.K_d]:
        #     player_pos.x += 300 * dt
    
        # flip() the display to put your work on screen
        pygame.display.flip()
    
        dt = self.clock.tick(60) / 1000
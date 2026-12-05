import pygame
from moving_entity import MovingEntity

tick = 0
submarines = [pygame.transform.scale_by(pygame.image.load('submarine0000.png'), 0.2),
    pygame.transform.scale_by(pygame.image.load('submarine0004.png'), 0.2),
    pygame.transform.scale_by(pygame.image.load('submarine0008.png'), 0.2),
    pygame.transform.scale_by(pygame.image.load('submarine0012.png'), 0.2),]

tick += 1

class Submarine(MovingEntity):
    image = submarines[(tick // 8) % len(submarines)]
    pressed = pygame.key.get_pressed()
    scale = float
    def __init__(self, x, y, scale):
            self.x = x
            self.y = y
            self.scale = scale

    def render(self, screen: pygame.Surface):
            screen.blit(self.image, (self.x, self.y))
    def


    
            
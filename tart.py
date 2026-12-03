import pygame
from entity import Entity

tart_sprite = pygame.image.load('pecan tart.png') 

class Tart: 
    x: float
    y: float
    scale: float

    def __init__(self, x, y, scale):
        self.x = x
        self.y = y
        self.scale = scale

    def render(self, screen: pygame.Surface):
        screen.blit(tart_sprite, (self.x, self.y))
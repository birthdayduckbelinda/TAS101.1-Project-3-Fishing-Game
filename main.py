# Example file showing a basic pygame "game loop"
import pygame
import random
from tart import Tart
from game import Game

# pygame setup

game = Game() 
game.init()

while game.running:
    game.tick()
   

pygame.quit()

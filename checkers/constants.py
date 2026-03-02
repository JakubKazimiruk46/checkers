import pygame

WIDTH = 800
HEIGHT = 800
PADDING = 15
OUTLINE = 2
RADIUS = 15
ROWS, COLS = 8, 8
SQUARE_SIZE = WIDTH // COLS


#Colors 
RED = (255, 0, 0)
WHITE = (255, 255, 255)
BLACK = (0, 0, 0)
BLUE = (0, 0, 255)
GREEN = (0, 255, 0)

CROWN = pygame.transform.scale(pygame.image.load('checkers/assets/crown.png'), (45, 25))


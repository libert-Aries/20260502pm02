import pygame
import random
from settings import Settings

class Food:
    def __init__(self):
        self.position = (0, 0)
    
    def spawn(self, snake_body):
        while True:
            x = random.randint(0, Settings.GRID_WIDTH - 1)
            y = random.randint(0, Settings.GRID_HEIGHT - 1)
            new_position = (x, y)
            
            if new_position not in snake_body:
                self.position = new_position
                break
    
    def draw(self, surface):
        x = self.position[0] * Settings.GRID_SIZE
        y = self.position[1] * Settings.GRID_SIZE
        
        rect = pygame.Rect(x, y, Settings.GRID_SIZE - 1, Settings.GRID_SIZE - 1)
        pygame.draw.rect(surface, Settings.FOOD_COLOR, rect)

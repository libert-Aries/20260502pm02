import pygame
from settings import Settings

class Direction:
    UP = (0, -1)
    DOWN = (0, 1)
    LEFT = (-1, 0)
    RIGHT = (1, 0)

class Snake:
    def __init__(self):
        self.reset()
    
    def reset(self):
        start_x = Settings.GRID_WIDTH // 2
        start_y = Settings.GRID_HEIGHT // 2
        self.body = [
            (start_x, start_y),
            (start_x - 1, start_y),
            (start_x - 2, start_y)
        ]
        self.direction = Direction.RIGHT
        self.next_direction = Direction.RIGHT
        self.grow = False
    
    @property
    def head(self):
        return self.body[0]
    
    def change_direction(self, new_direction):
        if (new_direction[0] != -self.direction[0] or 
            new_direction[1] != -self.direction[1]):
            self.next_direction = new_direction
    
    def move(self):
        self.direction = self.next_direction
        new_head = (
            self.head[0] + self.direction[0],
            self.head[1] + self.direction[1]
        )
        self.body.insert(0, new_head)
        
        if not self.grow:
            self.body.pop()
        self.grow = False
    
    def add_segment(self):
        self.grow = True
    
    def check_wall_collision(self):
        head_x, head_y = self.head
        return (
            head_x < 0 or 
            head_x >= Settings.GRID_WIDTH or 
            head_y < 0 or 
            head_y >= Settings.GRID_HEIGHT
        )
    
    def check_self_collision(self):
        return self.head in self.body[1:]
    
    def check_collision(self):
        return self.check_wall_collision() or self.check_self_collision()
    
    def draw(self, surface):
        for index, segment in enumerate(self.body):
            x = segment[0] * Settings.GRID_SIZE
            y = segment[1] * Settings.GRID_SIZE
            
            if index == 0:
                color = Settings.SNAKE_HEAD_COLOR
            else:
                color = Settings.SNAKE_COLOR
            
            rect = pygame.Rect(x, y, Settings.GRID_SIZE - 1, Settings.GRID_SIZE - 1)
            pygame.draw.rect(surface, color, rect)

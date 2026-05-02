import pygame
import sys
from settings import Settings
from snake import Snake, Direction
from food import Food

class Game:
    def __init__(self):
        pygame.init()
        pygame.display.set_caption("贪吃蛇游戏")
        
        self.screen = pygame.display.set_mode((Settings.WIDTH, Settings.HEIGHT))
        self.clock = pygame.time.Clock()
        pygame.font.init()
        try:
            self.font = pygame.font.SysFont("microsoftyahei,simhei,simsun,arial", 36)
            self.large_font = pygame.font.SysFont("microsoftyahei,simhei,simsun,arial", 72)
        except:
            self.font = pygame.font.Font(None, 36)
            self.large_font = pygame.font.Font(None, 72)
        
        self.snake = Snake()
        self.food = Food()
        self.food.spawn(self.snake.body)
        
        self.score = 0
        self.game_over = False
        self.running = True
    
    def handle_events(self):
        for event in pygame.event.get():
            if event.type == pygame.QUIT:
                self.running = False
            
            elif event.type == pygame.KEYDOWN:
                if self.game_over:
                    if event.key == pygame.K_SPACE:
                        self.reset_game()
                    elif event.key == pygame.K_ESCAPE:
                        self.running = False
                else:
                    if event.key == pygame.K_UP or event.key == pygame.K_w:
                        self.snake.change_direction(Direction.UP)
                    elif event.key == pygame.K_DOWN or event.key == pygame.K_s:
                        self.snake.change_direction(Direction.DOWN)
                    elif event.key == pygame.K_LEFT or event.key == pygame.K_a:
                        self.snake.change_direction(Direction.LEFT)
                    elif event.key == pygame.K_RIGHT or event.key == pygame.K_d:
                        self.snake.change_direction(Direction.RIGHT)
    
    def update(self):
        if self.game_over:
            return
        
        self.snake.move()
        
        if self.snake.head == self.food.position:
            self.score += 10
            self.snake.add_segment()
            self.food.spawn(self.snake.body)
        
        if self.snake.check_collision():
            self.game_over = True
    
    def draw_grid(self):
        for x in range(0, Settings.WIDTH, Settings.GRID_SIZE):
            pygame.draw.line(self.screen, Settings.GRID_COLOR, 
                           (x, 0), (x, Settings.HEIGHT))
        for y in range(0, Settings.HEIGHT, Settings.GRID_SIZE):
            pygame.draw.line(self.screen, Settings.GRID_COLOR, 
                           (0, y), (Settings.WIDTH, y))
    
    def draw_score(self):
        score_text = self.font.render(f"得分: {self.score}", True, Settings.TEXT_COLOR)
        self.screen.blit(score_text, (10, 10))
    
    def draw_game_over(self):
        overlay = pygame.Surface((Settings.WIDTH, Settings.HEIGHT))
        overlay.set_alpha(128)
        overlay.fill(Settings.BLACK)
        self.screen.blit(overlay, (0, 0))
        
        game_over_text = self.large_font.render("游戏结束", True, Settings.RED)
        score_text = self.font.render(f"最终得分: {self.score}", True, Settings.TEXT_COLOR)
        restart_text = self.font.render("按 空格键 重新开始 | ESC 退出", True, Settings.TEXT_COLOR)
        
        text_rect = game_over_text.get_rect(center=(Settings.WIDTH // 2, Settings.HEIGHT // 2 - 60))
        self.screen.blit(game_over_text, text_rect)
        
        score_rect = score_text.get_rect(center=(Settings.WIDTH // 2, Settings.HEIGHT // 2))
        self.screen.blit(score_text, score_rect)
        
        restart_rect = restart_text.get_rect(center=(Settings.WIDTH // 2, Settings.HEIGHT // 2 + 50))
        self.screen.blit(restart_text, restart_rect)
    
    def draw(self):
        self.screen.fill(Settings.BG_COLOR)
        self.draw_grid()
        self.food.draw(self.screen)
        self.snake.draw(self.screen)
        self.draw_score()
        
        if self.game_over:
            self.draw_game_over()
        
        pygame.display.flip()
    
    def reset_game(self):
        self.snake.reset()
        self.food.spawn(self.snake.body)
        self.score = 0
        self.game_over = False
    
    def run(self):
        while self.running:
            self.handle_events()
            self.update()
            self.draw()
            self.clock.tick(Settings.FPS)
        
        pygame.quit()
        sys.exit()

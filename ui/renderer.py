import pygame
from config import WIDTH, HEIGHT, SKY, BIRD_COLOR, PIPE_COLOR, PIPE_BORDER, WHITE, BLACK

class Renderer:
    def __init__(self, screen):
        self.screen = screen
        self.font = pygame.font.SysFont(None, 48)        # big font for score
        self.small_font = pygame.font.SysFont(None, 32)  # small font for messages

    def draw(self, bird, pipes, score, best_score, game_over, started):
        self.screen.fill(SKY)  # paint background first, every frame

        # Draw each pipe as two rectangles: top and bottom
        for pipe in pipes:
            top_rect = pygame.Rect(pipe.x, 0, pipe.width, pipe.top_height)
            bottom_rect = pygame.Rect(pipe.x, pipe.bottom_y, pipe.width, HEIGHT - pipe.bottom_y)
            pygame.draw.rect(self.screen, PIPE_COLOR, top_rect)
            pygame.draw.rect(self.screen, PIPE_BORDER, top_rect, 3)     # 3 = border thickness
            pygame.draw.rect(self.screen, PIPE_COLOR, bottom_rect)
            pygame.draw.rect(self.screen, PIPE_BORDER, bottom_rect, 3)

        # Bird: yellow circle + black eye. int() because gravity makes y a float
        pygame.draw.circle(self.screen, BIRD_COLOR, (int(bird.x), int(bird.y)), bird.radius)
        pygame.draw.circle(self.screen, BLACK, (int(bird.x) + 6, int(bird.y) - 5), 4)  # eye offset

        # Score centered at top
        score_text = self.font.render(str(score), True, WHITE)
        self.screen.blit(score_text, (WIDTH // 2 - score_text.get_width() // 2, 30))
        
        # Best score small at top-left corner
        best_text = self.small_font.render(f"Best: {best_score}", True, WHITE)
        self.screen.blit(best_text, (10, 10))

        if not started:
            self._draw_center_text("Press SPACE to start", 240)
            self._draw_center_text("Q to quit", 285)  # show quit key
        if game_over:
            self._draw_center_text("Game Over", 210)
            self._draw_center_text("Press R to restart", 265)
            self._draw_center_text("Q to quit", 310)

        pygame.display.flip()  # show everything we just drew

    def _draw_center_text(self, text, y):
        # Helper: draw text centered horizontally at height y
        surface = self.small_font.render(text, True, WHITE)
        x = WIDTH // 2 - surface.get_width() // 2
        self.screen.blit(surface, (x, y))
import pygame
from config import WIDTH, HEIGHT, FPS, TITLE, PIPE_INTERVAL
from core.bird import Bird
from core.pipe import Pipe
from core.storage import load_best_score, save_best_score
from ui.renderer import Renderer

class Game:
    def __init__(self):
        pygame.init()
        self.screen = pygame.display.set_mode((WIDTH, HEIGHT))
        pygame.display.set_caption(TITLE)
        self.clock = pygame.time.Clock()       # controls FPS
        self.renderer = Renderer(self.screen)  # drawing only
        self.best_score = load_best_score()  # load saved best, or 0 first time        
        self.reset()

    def reset(self):
        self.bird = Bird()
        self.pipes = []              # empty list, pipes spawn over time
        self.score = 0
        self.game_over = False
        self.started = False         # False = waiting for first SPACE
        self.last_pipe_time = pygame.time.get_ticks()  # timer for spawning

    def run(self):
        running = True
        while running:               # main game loop
            running = self._handle_events()
            if self.started and not self.game_over:
                self._update()       # only move things if playing
            self.renderer.draw(self.bird, self.pipes, self.score, self.best_score, self.game_over, self.started)
            self.clock.tick(FPS)     # wait so game runs at 60 FPS
        pygame.quit()

    def _handle_events(self):
        for event in pygame.event.get():
            if event.type == pygame.QUIT:      # click X to close
                return False            
            if event.type == pygame.KEYDOWN:                           
                if event.key == pygame.K_q:  # Q quits anytime
                    return False                
                if event.key == pygame.K_SPACE and not self.game_over:
                    self.started = True        # first SPACE starts game
                    self.bird.jump()
                if event.key == pygame.K_r and self.game_over:
                    self.reset()               # R restarts after death
        return True

    def _update(self):
        self.bird.update()           # apply gravity

        # Spawn a new pipe every PIPE_INTERVAL milliseconds
        now = pygame.time.get_ticks()
        if now - self.last_pipe_time > PIPE_INTERVAL:
            self.pipes.append(Pipe())
            self.last_pipe_time = now

        for pipe in self.pipes:
            pipe.update()            # move pipe left
            # Bird passed pipe? Score +1, only once thanks to passed flag
            if not pipe.passed and pipe.x + pipe.width < self.bird.x:
                pipe.passed = True
                self.score += 1

        # Keep only pipes still on screen, delete old ones
        self.pipes = [p for p in self.pipes if not p.is_off_screen()]

        if self._check_collision():
            self.game_over = True
            if self.score > self.best_score:  # new record?
                self.best_score = self.score
                save_best_score(self.best_score)  # write to file

    def _check_collision(self):
        if self.bird.y - self.bird.radius < 0:        # hit ceiling
            return True
        if self.bird.y + self.bird.radius > HEIGHT:   # hit floor
            return True

        # Bird is a circle, cheat with invisible square around it
        bird_rect = pygame.Rect(
            self.bird.x - self.bird.radius,
            self.bird.y - self.bird.radius,
            self.bird.radius * 2,
            self.bird.radius * 2,
        )
        for pipe in self.pipes:
            top_rect = pygame.Rect(pipe.x, 0, pipe.width, pipe.top_height)
            bottom_rect = pygame.Rect(pipe.x, pipe.bottom_y, pipe.width, HEIGHT - pipe.bottom_y)
            if bird_rect.colliderect(top_rect) or bird_rect.colliderect(bottom_rect):
                return True          # hit a pipe
        return False                 # safe, still alive
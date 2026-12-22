import random
from config import WIDTH, HEIGHT, PIPE_WIDTH, PIPE_GAP, PIPE_SPEED

class Pipe:
    def __init__(self):
        self.x = WIDTH           # start at right edge, just off screen
        self.width = PIPE_WIDTH
        self.speed = PIPE_SPEED
        self.passed = False      # has bird passed this pipe? for scoring

        # Pick random center for the gap, not too high, not too low
        gap_center = random.randint(150, HEIGHT - 150)
        self.top_height = gap_center - PIPE_GAP // 2    # top pipe ends here
        self.bottom_y = gap_center + PIPE_GAP // 2      # bottom pipe starts here
        # Space between top_height and bottom_y = PIPE_GAP, fly through it

    def update(self):
        self.x -= self.speed     # move left towards bird every frame

    def is_off_screen(self):
        return self.x + self.width < 0  # fully past left edge? delete it
from config import HEIGHT, BIRD_X, BIRD_RADIUS, GRAVITY, JUMP_STRENGTH, MAX_FALL_SPEED

class Bird:
    def __init__(self):
        self.x = BIRD_X              # bird never moves left/right, world moves
        self.y = HEIGHT // 2         # start in middle of screen
        self.radius = BIRD_RADIUS    # size of circle
        self.velocity = 0            # current falling speed, 0 = floating

    def jump(self):
        # Don't move up directly, set speed up, gravity will slow it
        self.velocity = JUMP_STRENGTH  # negative = up

    def update(self):
        self.velocity += GRAVITY     # gravity pulls down a little every frame
        if self.velocity > MAX_FALL_SPEED:
            self.velocity = MAX_FALL_SPEED  # cap fall speed, no meteor mode
        self.y += self.velocity      # move bird by its current speed

    def reset(self):
        self.y = HEIGHT // 2         # back to middle
        self.velocity = 0            # stop falling
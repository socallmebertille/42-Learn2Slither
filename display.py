import os
os.environ['PYGAME_HIDE_SUPPORT_PROMPT'] = '1'
import pygame  # noqa: E402

# size of one cell, in pixels
CELL = 40
COLORS = {
    '0': (30, 30, 30),
    'H': (0, 90, 255),
    'S': (0, 160, 255),
    'G': (0, 200, 0),
    'R': (220, 0, 0),
}


class Display:
    def __init__(self, size, speed, step_by_step):
        pygame.init()
        self.screen = pygame.display.set_mode((size * CELL, size * CELL))
        pygame.display.set_caption("Learn2Slither")
        self.clock = pygame.time.Clock()
        self.speed = speed              # moves per second
        self.step_by_step = step_by_step

    def draw(self, board):
        """Draw every cell of the board in the window."""
        self.screen.fill(COLORS['0'])
        for i in range(board.size):
            for j in range(board.size):
                cell = board.board[i, j]
                if cell != '0':
                    rect = (j * CELL, i * CELL, CELL - 1, CELL - 1)
                    pygame.draw.rect(self.screen, COLORS[cell], rect)
        pygame.display.flip()

    def close(self):
        """Close the window."""
        pygame.quit()

    def wait(self):
        """Pause between two moves: a delay, or a key in step-by-step."""
        while True:
            for event in pygame.event.get():
                if event.type == pygame.QUIT:
                    # same path as Ctrl+C: snake.py saves and exits cleanly
                    raise KeyboardInterrupt
                if event.type == pygame.KEYDOWN and self.step_by_step:
                    return
            if not self.step_by_step:
                self.clock.tick(self.speed)
                return
            self.clock.tick(30)

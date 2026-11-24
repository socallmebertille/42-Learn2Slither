import numpy as np


def get_vision(board):
    """Return what the snake sees from its head, in the 4 directions."""
    i, j = board.snake[0]
    right = board.board[i, j + 1:].tolist() + ['W']
    left = board.board[i, :j][::-1].tolist() + ['W']
    up = board.board[:i, j][::-1].tolist() + ['W']
    down = board.board[i + 1:, j].tolist() + ['W']
    return {'UP': up, 'DOWN': down, 'LEFT': left, 'RIGHT': right}


def display_vision(board):
    """Print the snake's vision as a cross, like the subject's figure."""
    i, j = board.snake[0]
    walled = np.pad(board.board, 1, constant_values='W')
    hi, hj = i + 1, j + 1          # head position in the walled grid
    for r in range(len(walled)):
        row = []
        for c in range(len(walled)):
            if r == hi or c == hj:        # on the head's row or column?
                row.append(walled[r, c])  # what is in that cell
            else:
                row.append(' ')
        print(' '.join(row).rstrip())

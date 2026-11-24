import numpy as np


DIRECTIONS = ('UP', 'DOWN', 'LEFT', 'RIGHT')
REWARDS = {
    'GREEN': 20,
    'RED': -10,
    'MOVE': -0.5,
    'WALL': -50,
    'SELF': -50,
    'ZERO_LENGTH': -50,
}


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


def get_state(vision):
    """Summarize the vision: first object seen and whether it is adjacent."""
    state = []
    for direction in DIRECTIONS:
        cells = vision[direction]
        for k, cell in enumerate(cells):
            # find the index of the first cell that is not '0'
            # add that cell and (index == 0) to state
            if cell != '0':
                state.append((cell, k == 0))
                break
    return tuple(state)


def get_reward(event):
    """Return the reward the agent gets for this event."""
    return REWARDS[event]

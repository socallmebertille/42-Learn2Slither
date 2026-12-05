import random

import numpy as np

SIZE = 5
ACTIONS = ['LEFT', 'RIGHT']
ALPHA = 0.1
GAMMA = 0.9
EPSILON = 0.1    # 10% of random actions


def step(state, action):
    """Return (new_state, reward, done)."""
    # LEFT: one cell left, but never below 0
    if action == 'LEFT':
        new_state = max(0, state - 1)
    # RIGHT: one cell right
    else:
        new_state = state + 1
    # reaching cell 4: reward 10, done
    if new_state == SIZE - 1:
        return new_state, 10, True
    # otherwise: reward -1, not done
    else:
        return new_state, -1, False


def choose_action(q, state):
    """Return the index of the action: 0 for LEFT, 1 for RIGHT."""
    # with probability EPSILON: a random action
    if random.random() < EPSILON:
        return random.randint(0, len(ACTIONS) - 1)
    # otherwise: the action with the best score (np.argmax)
    return np.argmax(q[state])


if __name__ == "__main__":
    # one row per cell, one column per action
    q = np.zeros((SIZE, len(ACTIONS)))
    for episode in range(50):
        state = 0
        done = False
        while not done:
            # choose, step, update q, move to the new state
            a = choose_action(q, state)
            new_state, reward, done = step(state, ACTIONS[a])
            target = reward + GAMMA * np.max(q[new_state])
            q[state, a] += ALPHA * (target - q[state, a])
            state = new_state
    print(q)

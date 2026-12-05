import random

import numpy as np

from interpreter import DIRECTIONS


class Agent:
    def __init__(self, alpha=0.1, gamma=0.9, epsilon=1.0):
        self.alpha = alpha
        self.gamma = gamma
        self.epsilon = epsilon
        self.q = {}

    def _scores(self, state):
        """Return the 4 scores of this state, creating them if new."""
        if state not in self.q:
            self.q[state] = np.zeros(len(DIRECTIONS))
        return self.q[state]

    def choose_action(self, state):
        """Return a direction name: random or the best known one."""
        # with probability EPSILON: a random action
        if random.random() < self.epsilon:
            return random.choice(DIRECTIONS)
        # otherwise: the action with the best score (np.argmax)
        index = np.argmax(self._scores(state))
        return DIRECTIONS[index]

    def learn(self, state, action, reward, new_state, done):
        """Update the score of `action` in `state`."""
        a = DIRECTIONS.index(action)
        if done:
            target = reward
        else:
            target = reward + self.gamma * np.max(self._scores(new_state))
        # update the Q-value of the state
        scores = self._scores(state)
        scores[a] += self.alpha * (target - scores[a])


if __name__ == "__main__":
    agent = Agent()
    s = (('W', False), ('G', False), ('W', False), ('S', True))
    agent.learn(s, 'DOWN', 20, None, True)
    print(agent.q[s])

import ast
import json
import numpy as np


def save(agent, path):
    """Write the Q-table to a JSON file."""
    data = {repr(state): scores.tolist() for state, scores in agent.q.items()}
    with open(path, 'w') as f:
        json.dump(data, f)


def load(agent, path):
    """Read the Q-table from a JSON file written by save()."""
    with open(path) as f:
        data = json.load(f)
    agent.q = {ast.literal_eval(key): np.array(scores)
               for key, scores in data.items()}

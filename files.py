import ast
import json
import numpy as np


def save(self, path):
    """Write the Q-table to a JSON file."""
    data = {repr(state): scores.tolist() for state, scores in self.q.items()}
    with open(path, 'w') as f:
        json.dump(data, f)


def load(self, path):
    """Read the Q-table from a JSON file written by save()."""
    with open(path) as f:
        data = json.load(f)
    self.q = {ast.literal_eval(key): np.array(scores)
              for key, scores in data.items()}

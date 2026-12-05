import ast
import json
import numpy as np

from interpreter import DIRECTIONS


def save(agent, path):
    """Write the Q-table to a JSON file."""
    data = {repr(state): scores.tolist() for state, scores in agent.q.items()}
    with open(path, 'w') as f:
        json.dump(data, f)


def load(agent, path):
    """Read the Q-table from a JSON file written by save()."""
    with open(path) as f:
        data = json.load(f)
    if not isinstance(data, dict):
        raise ValueError("model must be a JSON object")
    q = {}
    for key, scores in data.items():
        state = ast.literal_eval(key)
        if not isinstance(state, tuple):
            raise ValueError(f"invalid state {key!r}")
        if (not isinstance(scores, list) or len(scores) != len(DIRECTIONS)
                or not all(isinstance(s, (int, float))
                           and not isinstance(s, bool) for s in scores)):
            raise ValueError(f"invalid scores for state {key}: "
                             f"expected {len(DIRECTIONS)} numbers")
        q[state] = np.array(scores, dtype=float)
    agent.q = q

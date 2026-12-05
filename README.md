<div align="center" class="text-center">
  <h1>42-Learn2Slither</h1>
  
  <img alt="last-commit" src="https://img.shields.io/github/last-commit/socallmebertille/42-Learn2Slither?style=flat&amp;logo=git&amp;logoColor=white&amp;color=0080ff" class="inline-block mx-1" style="margin: 0px 2px;">
  <img alt="repo-top-language" src="https://img.shields.io/github/languages/top/socallmebertille/42-Learn2Slither?style=flat&amp;color=0080ff" class="inline-block mx-1" style="margin: 0px 2px;">
  <img alt="repo-language-count" src="https://img.shields.io/github/languages/count/socallmebertille/42-Learn2Slither?style=flat&amp;color=0080ff" class="inline-block mx-1" style="margin: 0px 2px;">
  <p><em>Built with the tools and technologies:</em></p>
  <img alt="Markdown" src="https://img.shields.io/badge/Markdown-000000.svg?style=flat&amp;logo=Markdown&amp;logoColor=white" class="inline-block mx-1" style="margin: 0px 2px;">
  <img alt="GNU%20Bash" src="https://img.shields.io/badge/GNU%20Bash-4EAA25.svg?style=flat&amp;logo=GNU-Bash&amp;logoColor=white" class="inline-block mx-1" style="margin: 0px 2px;">
  <img alt="Python" src="https://img.shields.io/badge/python-2496ED.svg?style=flat&amp;logo=python&amp;logoColor=white" class="inline-block mx-1" style="margin: 0px 2px;">
</div>

<h2>Table of Contents</h2>
<ul class="list-disc pl-4 my-0">
  <li class="my-0"><a href="#overview">Overview</a></li>
  <ul class="list-disc pl-4 my-0">
    <li class="my-0"><a href="#project-installation">Project installation</a></li>
    <li class="my-0"><a href="#few-python-notions">Few Python notions</a></li>
    <li class="my-0"><a href="#reinforcement-learning-and-q-learning">Reinforcement learning and Q-learning</a></li>
  </ul>
  <li class="my-0"><a href="#snake">Snake</a>
  <ul class="list-disc pl-4 my-0">
    <li class="my-0"><a href="#architecture">Architecture</a></li>
    <li class="my-0"><a href="#usage">Usage</a></li>
    <li class="my-0"><a href="#board">Board</a></li>
    <li class="my-0"><a href="#vision-and-state">Vision and state</a></li>
    <li class="my-0"><a href="#rewards">Rewards</a></li>
    <li class="my-0"><a href="#agent">Agent</a></li>
    <li class="my-0"><a href="#training">Training</a></li>
    <li class="my-0"><a href="#models-and-results">Models and results</a></li>
  </ul>
  </li>
</ul>

<h2>Overview</h2>
<h3>Project installation</h3>

```bash
uv venv --python 3.13                           # creation (pygame 2.6.1 has no package for Python 3.14 yet)
source .venv/bin/activate                       # activation

uv pip install -r requirements.txt              # installation of dependencies (-r : read requirements from file)
```

<h3>Few Python notions</h3>

- `pygame` : the main functions

| Function                                  | Role                                                       |
| ----------------------------------------- | ---------------------------------------------------------- |
| `pygame.init()`                           | starts pygame, called once before anything else            |
| `pygame.display.set_mode((width, height))`| opens the window and returns the surface to draw on        |
| `pygame.display.set_caption("title")`     | title of the window                                        |
| `surface.fill(color)`                     | paints the whole surface with one color                    |
| `pygame.draw.rect(surface, color, (x, y, w, h))` | draws a rectangle                                   |
| `pygame.display.flip()`                   | shows on screen everything drawn since the last call       |
| `pygame.event.get()`                      | returns what happened in the window (keys, mouse, close)   |
| `pygame.time.Clock().tick(n)`             | waits just enough to run the loop `n` times per second     |
| `pygame.quit()`                           | closes the window and stops pygame                         |

> Colors are `(red, green, blue)` tuples, each between `0` and `255`.

- `pygame` : a frame, step by step

```mermaid
graph LR
    A[🎨 fill the background] --> B[🟦 draw the cells]
    B --> C[🖥️ flip]
    C --> D[⌨️ read the events]
    D --> E[⏱️ tick]
    E --> A
```

Nothing appears on screen until `flip()` : all the drawing is done in memory first, then shown at once, so the window never displays a half-drawn board.

- `pygame` : events

| Event type        | When                              | Used here for                    |
| ----------------- | --------------------------------- | -------------------------------- |
| `pygame.QUIT`     | the close button of the window    | stop the program cleanly         |
| `pygame.KEYDOWN`  | a key is pressed                  | next move in step-by-step mode   |

> **Trap:** the events must be read regularly, even when nothing is expected. Otherwise the system thinks the window is frozen ("not responding").

- `pygame` : coordinates

> **Trap:** pygame places a rectangle at `(x, y)`, i.e. **column first, then row**, with `(0, 0)` in the top left corner. The board uses `(row, column)`, so a cell `(i, j)` is drawn at `(j * CELL, i * CELL)`.

- `pygame` : hide the welcome message

pygame prints *"Hello from the pygame community"* when it is imported. An environment variable hides it, but it must be set **before** the import, which `flake8` does not like (E402). `# noqa` tells `flake8` to ignore one rule on one line, when breaking it is on purpose :

```python
os.environ['PYGAME_HIDE_SUPPORT_PROMPT'] = '1'
import pygame  # noqa: E402
```

- `argparse` with single dash options

```python
parser.add_argument('-sessions', type=int, default=10)    # read as args.sessions
parser.add_argument('-step-by-step', action='store_true') # read as args.step_by_step
```

<h3>Reinforcement learning and Q-learning</h3>

> **Reinforcement learning:** an agent learns how to behave in an environment by trial and error. Each action gives a reward (positive or negative), and the agent adapts to get the most rewards over time.

```mermaid
graph LR
    A[🐍 Board] -->|vision| B[🔎 Interpreter]
    B -->|state + reward| C[🧠 Agent]
    C -->|action UP / DOWN / LEFT / RIGHT| A
```

**Q-table**

The agent keeps a table of scores : for each **state** (what the snake sees) and each **action**, a Q-value that answers *"how good is it to do this action here, counting what comes next ?"*. At the beginning, every score is `0`.

**Update rule**

After each action, the score of the action that was just played moves a little towards *"reward received + best score of the next state"* :

$$Q(s, a) \leftarrow Q(s, a) + \alpha \left[ r + \gamma \max_{a'} Q(s', a') - Q(s, a) \right]$$

Where:
- $s$ = state where the action was played, $s'$ = state reached after it
- $a$ = action played
- $r$ = reward received
- $\alpha$ = learning rate : how much the score is corrected each time
- $\gamma$ = discount factor : how much the future matters compared to the immediate reward

> If the game is over, there is no next state : the target is only $r$.

This is how good news **travels back** : the cell next to an apple learns first that going there pays, then the cell before it learns that it leads to a good cell, and so on.

**Exploration VS exploitation**

| | Exploration | Exploitation |
| --- | --- | --- |
| Action | random | best known score |
| Goal | discover new situations | use what was learned |
| Probability | $\epsilon$ | $1 - \epsilon$ |

$\epsilon$ starts at `1` (only random moves) and decreases to `0.01` during the first 80% of the training.

**Hyperparameters used**

| Name | Value |
| --- | --- |
| $\alpha$ (learning rate) | `0.1` |
| $\gamma$ (discount factor) | `0.9` |
| $\epsilon$ (exploration) | `1` → `0.01` |

> `qlearning_corridor_example.py` is a tiny example to understand the algorithm before the snake : a corridor of 5 cells with a treasure at the end. After 50 games, the Q-table shows that `RIGHT` is always better, with scores growing closer to the treasure.

```bash
python qlearning_corridor_example.py
```


<h2>Snake</h2>
<h3>Architecture</h3>

```bash
learn2slither/
├── models/                          # Trained models (Q-tables in JSON)
│   ├── 1sess.txt
│   ├── 10sess.txt
│   ├── 100sess.txt
│   ├── 1000sess.txt
│   └── 10000sess.txt
├── agent.py                         # Q-learning agent : Q-table, choice of the action, update
├── board.py                         # Environment : 10x10 board, snake, apples, moves and rules
├── display.py                       # pygame window, speed and step-by-step mode
├── files.py                         # Save and load a model
├── interpreter.py                   # Vision of the snake, state given to the agent, rewards
├── qlearning_corridor_example.py    # Q-learning on a 5 cells corridor, to learn the algorithm
└── snake.py                         # Main entry point : CLI, training and evaluation loop

```

<h3>Usage</h3>

```bash
usage: snake.py [-h] [-sessions SESSIONS] [-save SAVE] [-load LOAD]
                [-dontlearn] [-visual {on,off}] [-speed SPEED] [-step-by-step]

Learn2Slither

options:
  -h, --help          show this help message and exit
  -sessions SESSIONS
  -save SAVE          file to save the model to
  -load LOAD          file to load a model from
  -dontlearn
  -visual {on,off}
  -speed SPEED        moves per second when visual is on
  -step-by-step
```

Train a new model :
```bash
python snake.py -sessions 1000 -save models/1000sess.txt
```

Evaluate a model without changing it :
```bash
python snake.py -load models/10000sess.txt -sessions 10 -dontlearn
```

Watch a model play :
```bash
python snake.py -visual on -speed 10 -load models/10000sess.txt -sessions 1 -dontlearn
python snake.py -visual on -load models/100sess.txt -sessions 1 -dontlearn -step-by-step
```

<h3>Board</h3>

Implementation :

- **Size** : 10 x 10 cells, positions are `(row, column)` with `(0, 0)` in the top left corner
- **Spawns** : a snake of 3 contiguous cells, 2 green apples and 1 red apple, each on a random free cell
- **Moves** : the snake is a list of positions, head first. A move adds the new head at the front and removes the tail

| Event | Snake | Returned by `move` |
| --- | --- | --- |
| Empty cell | same length (tail removed) | `MOVE` |
| Green apple | +1 (tail kept), a new green apple appears | `GREEN` |
| Red apple | -1 (one more cell removed), a new red apple appears | `RED` |
| Wall | game over | `WALL` |
| Own body | game over | `SELF` |
| Length reaches 0 | game over | `ZERO_LENGTH` |

> The tail is removed **before** checking the collision with the body : the snake is allowed to move to the cell its tail is leaving.

<h3>Vision and state</h3>

The snake only sees in the 4 directions from its head, until the wall. This is printed in the terminal before each action :

```
            W
            0
            0
            R
            0
            0
W 0 0 0 0 0 H S S 0 0 W
            0
            0
            0
            0
            W
```

Giving the whole vision to the agent would create billions of different states : it would almost never see the same situation twice, and could not learn. The interpreter **summarizes** it, using only what the snake sees :

- **For each direction** (`UP`, `DOWN`, `LEFT`, `RIGHT`, always in this order) :
  - the first object seen : `W`, `S`, `G` or `R`
  - whether it is adjacent to the head

```python
(('R', False), ('W', False), ('W', False), ('S', True))
#   UP            DOWN          LEFT          RIGHT
```

This gives a few thousand possible states at most, which a Q-table handles well.

> Another option was tested : 3 yes/no questions per direction (danger adjacent ? green apple visible ? red apple adjacent ?). It learns faster with little training, but the *first object seen* lives longer and reaches higher lengths after a long training.

<h3>Rewards</h3>

| Event | Reward | Why |
| --- | --- | --- |
| `GREEN` | `+20` | the goal : eat as many as possible |
| `RED` | `-10` | bad, but not deadly |
| `MOVE` | `-0.5` | a small cost per move, so that the snake looks for apples instead of wandering |
| `WALL`, `SELF`, `ZERO_LENGTH` | `-50` | the worst thing that can happen |

> What matters most is the **order** : death < red apple < move < green apple.

<h3>Agent</h3>

Implementation :

- **Stores** : the Q-table in a `dict`, state → 4 scores (one per direction). A new state is added with 4 scores at `0` the first time it is seen
- **Chooses** : a random direction with probability $\epsilon$, otherwise the direction with the best score
- **Learns** : applies the update rule after each move, with no future when the game is over
- **Saves / loads** : the Q-table as JSON in a `.txt` file, states written as text with `repr` and read back with `ast.literal_eval` (safe : reading a model cannot run any code)

<h3>Training</h3>

Run :
```bash
python snake.py -sessions [number of games] -save models/[name].txt
```

Implementation :

- **Plays** : one game per session on a new random board
- **Decreases** : $\epsilon$ from `1` to `0.01` over the first 80% of the sessions
- **Stops a game** : on game over, or after 200 moves without eating a green apple, so that a snake turning in circles cannot run forever
- **Displays** : `Game over, max length = X, max duration = Y`, the best length and lifetime over all the sessions
- **Saves** : the model if `-save` is given

> Training is fast without the window : about 1 second for 1 000 games, a few seconds for 10 000.

<h3>Models and results</h3>

Each model is trained from scratch, then evaluated with `-dontlearn` on series of 10 games :

| Model | Max length | Max duration |
| --- | --- | --- |
| `1sess.txt` | 3 - 5 | 9 - 10 |
| `10sess.txt` | 4 - 5 | 12 - 16 |
| `100sess.txt` | 4 - 6 | 24 - 200 |
| `1000sess.txt` | **13 - 21** | 102 - 237 |
| `10000sess.txt` | **25 - 41** | 243 - 532 |

- **1 to 100 games** : the agent mostly explored at random, it learned to avoid walls but not yet to look for apples (a max duration of 200 means it turned in circles until the hunger limit)
- **1 000 games** : the goal of the subject (length 10) is reached
- **10 000 games** : around 30 cells, sometimes over 35

> The results change from one run to another, because the board and the apples are random. Evaluate on more games (`-sessions 100`) to get a more stable value.

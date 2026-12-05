import argparse
import sys
from agent import Agent
from board import Board
from display import Display
from files import save, load
from interpreter import display_vision, get_reward, get_state, get_vision

GAME_OVER = ('WALL', 'SELF', 'ZERO_LENGTH')
# moves without a green apple before we stop the game to avoid infinite loop
MAX_HUNGER = 200


def parse_args():
    parser = argparse.ArgumentParser(description="Learn2Slither")
    parser.add_argument('-sessions', type=int, default=10)
    parser.add_argument('-save', help="file to save the model to")
    parser.add_argument('-load', help="file to load a model from")
    parser.add_argument('-dontlearn', action='store_true')
    parser.add_argument('-visual', choices=['on', 'off'], default='off')
    parser.add_argument('-speed', type=int, default=5,
                        help="moves per second when visual is on")
    parser.add_argument('-step-by-step', action='store_true')
    return parser.parse_args()


def play_session(agent, learn=True, display=None):
    """Play one game. Return (max length, duration)."""
    board = Board()
    if display is not None:
        display.draw(board)
    state = get_state(get_vision(board))
    max_length = len(board.snake)
    duration = 0
    hunger = 0
    while hunger < MAX_HUNGER:
        if display is not None:
            display_vision(board)
        # 1. the agent chooses an action, the board plays it
        action = agent.choose_action(state)
        if display is not None:
            print(action)
        move = board.move(action)
        if display is not None:
            display.draw(board)
            display.wait()
        # 2. duration + 1; hunger back to 0 on 'GREEN', else + 1
        duration += 1
        if move == 'GREEN':
            hunger = 0
        else:
            hunger += 1
        # 3. done = is the game over?
        done = move in GAME_OVER
        # 4. new_state = None if done, else the state seen now
        if done:
            new_state = None
        else:
            new_state = get_state(get_vision(board))
        # 5. if learn: agent.learn(...) with get_reward(event)
        if learn:
            agent.learn(state, action, get_reward(move), new_state, done)
        # 6. if done: stop the loop
        if done:
            break
        # 7. update max_length, then state = new_state
        max_length = max(max_length, len(board.snake))
        state = new_state
    return max_length, duration


if __name__ == "__main__":
    args = parse_args()
    sessions = args.sessions
    agent = Agent()
    if args.load:
        try:
            load(agent, args.load)
        except (OSError, ValueError, SyntaxError, AttributeError) as e:
            print(f"Cannot load model from {args.load}: {e}")
            sys.exit(1)
        print(f"Load trained model from {args.load}")
    best_length, best_duration = 0, 0
    if args.dontlearn:
        agent.epsilon = 0
    if args.visual == 'on':
        display = Display(10, args.speed, args.step_by_step)
    else:
        display = None
    session = 0
    try:
        for session in range(sessions):
            if not args.dontlearn:
                # decrease epsilon from 1 to 0.01 over the sessions
                agent.epsilon = max(0.01, 1 - session / (0.8 * sessions))
            length, duration = play_session(agent, learn=not args.dontlearn,
                                            display=display)
            best_length = max(best_length, length)
            best_duration = max(best_duration, duration)
    except KeyboardInterrupt:
        # Ctrl+C or window closed: stop here, but still print and save
        print("\nInterrupted, stopping after "
              f"{session} complete session(s)")
    finally:
        if display is not None:
            display.close()
    print(f"Game over, max length = {best_length}, "
          f"max duration = {best_duration}")
    if args.save:
        try:
            save(agent, args.save)
        except OSError as e:
            print(f"Cannot save model to {args.save}: {e}")
            sys.exit(1)
        print(f"Save learning state in {args.save}")

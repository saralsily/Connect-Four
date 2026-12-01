
import time
from board import create_board, display_board, apply_move
from board import YELLOW, RED, game_result, legal_moves
from alpha_beta import get_best_move
from mcts import mcts_move

TIME_LIMIT = 30 * 60


def get_human_move(board):
    while True:
        try:
            column = int(input("Enter column (1-7): ")) - 1

            if column in legal_moves(board):
                return column

            print("Invalid move. Try again.")

        except ValueError:
            print("Please enter a number.")


def play_game(yellow_agent, red_agent, yellow_setting, red_setting):

    board = create_board()
    player = YELLOW
    moves = 0

    start = time.perf_counter()
    deadline = start + TIME_LIMIT
    result = "ongoing"

    display_board(board)

    while game_result(board) == "ongoing":

        if time.perf_counter() >= deadline:
            result = "timeout"
            break

        if player == YELLOW:
            agent = yellow_agent
            setting = yellow_setting
            color = "Yellow"
        else:
            agent = red_agent
            setting = red_setting
            color = "Red"

        print(color, "-", agent, flush=True)

        try:
            if agent == "Human":
                column = get_human_move(board)

            elif agent == "Alpha-Beta":
                column, score = get_best_move(
                    board, setting, player,
                    deadline=deadline
                )

            elif agent == "MCTS":
                column = mcts_move(board, player, setting)

            else:
                raise ValueError("Invalid agent")

        except TimeoutError:
            result = "timeout"
            break

        if time.perf_counter() >= deadline:
            result = "timeout"
            break

        print("Selected column:", column + 1)

        if column not in legal_moves(board):
            raise ValueError("Invalid move")

        board = apply_move(board, column, player)
        moves += 1

        display_board(board)

        result = game_result(board)

        if player == YELLOW:
            player = RED
        else:
            player = YELLOW

    elapsed = time.perf_counter() - start

    if result == "yellow_win":
        winner = yellow_agent
    elif result == "red_win":
        winner = red_agent
    elif result == "draw":
        winner = "Draw"
    else:
        winner = "Timeout"

    print("\n--- Game Results ---")
    print("Game result:", result)
    print("Winner:", winner)
    print("Total moves:", moves)
    print("Game time:", round(elapsed, 2), "seconds")

    return {
        "yellow_agent": yellow_agent,
        "red_agent": red_agent,
        "yellow_setting": yellow_setting,
        "red_setting": red_setting,
        "result": result,
        "winner": winner,
        "moves": moves,
        "game_time": round(elapsed, 4)
    }


if __name__ == "__main__":
    play_game("Alpha-Beta", "MCTS", 2, 100)


import csv
import time
import random
import multiprocessing as mp

from board import (
    create_board,
    apply_move,
    game_result,
    display_board,
    YELLOW,
    RED
)

from mcts import mcts_move

TIME_LIMIT = 1800

MATCHES = [
    (100, 1000),
    (1000, 100),
    (100, 2000),
    (2000, 100),
    (1000, 2000),
    (2000, 1000)
]


def play_game(yellow_sims, red_sims, seed, queue):
    random.seed(seed)

    board = create_board()
    player = YELLOW
    moves = 0
    start = time.perf_counter()

    display_board(board)

    while game_result(board) == "ongoing":

        simulations = (
            yellow_sims if player == YELLOW else red_sims
        )

        column = mcts_move(board, player, simulations)

        board = apply_move(board, column, player)
        moves += 1

        color = "Yellow" if player == YELLOW else "Red"

        print(f"\nMove {moves}: {color}, Column {column + 1}",
              flush=True)

        display_board(board)

        player = RED if player == YELLOW else YELLOW

    result = game_result(board)
    elapsed = time.perf_counter() - start

    if result == "yellow_win":
        winner_sims = yellow_sims
    elif result == "red_win":
        winner_sims = red_sims
    else:
        winner_sims = ""

    queue.put([
        result,
        winner_sims,
        round(elapsed, 2),
        moves
    ])


def run_experiments():

    with open("mcts_results.csv", "w",
              newline="") as file:

        writer = csv.writer(file)

        writer.writerow([
            "Match",
            "Yellow Simulations",
            "Red Simulations",
            "Result",
            "Winner Simulations",
            "Time (seconds)",
            "Moves"
        ])

        for index, (yellow_sims, red_sims) in enumerate(
            MATCHES, start=1
        ):

            print(f"\n{'=' * 40}")
            print(f"Match {index}")
            print(f"Yellow: {yellow_sims}")
            print(f"Red: {red_sims}")

            queue = mp.Queue()

            process = mp.Process(
                target=play_game,
                args=(yellow_sims, red_sims, 42 + index, queue)
            )

            process.start()
            process.join(TIME_LIMIT)

            if process.is_alive():
                process.terminate()
                process.join()

                result = ["timeout", "", TIME_LIMIT, ""]

            elif process.exitcode != 0:
                result = ["error", "", "", ""]

            else:
                result = queue.get(timeout=5)

            writer.writerow([
                index,
                yellow_sims,
                red_sims,
                *result
            ])

            file.flush()
            queue.close()

            print(f"\nResult: {result[0]}")
            print(f"Winner simulations: {result[1]}")
            print(f"Time: {result[2]} seconds")
            print(f"Moves: {result[3]}")

    print("\nAll experiments completed.")
    print("Results saved to mcts_results.csv")


if __name__ == "__main__":
    run_experiments()

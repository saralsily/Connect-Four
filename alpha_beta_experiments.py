

from board import (
    YELLOW,
    RED,
    create_board,
    apply_move,
    game_result,
    display_board
)

from alpha_beta import get_best_move

import time
import csv


CYAN = "\033[96m"
GREEN = "\033[92m"
YELLOW_COLOR = "\033[93m"
RED_COLOR = "\033[91m"
RESET = "\033[0m"

TIME_LIMIT = 30 * 60


def play_game(yellow_depth, red_depth):

    board = create_board()
    player = YELLOW
    moves_count = 0
    winner = "Draw"

    total_nodes = {YELLOW: 0, RED: 0}
    total_pruning = {YELLOW: 0, RED: 0}
    total_time = {YELLOW: 0, RED: 0}
    player_moves = {YELLOW: 0, RED: 0}

    start = time.perf_counter()
    deadline = start + TIME_LIMIT

    print(f"\n{CYAN}============================")
    print("Alpha-Beta vs Alpha-Beta")
    print(f"Yellow Depth: {yellow_depth}")
    print(f"Red Depth: {red_depth}")
    print(f"============================{RESET}")

    display_board(board)

    while game_result(board) == "ongoing":

        depth = yellow_depth if player == YELLOW else red_depth

        name = "Yellow" if player == YELLOW else "Red"
        color = YELLOW_COLOR if player == YELLOW else RED_COLOR

        print(
            f"\n{color}{name} is searching "
            f"(Depth {depth})...{RESET}",
            flush=True
        )

        try:

            column, score, stats = get_best_move(
                board,
                depth,
                player,
                return_stats=True,
                deadline=deadline
            )

        except TimeoutError:

            winner = "Timeout"
            print(f"{RED_COLOR}Time limit reached!{RESET}")
            break

        if time.perf_counter() >= deadline:
            winner = "Timeout"
            break

        board = apply_move(board, column, player)

        moves_count += 1
        player_moves[player] += 1

        total_nodes[player] += stats["nodes_visited"]
        total_pruning[player] += stats["pruning_events"]
        total_time[player] += stats["execution_time"]

        print(f"{color}{name} played column {column + 1}{RESET}")
        print(f"Score: {score}")
        print(f"Move Time: {stats['execution_time']:.4f}s")

        display_board(board)

        result = game_result(board)

        if result == "yellow_win":
            winner = "Yellow"
            break

        elif result == "red_win":
            winner = "Red"
            break

        elif result == "draw":
            winner = "Draw"
            break

        player = RED if player == YELLOW else YELLOW

    elapsed = time.perf_counter() - start

    winner_depth = (
        yellow_depth if winner == "Yellow"
        else red_depth if winner == "Red"
        else None
    )

    print(f"\n{CYAN}=== Game Results ==={RESET}")
    print(f"{GREEN}Winner: {winner}{RESET}")
    print("Winner Depth:", winner_depth)
    print("Total Moves:", moves_count)
    print(f"Game Time: {elapsed:.4f}s")

    return {
        "yellow_depth": yellow_depth,
        "red_depth": red_depth,
        "winner": winner,
        "winner_depth": winner_depth,
        "total_moves": moves_count,
        "game_time": round(elapsed, 4),

        "yellow_nodes": total_nodes[YELLOW],
        "red_nodes": total_nodes[RED],

        "yellow_pruning": total_pruning[YELLOW],
        "red_pruning": total_pruning[RED],

        "yellow_time": round(total_time[YELLOW], 4),
        "red_time": round(total_time[RED], 4),

        "yellow_avg_move_time": round(
            total_time[YELLOW] / max(1, player_moves[YELLOW]), 4
        ),

        "red_avg_move_time": round(
            total_time[RED] / max(1, player_moves[RED]), 4
        )
    }


matches = [
    (2, 6),
    (6, 2),
    (2, 10),
    (10, 2),
    (6, 10),
    (10, 6)
]


if __name__ == "__main__":

    with open(
        "alpha_beta_matches.csv",
        "w",
        newline=""
    ) as file:

        writer = None

        for yellow_depth, red_depth in matches:

            result = play_game(yellow_depth, red_depth)

            if writer is None:

                writer = csv.DictWriter(
                    file,
                    fieldnames=result.keys()
                )

                writer.writeheader()

            writer.writerow(result)
            file.flush()

    print(f"\n{GREEN}All experiments completed!{RESET}")
    print("Results saved to alpha_beta_matches.csv")

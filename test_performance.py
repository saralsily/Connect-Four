

from board import (
    YELLOW,
    RED,
    create_board,
    apply_move,
    display_board
)

from alpha_beta import get_best_move

import csv


CYAN = "\033[96m"
GREEN = "\033[92m"
RESET = "\033[0m"


# Create a test board

board = create_board()

moves = [
    (3, YELLOW),
    (2, RED),
    (4, YELLOW),
    (3, RED),
    (2, YELLOW),
    (4, RED)
]

for column, player in moves:
    board = apply_move(board, column, player)


print(f"\n{CYAN}=== Performance Testing ==={RESET}")

display_board(board)

depths = [2, 6, 10]


fieldnames = [
    "depth",
    "best_column",
    "score",
    "nodes_visited",
    "pruning_events",
    "skipped_moves",
    "execution_time"
]


with open(
    "alpha_beta_results.csv",
    "w",
    newline=""
) as file:

    writer = csv.DictWriter(
        file,
        fieldnames=fieldnames
    )

    writer.writeheader()

    for depth in depths:

        print(f"\n{CYAN}======================")
        print(f"Testing Depth: {depth}")
        print(f"======================{RESET}")

        print("Searching...", flush=True)

        column, score, stats = get_best_move(
            board,
            depth,
            YELLOW,
            return_stats=True
        )

        print("Best column index:", column)
        print("Best displayed column:", column + 1)
        print("Score:", score)
        print("Nodes visited:", stats["nodes_visited"])
        print("Pruning events:", stats["pruning_events"])
        print("Skipped moves:", stats["skipped_moves"])

        print(
            f"Execution time: "
            f"{stats['execution_time']:.6f} seconds"
        )

        writer.writerow({
            "depth": depth,
            "best_column": column + 1,
            "score": score,
            "nodes_visited": stats["nodes_visited"],
            "pruning_events": stats["pruning_events"],
            "skipped_moves": stats["skipped_moves"],
            "execution_time": round(
                stats["execution_time"], 6
            )
        })

        file.flush()

        print(f"{GREEN}Completed!{RESET}")


print(f"\n{GREEN}All performance tests completed!{RESET}")
print("Results saved to alpha_beta_results.csv")

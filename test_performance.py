
from temp_game import *
from alpha_beta import get_best_move

import csv

CYAN = "\033[96m"
GREEN = "\033[92m"
YELLOW_COLOR = "\033[93m"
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

for col, player in moves:
    board = drop_piece(board, col, player)


print(f"\n{CYAN}=== Performance Test Board ==={RESET}")
print_board(board)

results = []

for depth in [2, 6, 10]:

    print(f"\n{CYAN}=== Depth {depth} ==={RESET}")
    print(f"{YELLOW_COLOR}Searching...{RESET}", flush=True)

    column, score, stats = get_best_move(
        board,
        depth,
        YELLOW,
        return_stats=True
    )

    print("Best Column (Index):", column)
    print("Best Column (Display):", column + 1)
    print("Evaluation Score:", score)
    print("Nodes Visited:", stats["nodes_visited"])
    print("Pruning Events:", stats["pruning_events"])
    print("Skipped Moves:", stats["skipped_moves"])

    print(
        f"Execution Time: "
        f"{stats['execution_time']:.6f} seconds"
    )

    print(f"{GREEN}COMPLETED{RESET}")

    results.append({
        "depth": depth,
        "best_column": column + 1,
        "score": score,
        **stats
    })


# Save results to CSV
with open("alpha_beta_results.csv", "w", newline="") as file:

    writer = csv.DictWriter(
        file,
        fieldnames=[
            "depth",
            "best_column",
            "score",
            "nodes_visited",
            "pruning_events",
            "skipped_moves",
            "execution_time"
        ]
    )

    writer.writeheader()
    writer.writerows(results)


print(f"\n{GREEN}Results saved successfully!{RESET}")
print("File: alpha_beta_results.csv")

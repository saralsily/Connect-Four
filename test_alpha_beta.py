


from board import (
    EMPTY,
    YELLOW,
    RED,
    create_board,
    legal_moves,
    apply_move,
    game_result,
    display_board
)

from evaluation import evaluate_window, evaluate_board
from alpha_beta import get_best_move

import time


GREEN = "\033[92m"
RED_COLOR = "\033[91m"
CYAN = "\033[96m"
RESET = "\033[0m"


def print_result(passed):

    if passed:
        print(f"{GREEN}PASS{RESET}")
    else:
        print(f"{RED_COLOR}FAIL{RESET}")


# =====================================
# Test 1: Game Engine Integration
# =====================================

print(f"\n{CYAN}=== Game Engine Test ==={RESET}")

board = create_board()

board = apply_move(board, 3, YELLOW)
board = apply_move(board, 3, RED)
board = apply_move(board, 4, YELLOW)

display_board(board)

print("Legal moves:", legal_moves(board))
print("Game result:", game_result(board))

print_result(
    game_result(board) == "ongoing"
    and len(legal_moves(board)) == 7
)


# =====================================
# Test 2: Evaluation Function
# =====================================

print(f"\n{CYAN}=== Evaluation Tests ==={RESET}")

windows = [
    ([1, 1, 1, 0], 100),
    ([1, 1, 0, 0], 10),
    ([2, 2, 2, 0], -100),
    ([2, 2, 0, 0], -10),
    ([1, 2, 1, 0], 0),
    ([1, 1, 1, 1], 1000000),
    ([2, 2, 2, 2], -1000000)
]

for window, expected in windows:

    actual = evaluate_window(window)

    print("\nWindow:", window)
    print("Expected:", expected)
    print("Actual:", actual)

    print_result(actual == expected)


print("\nEmpty board evaluation:")

score = evaluate_board(create_board())

print("Score:", score)
print_result(score == 0)


# =====================================
# Test 3: Alpha-Beta Algorithm
# =====================================

def test_ai(name, test_board, player, depth, expected):

    print(f"\n{CYAN}=== {name} ==={RESET}")

    display_board(test_board)

    column, score, stats = get_best_move(
        test_board,
        depth,
        player,
        return_stats=True
    )

    print("Expected column:", expected + 1)
    print("Selected column:", column + 1)
    print("Score:", score)
    print("Nodes visited:", stats["nodes_visited"])
    print("Pruning events:", stats["pruning_events"])
    print("Skipped moves:", stats["skipped_moves"])
    print(f"Execution time: {stats['execution_time']:.6f}s")

    print_result(column == expected)


# Test Yellow Winning Move

board1 = create_board()

for col in [0, 1, 2]:
    board1 = apply_move(board1, col, YELLOW)

test_ai(
    "Yellow Winning Move",
    board1,
    YELLOW,
    2,
    3
)


# Test Yellow Blocking Red

board2 = create_board()

for col in [0, 1, 2]:
    board2 = apply_move(board2, col, RED)

test_ai(
    "Yellow Blocking Red",
    board2,
    YELLOW,
    2,
    3
)


# Test Red Winning Move

board3 = create_board()

for col in [0, 1, 2]:
    board3 = apply_move(board3, col, RED)

test_ai(
    "Red Winning Move",
    board3,
    RED,
    2,
    3
)


# Test Red Blocking Yellow

board4 = create_board()

for col in [0, 1, 2]:
    board4 = apply_move(board4, col, YELLOW)

test_ai(
    "Red Blocking Yellow",
    board4,
    RED,
    2,
    3
)


# =====================================
# Test 4: Board Immutability
# =====================================

print(f"\n{CYAN}=== Board Immutability Test ==={RESET}")

original_board = create_board()

get_best_move(original_board, 2, YELLOW)

print_result(original_board == create_board())


print(f"\n{CYAN}=== Testing Completed ==={RESET}")
